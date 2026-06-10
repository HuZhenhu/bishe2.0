# coding:utf-8
"""
医生工作台API接口

功能：
1. 今日概览卡片 - 显示高危/中危患者数、今日待随访、异常预警数
2. 异常预警面板 - 实时显示血压过高、血糖异常等患者列表
3. 重点关注患者列表 - 按风险等级排序的患者列表
4. 风险趋势图 - 近30天患者风险分布变化

设计理念：每天早上打开系统，3秒内知道今天该关注哪些患者
"""

__author__ = "ila"

import logging
from datetime import datetime, timedelta, date
from typing import Dict, List, Optional, Tuple
from collections import defaultdict

from django.http import JsonResponse
from django.db.models import Count, Sum, Avg, Max, Min, Q, F, Case, When, IntegerField, FloatField
from django.db.models.functions import Cast, Coalesce
from django.forms import model_to_dict
from django.db import connection
from django.conf import settings

from .models import jiankangshuju, jiankangbaogao, yonghu, yisheng, suifangjihua
from util.codes import *
from util.CustomJSONEncoder import CustomJsonEncoder
from util.auth import Auth
from util.common import Common
import util.message as mes

logger = logging.getLogger(__name__)


class DoctorDashboardAPI:
    """医生工作台API类"""

    # 风险阈值配置
    RISK_THRESHOLDS = {
        'blood_pressure': {
            'high': {'systolic': 180, 'diastolic': 110},  # 高危
            'medium': {'systolic': 140, 'diastolic': 90},  # 中危
            'normal': {'systolic': 120, 'diastolic': 80}   # 正常
        },
        'blood_sugar': {
            'high': 11.1,   # 高危
            'medium': 7.0,  # 中危
            'normal': 6.1,  # 正常
            'low': 3.9      # 低血糖
        },
        'heart_rate': {
            'high': 100,    # 心动过速
            'low': 60,      # 心动过缓
            'normal_min': 60,
            'normal_max': 100
        },
        'bmi': {
            'obese': 28,    # 肥胖
            'overweight': 24,  # 超重
            'normal_min': 18.5,
            'normal_max': 23.9
        }
    }

    def __init__(self):
        """初始化"""
        self.auth = Auth()
        self.common = Common()

    def _parse_request(self, request) -> dict:
        """解析请求参数"""
        self.request = request  # 保存request对象供其他方法使用
        req_dict = request.session.get("req_dict", {})
        if request.method == "POST":
            import json
            try:
                post_data = json.loads(request.body.decode('utf-8'))
                req_dict.update(post_data)
            except:
                post_data = request.POST.dict()
                req_dict.update(post_data)
        return req_dict

    def _success_response(self, data: dict) -> JsonResponse:
        """成功响应"""
        msg = {
            "code": normal_code,
            "msg": mes.normal_code,
            "data": data
        }
        return JsonResponse(msg, encoder=CustomJsonEncoder)

    def _error_response(self, code: int, message: str) -> JsonResponse:
        """错误响应"""
        msg = {
            "code": code,
            "msg": message,
            "data": {}
        }
        return JsonResponse(msg, encoder=CustomJsonEncoder)

    def _safe_float(self, value, default=0.0) -> float:
        """安全转换为浮点数"""
        if value is None:
            return default
        try:
            return float(value)
        except (ValueError, TypeError):
            return default

    def _calculate_bmi(self, height: str, weight: str) -> Optional[float]:
        """计算BMI"""
        try:
            h = float(height) / 100 if height else None
            w = float(weight) if weight else None
            if h and w and h > 0:
                return round(w / (h * h), 1)
        except (ValueError, TypeError):
            pass
        return None

    def _assess_bp_risk(self, systolic: float, diastolic: float) -> str:
        """评估血压风险等级"""
        if systolic >= 180 or diastolic >= 110:
            return '高危'
        elif systolic >= 140 or diastolic >= 90:
            return '中危'
        else:
            return '正常'

    def _assess_bs_risk(self, blood_sugar: float) -> str:
        """评估血糖风险等级"""
        if blood_sugar >= 11.1 or blood_sugar < 3.9:
            return '高危'
        elif blood_sugar >= 7.0:
            return '中危'
        else:
            return '正常'

    def _assess_heart_rate_risk(self, heart_rate: float) -> str:
        """评估心率风险"""
        if heart_rate > 100 or heart_rate < 60:
            return '异常'
        return '正常'

    def _assess_bmi_risk(self, bmi: float) -> str:
        """评估BMI风险"""
        if bmi >= 28:
            return '肥胖'
        elif bmi >= 24:
            return '超重'
        elif bmi < 18.5:
            return '偏瘦'
        return '正常'

    def _get_latest_records_per_patient(self, doctor_id: str = None) -> Dict:
        """
        获取每位患者的最新健康记录
        返回: {患者ID: 最新记录字典}
        如果指定doctor_id，则只返回该医生的患者
        """
        try:
            # 获取当前登录医生的账号
            session_params = self.request.session.get('params', {})
            if not doctor_id:
                doctor_id = session_params.get('zhanghao')

            # 获取所有健康数据，按患者分组
            if doctor_id:
                all_records = jiankangshuju.objects.filter(zhuanjia_id=doctor_id).order_by('-addtime')
            else:
                all_records = jiankangshuju.objects.all().order_by('-addtime')

            # 每个患者只保留最新记录
            patient_latest = {}
            for record in all_records:
                patient_id = record.huanzhe
                if patient_id and patient_id not in patient_latest:
                    patient_latest[patient_id] = {
                        'id': record.huanzhe,  # 使用huanzhe作为患者ID（huanzhe是模型的主键）
                        'huanzhe': patient_id,
                        'xingming': record.xingming,
                        'xingbie': record.xingbie,
                        'nianling': record.nianling,
                        'shengao': record.shengao,
                        'tizhong': record.tizhong,
                        'xueyashousuoya': record.xueyashousuoya,
                        'xueyashuzhangya': record.xueyashuzhangya,
                        'xinlv': record.xinlv,
                        'xuetangzhi': record.xuetangzhi,
                        'danguchun': record.danguchun,
                        'jibingleixing': record.jibingleixing,
                        'addtime': record.addtime.strftime('%Y-%m-%d %H:%M:%S') if record.addtime else None,
                    }

            return patient_latest
        except Exception as e:
            logger.error(f"获取患者最新记录失败: {e}")
            return {}

    def _calculate_patient_risk(self, patient_data: dict) -> dict:
        """
        计算单个患者的综合风险评估

        Returns:
            dict: {
                'risk_level': '高危/中危/正常',
                'risk_score': 0-100,
                'risk_factors': [],
                'bp_risk': '',
                'bs_risk': '',
                'bmi_risk': '',
                'hr_risk': ''
            }
        """
        risk_factors = []
        risk_scores = []

        # 血压风险评估
        systolic = self._safe_float(patient_data.get('xueyashousuoya'))
        diastolic = self._safe_float(patient_data.get('xueyashuzhangya'))
        bp_risk = '未知'
        if systolic > 0 and diastolic > 0:
            bp_risk = self._assess_bp_risk(systolic, diastolic)
            if bp_risk == '高危':
                risk_factors.append(f'血压过高({systolic}/{diastolic}mmHg)')
                risk_scores.append(40)
            elif bp_risk == '中危':
                risk_factors.append(f'血压偏高({systolic}/{diastolic}mmHg)')
                risk_scores.append(20)

        # 血糖风险评估
        blood_sugar = self._safe_float(patient_data.get('xuetangzhi'))
        bs_risk = '未知'
        if blood_sugar > 0:
            bs_risk = self._assess_bs_risk(blood_sugar)
            if bs_risk == '高危':
                if blood_sugar < 3.9:
                    risk_factors.append(f'低血糖({blood_sugar}mmol/L)')
                else:
                    risk_factors.append(f'血糖过高({blood_sugar}mmol/L)')
                risk_scores.append(35)
            elif bs_risk == '中危':
                risk_factors.append(f'血糖偏高({blood_sugar}mmol/L)')
                risk_scores.append(15)

        # 心率风险评估
        heart_rate = self._safe_float(patient_data.get('xinlv'))
        hr_risk = '未知'
        if heart_rate > 0:
            hr_risk = self._assess_heart_rate_risk(heart_rate)
            if hr_risk == '异常':
                risk_factors.append(f'心率异常({int(heart_rate)}次/分)')
                risk_scores.append(15)

        # BMI风险评估
        height = patient_data.get('shengao')
        weight = patient_data.get('tizhong')
        bmi_risk = '未知'
        if height and weight:
            bmi = self._calculate_bmi(height, weight)
            if bmi:
                bmi_risk = self._assess_bmi_risk(bmi)
                if bmi_risk == '肥胖':
                    risk_factors.append(f'BMI超标({bmi})')
                    risk_scores.append(10)
                elif bmi_risk == '超重':
                    risk_factors.append(f'BMI偏高({bmi})')
                    risk_scores.append(5)

        # 计算综合风险评分 (0-100)
        total_score = min(100, sum(risk_scores))

        # 确定风险等级
        if total_score >= 60:
            risk_level = '高危'
        elif total_score >= 30:
            risk_level = '中危'
        else:
            risk_level = '正常'

        return {
            'risk_level': risk_level,
            'risk_score': total_score,
            'risk_factors': risk_factors,
            'bp_risk': bp_risk,
            'bs_risk': bs_risk,
            'bmi_risk': bmi_risk,
            'hr_risk': hr_risk,
            'systolic': systolic,
            'diastolic': diastolic,
            'blood_sugar': blood_sugar,
            'heart_rate': heart_rate
        }

    def get_today_summary(self, request) -> JsonResponse:
        """
        今日概览卡片数据

        返回:
            - 高危患者数
            - 中危患者数
            - 今日待随访数
            - 异常预警数
        """
        try:
            self._parse_request(request)  # 设置self.request
            # 获取所有患者最新记录
            patient_records = self._get_latest_records_per_patient()

            # 统计风险等级
            high_risk_count = 0
            medium_risk_count = 0
            normal_count = 0
            abnormal_alerts = 0

            for patient_id, record in patient_records.items():
                risk = self._calculate_patient_risk(record)
                if risk['risk_level'] == '高危':
                    high_risk_count += 1
                    abnormal_alerts += len(risk['risk_factors'])
                elif risk['risk_level'] == '中危':
                    medium_risk_count += 1
                    abnormal_alerts += len(risk['risk_factors'])
                else:
                    normal_count += 1

            # 今日待随访数 - 查询随访计划中今天需要随访的患者
            today = date.today()
            try:
                followup_today = suifangjihua.objects.filter(
                    suifangshijian__date=today
                ).count()
            except:
                followup_today = 0

            # 今日新增患者数
            try:
                today_start = datetime.combine(today, datetime.min.time())
                new_patients_today = jiankangshuju.objects.filter(
                    addtime__gte=today_start
                ).values('huanzhe').distinct().count()
            except:
                new_patients_today = 0

            data = {
                'highRiskCount': high_risk_count,
                'mediumRiskCount': medium_risk_count,
                'normalCount': normal_count,
                'followupToday': followup_today,
                'abnormalAlerts': abnormal_alerts,
                'newPatientsToday': new_patients_today,
                'totalPatients': len(patient_records),
                'summaryTime': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取今日概览失败: {e}")
            return self._error_response(error_code, f"获取今日概览失败: {str(e)}")

    def get_alerts(self, request) -> JsonResponse:
        """
        异常预警面板数据

        返回各类异常预警患者列表:
            - 血压过高患者
            - 血糖异常患者
            - 心率异常患者
            - 体重异常患者
        """
        try:
            self._parse_request(request)  # 设置self.request
            patient_records = self._get_latest_records_per_patient()

            # 分类异常患者
            high_bp_patients = []  # 血压过高
            low_bp_patients = []   # 血压过低
            high_bs_patients = []  # 血糖过高
            low_bs_patients = []   # 低血糖
            high_hr_patients = []  # 心率过快
            low_hr_patients = []   # 心率过慢
            obesity_patients = []  # 肥胖患者

            for patient_id, record in patient_records.items():
                risk = self._calculate_patient_risk(record)

                # 血压异常
                if risk['bp_risk'] == '高危':
                    high_bp_patients.append({
                        'huanzhe': patient_id,
                        'xingming': record.get('xingming', ''),
                        'systolic': risk['systolic'],
                        'diastolic': risk['diastolic'],
                        'addtime': record.get('addtime'),
                        'risk_level': '高危'
                    })
                elif risk['bp_risk'] == '中危':
                    high_bp_patients.append({
                        'huanzhe': patient_id,
                        'xingming': record.get('xingming', ''),
                        'systolic': risk['systolic'],
                        'diastolic': risk['diastolic'],
                        'addtime': record.get('addtime'),
                        'risk_level': '中危'
                    })

                # 血糖异常
                if risk['blood_sugar'] > 0:
                    if risk['blood_sugar'] < 3.9:
                        low_bs_patients.append({
                            'huanzhe': patient_id,
                            'xingming': record.get('xingming', ''),
                            'blood_sugar': risk['blood_sugar'],
                            'addtime': record.get('addtime'),
                            'alert_type': '低血糖'
                        })
                    elif risk['blood_sugar'] >= 7.0:
                        high_bs_patients.append({
                            'huanzhe': patient_id,
                            'xingming': record.get('xingming', ''),
                            'blood_sugar': risk['blood_sugar'],
                            'addtime': record.get('addtime'),
                            'risk_level': '高危' if risk['blood_sugar'] >= 11.1 else '中危'
                        })

                # 心率异常
                if risk['heart_rate'] > 0:
                    if risk['heart_rate'] > 100:
                        high_hr_patients.append({
                            'huanzhe': patient_id,
                            'xingming': record.get('xingming', ''),
                            'heart_rate': int(risk['heart_rate']),
                            'addtime': record.get('addtime'),
                            'alert_type': '心动过速'
                        })
                    elif risk['heart_rate'] < 60:
                        low_hr_patients.append({
                            'huanzhe': patient_id,
                            'xingming': record.get('xingming', ''),
                            'heart_rate': int(risk['heart_rate']),
                            'addtime': record.get('addtime'),
                            'alert_type': '心动过缓'
                        })

                # BMI异常
                if risk['bmi_risk'] in ['肥胖', '超重']:
                    height = record.get('shengao')
                    weight = record.get('tizhong')
                    bmi = self._calculate_bmi(height, weight)
                    if bmi:
                        obesity_patients.append({
                            'huanzhe': patient_id,
                            'xingming': record.get('xingming', ''),
                            'bmi': bmi,
                            'bmi_risk': risk['bmi_risk'],
                            'addtime': record.get('addtime')
                        })

            # 按风险等级排序血压异常患者
            high_bp_patients.sort(key=lambda x: x.get('systolic', 0), reverse=True)
            high_bs_patients.sort(key=lambda x: x.get('blood_sugar', 0), reverse=True)

            data = {
                'highBpPatients': high_bp_patients[:20],
                'lowBpPatients': low_bp_patients[:10],
                'highBsPatients': high_bs_patients[:20],
                'lowBsPatients': low_bs_patients[:10],
                'highHrPatients': high_hr_patients[:10],
                'lowHrPatients': low_hr_patients[:10],
                'obesityPatients': obesity_patients[:15],
                'alertSummary': {
                    'highBpCount': len(high_bp_patients),
                    'lowBsCount': len(low_bs_patients),
                    'highBsCount': len(high_bs_patients),
                    'hrAbnormalCount': len(high_hr_patients) + len(low_hr_patients),
                    'obesityCount': len(obesity_patients)
                }
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取异常预警失败: {e}")
            return self._error_response(error_code, f"获取异常预警失败: {str(e)}")

    def get_focus_patients(self, request) -> JsonResponse:
        """
        重点关注患者列表

        按风险等级排序，显示关键指标
        """
        try:
            req_dict = self._parse_request(request)
            page = int(req_dict.get('page', 1))
            limit = int(req_dict.get('limit', 20))
            risk_filter = req_dict.get('risk_level', '')  # 可选过滤
            name_filter = req_dict.get('xingming', '')  # 姓名搜索过滤

            patient_records = self._get_latest_records_per_patient()

            # 计算每个患者的风险并排序
            patients_with_risk = []
            for patient_id, record in patient_records.items():
                risk = self._calculate_patient_risk(record)

                patient_info = {
                    'huanzhe': patient_id,
                    'xingming': record.get('xingming', ''),
                    'xingbie': record.get('xingbie', ''),
                    'nianling': record.get('nianling', ''),
                    'risk_level': risk['risk_level'],
                    'risk_score': risk['risk_score'],
                    'risk_factors': risk['risk_factors'],
                    'systolic': risk['systolic'],
                    'diastolic': risk['diastolic'],
                    'blood_sugar': risk['blood_sugar'],
                    'heart_rate': risk['heart_rate'],
                    'bmi_risk': risk['bmi_risk'],
                    'jibingleixing': record.get('jibingleixing', ''),
                    'addtime': record.get('addtime')
                }
                patients_with_risk.append(patient_info)

            # 按风险评分降序排序
            patients_with_risk.sort(key=lambda x: x['risk_score'], reverse=True)

            # 姓名搜索过滤
            if name_filter:
                patients_with_risk = [p for p in patients_with_risk if name_filter.lower() in p['xingming'].lower()]

            # 风险等级过滤
            if risk_filter:
                patients_with_risk = [p for p in patients_with_risk if p['risk_level'] == risk_filter]

            # 分页
            total = len(patients_with_risk)
            start = (page - 1) * limit
            end = start + limit
            paginated_list = patients_with_risk[start:end]

            data = {
                'list': paginated_list,
                'total': total,
                'page': page,
                'limit': limit,
                'total_pages': (total + limit - 1) // limit
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取重点关注患者失败: {e}")
            return self._error_response(error_code, f"获取重点关注患者失败: {str(e)}")

    def get_risk_trends(self, request) -> JsonResponse:
        """
        风险趋势图数据

        近30天患者风险分布变化
        """
        try:
            req_dict = self._parse_request(request)
            days = int(req_dict.get('days', 30))

            # 获取当前登录医生的账号
            current_doctor = request.session.get('params', {}).get('zhanghao')

            end_date = date.today()
            start_date = end_date - timedelta(days=days - 1)

            # 获取时间范围内的所有记录（按医生过滤）
            records = jiankangshuju.objects.filter(
                addtime__date__gte=start_date,
                addtime__date__lte=end_date,
                zhuanjia_id=current_doctor
            ).order_by('addtime')

            # 按日期统计每天的风险分布
            daily_stats = defaultdict(lambda: {'high': 0, 'medium': 0, 'normal': 0, 'unknown': 0})

            # 每天每个患者只计算一次
            daily_patient_risk = defaultdict(dict)

            for record in records:
                if not record.addtime:
                    continue

                record_date = record.addtime.date()
                patient_id = record.huanzhe

                # 如果该患者当天已有记录，跳过（只取当天最后一条）
                record_data = {
                    'xueyashousuoya': record.xueyashousuoya,
                    'xueyashuzhangya': record.xueyashuzhangya,
                    'xuetangzhi': record.xuetangzhi,
                    'xinlv': record.xinlv,
                    'shengao': record.shengao,
                    'tizhong': record.tizhong,
                    'xingming': record.xingming,
                    'addtime': record.addtime.strftime('%Y-%m-%d %H:%M:%S')
                }
                daily_patient_risk[record_date][patient_id] = self._calculate_patient_risk(record_data)

            # 统计每天的风险分布
            date_list = []
            high_risk_trend = []
            medium_risk_trend = []
            normal_trend = []

            current_date = start_date
            while current_date <= end_date:
                date_str = current_date.strftime('%Y-%m-%d')
                date_list.append(date_str)

                day_risks = daily_patient_risk.get(current_date, {})
                high_count = sum(1 for r in day_risks.values() if r['risk_level'] == '高危')
                medium_count = sum(1 for r in day_risks.values() if r['risk_level'] == '中危')
                normal_count = sum(1 for r in day_risks.values() if r['risk_level'] == '正常')

                high_risk_trend.append(high_count)
                medium_risk_trend.append(medium_count)
                normal_trend.append(normal_count)

                current_date += timedelta(days=1)

            data = {
                'dateList': date_list,
                'highRiskTrend': high_risk_trend,
                'mediumRiskTrend': medium_risk_trend,
                'normalTrend': normal_trend,
                'summary': {
                    'avgHighRisk': round(sum(high_risk_trend) / len(high_risk_trend), 1) if high_risk_trend else 0,
                    'avgMediumRisk': round(sum(medium_risk_trend) / len(medium_risk_trend), 1) if medium_risk_trend else 0,
                    'avgNormal': round(sum(normal_trend) / len(normal_trend), 1) if normal_trend else 0,
                    'days': days
                }
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取风险趋势失败: {e}")
            return self._error_response(error_code, f"获取风险趋势失败: {str(e)}")

    def get_risk_distribution(self, request) -> JsonResponse:
        """
        患者风险分布统计

        返回当前患者风险等级的环形图数据
        """
        try:
            self._parse_request(request)  # 设置self.request
            patient_records = self._get_latest_records_per_patient()

            # 统计各风险等级
            distribution = {'高危': 0, '中危': 0, '正常': 0}

            for patient_id, record in patient_records.items():
                risk = self._calculate_patient_risk(record)
                distribution[risk['risk_level']] += 1

            total = sum(distribution.values())

            # 转换为图表数据格式
            chart_data = [
                {'name': '高危', 'value': distribution['高危'], 'color': '#DC2626'},
                {'name': '中危', 'value': distribution['中危'], 'color': '#F59E0B'},
                {'name': '正常', 'value': distribution['正常'], 'color': '#10B981'}
            ]

            data = {
                'chartData': [
                    {'name': '高危', 'value': distribution['高危'], 'color': '#DC2626'},
                    {'name': '中危', 'value': distribution['中危'], 'color': '#F59E0B'},
                    {'name': '正常', 'value': distribution['正常'], 'color': '#10B981'}
                ],
                'distribution': distribution,
                'total': total,
                'percentages': {
                    'highRisk': round(distribution['高危'] / total * 100, 1) if total > 0 else 0,
                    'mediumRisk': round(distribution['中危'] / total * 100, 1) if total > 0 else 0,
                    'normal': round(distribution['正常'] / total * 100, 1) if total > 0 else 0
                }
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取风险分布失败: {e}")
            return self._error_response(error_code, f"获取风险分布失败: {str(e)}")

    def get_top_abnormal_indicators(self, request) -> JsonResponse:
        """
        异常指标TOP5

        哪些指标问题最严重
        """
        try:
            self._parse_request(request)  # 设置self.request
            patient_records = self._get_latest_records_per_patient()

            # 统计各指标异常数量
            indicator_stats = {
                '血压过高': 0,
                '血糖异常': 0,
                '心率异常': 0,
                'BMI超标': 0,
                'BMI偏瘦': 0
            }

            for patient_id, record in patient_records.items():
                risk = self._calculate_patient_risk(record)

                if risk['bp_risk'] in ['高危', '中危']:
                    indicator_stats['血压过高'] += 1

                if risk['bs_risk'] in ['高危', '中危']:
                    indicator_stats['血糖异常'] += 1

                if risk['hr_risk'] == '异常':
                    indicator_stats['心率异常'] += 1

                if risk['bmi_risk'] == '肥胖' or risk['bmi_risk'] == '超重':
                    indicator_stats['BMI超标'] += 1
                elif risk['bmi_risk'] == '偏瘦':
                    indicator_stats['BMI偏瘦'] += 1

            # 转换为列表并排序
            sorted_indicators = sorted(
                [{'name': k, 'value': v} for k, v in indicator_stats.items()],
                key=lambda x: x['value'],
                reverse=True
            )

            # 取TOP5
            top5 = sorted_indicators[:5]

            data = {
                'top_indicators': top5,
                'all_indicators': sorted_indicators
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取异常指标TOP5失败: {e}")
            return self._error_response(error_code, f"获取异常指标TOP5失败: {str(e)}")


# 创建API实例
dashboard_api = DoctorDashboardAPI()


# ============== 性能优化版本的方法 ==============

def doctor_dashboard_summary_fast(request):
    """
    今日概览 - 优化版本

    使用单次SQL查询获取统计数据，性能提升显著
    适用于大数据量场景
    """
    from django.db import connection

    try:
        # 获取当前登录医生的账号
        current_doctor = request.session.get('params', {}).get('zhanghao')

        # 使用单次SQL查询获取所有统计数据
        with connection.cursor() as cursor:
            # 构建医生过滤条件
            doctor_filter = ""
            if current_doctor:
                doctor_filter = f"AND zhuanjia_id = '{current_doctor}'"

            # 获取每个患者的最新记录并计算风险
            sql = f"""
                SELECT
                    COUNT(DISTINCT huanzhe) as total_patients,
                    SUM(CASE
                        WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) >= 180
                             OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 110
                             OR CAST(xuetangzhi AS DECIMAL(4,2)) >= 11.1
                             OR CAST(xuetangzhi AS DECIMAL(4,2)) < 3.9
                        THEN 1 ELSE 0
                    END) as high_risk_count,
                    SUM(CASE
                        WHEN (CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140
                              AND CAST(xueyashousuoya AS DECIMAL(5,1)) < 180)
                             OR (CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 90
                                 AND CAST(xueyashuzhangya AS DECIMAL(5,1)) < 110)
                             OR (CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0
                                 AND CAST(xuetangzhi AS DECIMAL(4,2)) < 11.1)
                        THEN 1 ELSE 0
                    END) as medium_risk_count
                FROM (
                    SELECT huanzhe, xueyashousuoya, xueyashuzhangya, xuetangzhi, xinlv,
                           ROW_NUMBER() OVER (PARTITION BY huanzhe ORDER BY addtime DESC) as rn
                    FROM jiankangshuju
                    WHERE huanzhe IS NOT NULL AND huanzhe != '' {doctor_filter}
                ) ranked
                WHERE rn = 1
            """
            cursor.execute(sql)
            row = cursor.fetchone()

            total_patients = row[0] or 0
            high_risk_count = row[1] or 0
            medium_risk_count = row[2] or 0
            normal_count = total_patients - high_risk_count - medium_risk_count

            # 今日待随访
            today = date.today()
            followup_filter = ""
            if current_doctor:
                followup_filter = f"AND zhanghao = '{current_doctor}'"
            cursor.execute(
                f"SELECT COUNT(*) FROM suifangjihua WHERE DATE(jihuashijian) = %s {followup_filter}",
                [today]
            )
            followup_today = cursor.fetchone()[0] or 0

            # 今日新增患者
            cursor.execute(f"""
                SELECT COUNT(DISTINCT huanzhe)
                FROM jiankangshuju
                WHERE DATE(addtime) = %s {doctor_filter}
            """, [today])
            new_patients_today = cursor.fetchone()[0] or 0

        data = {
            'high_risk_count': high_risk_count,
            'medium_risk_count': medium_risk_count,
            'normal_count': normal_count,
            'followup_today': followup_today,
            'abnormal_alerts': high_risk_count * 2 + medium_risk_count,  # 估算
            'new_patients_today': new_patients_today,
            'total_patients': total_patients,
            'summary_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }

        return JsonResponse({"code": 0, "msg": "成功", "data": data})

    except Exception as e:
        logger.error(f"获取今日概览失败: {e}")
        return JsonResponse({"code": 500, "msg": str(e), "data": {}})


def doctor_dashboard_alerts_fast(request):
    """
    异常预警 - 优化版本

    使用SQL直接筛选异常患者，避免全表遍历
    """
    from django.db import connection

    try:
        # 获取当前登录医生的账号
        current_doctor = request.session.get('params', {}).get('zhanghao')

        # 构建医生过滤条件
        doctor_filter = ""
        if current_doctor:
            doctor_filter = f"AND zhuanjia_id = '{current_doctor}'"

        with connection.cursor() as cursor:
            # 血压过高患者
            cursor.execute(f"""
                SELECT huanzhe, xingming, xueyashousuoya, xueyashuzhangya, addtime
                FROM (
                    SELECT huanzhe, xingming, xueyashousuoya, xueyashuzhangya, addtime,
                           ROW_NUMBER() OVER (PARTITION BY huanzhe ORDER BY addtime DESC) as rn
                    FROM jiankangshuju
                    WHERE huanzhe IS NOT NULL {doctor_filter}
                ) ranked
                WHERE rn = 1
                  AND (CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140
                       OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 90)
                ORDER BY CAST(xueyashousuoya AS DECIMAL(5,1)) DESC
                LIMIT 20
            """)
            high_bp_patients = [
                {
                    'huanzhe': row[0],
                    'xingming': row[1],
                    'systolic': float(row[2]) if row[2] else 0,
                    'diastolic': float(row[3]) if row[3] else 0,
                    'addtime': str(row[4]) if row[4] else '',
                    'risk_level': '高危' if float(row[2] or 0) >= 180 or float(row[3] or 0) >= 110 else '中危'
                }
                for row in cursor.fetchall()
            ]

            # 血糖异常患者
            cursor.execute(f"""
                SELECT huanzhe, xingming, xuetangzhi, addtime
                FROM (
                    SELECT huanzhe, xingming, xuetangzhi, addtime,
                           ROW_NUMBER() OVER (PARTITION BY huanzhe ORDER BY addtime DESC) as rn
                    FROM jiankangshuju
                    WHERE huanzhe IS NOT NULL {doctor_filter}
                ) ranked
                WHERE rn = 1
                  AND (CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0
                       OR CAST(xuetangzhi AS DECIMAL(4,2)) < 3.9)
                ORDER BY CASE
                    WHEN CAST(xuetangzhi AS DECIMAL(4,2)) < 3.9 THEN 0
                    ELSE CAST(xuetangzhi AS DECIMAL(4,2))
                END DESC
                LIMIT 20
            """)
            bs_patients = cursor.fetchall()
            high_bs_patients = []
            low_bs_patients = []

            for row in bs_patients:
                bs_value = float(row[2]) if row[2] else 0
                patient = {
                    'huanzhe': row[0],
                    'xingming': row[1],
                    'blood_sugar': bs_value,
                    'addtime': str(row[3]) if row[3] else ''
                }
                if bs_value < 3.9:
                    patient['alert_type'] = '低血糖'
                    low_bs_patients.append(patient)
                else:
                    patient['risk_level'] = '高危' if bs_value >= 11.1 else '中危'
                    high_bs_patients.append(patient)

            # 心率异常患者
            cursor.execute(f"""
                SELECT huanzhe, xingming, xinlv, addtime
                FROM (
                    SELECT huanzhe, xingming, xinlv, addtime,
                           ROW_NUMBER() OVER (PARTITION BY huanzhe ORDER BY addtime DESC) as rn
                    FROM jiankangshuju
                    WHERE huanzhe IS NOT NULL AND xinlv IS NOT NULL {doctor_filter}
                ) ranked
                WHERE rn = 1
                  AND (CAST(xinlv AS DECIMAL(5,0)) > 100 OR CAST(xinlv AS DECIMAL(5,0)) < 60)
                LIMIT 20
            """)
            hr_patients = cursor.fetchall()
            high_hr_patients = []
            low_hr_patients = []

            for row in hr_patients:
                hr_value = int(float(row[2])) if row[2] else 0
                patient = {
                    'huanzhe': row[0],
                    'xingming': row[1],
                    'heart_rate': hr_value,
                    'addtime': str(row[3]) if row[3] else ''
                }
                if hr_value > 100:
                    patient['alert_type'] = '心动过速'
                    high_hr_patients.append(patient)
                else:
                    patient['alert_type'] = '心动过缓'
                    low_hr_patients.append(patient)

        data = {
            'high_bp_patients': high_bp_patients,
            'low_bp_patients': [],
            'high_bs_patients': high_bs_patients,
            'low_bs_patients': low_bs_patients,
            'high_hr_patients': high_hr_patients,
            'low_hr_patients': low_hr_patients,
            'obesity_patients': [],
            'alert_summary': {
                'high_bp_count': len(high_bp_patients),
                'low_bs_count': len(low_bs_patients),
                'high_bs_count': len(high_bs_patients),
                'hr_abnormal_count': len(high_hr_patients) + len(low_hr_patients),
                'obesity_count': 0
            }
        }

        return JsonResponse({"code": 0, "msg": "成功", "data": data})

    except Exception as e:
        logger.error(f"获取异常预警失败: {e}")
        return JsonResponse({"code": 500, "msg": str(e), "data": {}})


def doctor_dashboard_focus_patients_fast(request):
    """
    重点关注患者列表 - 优化版本

    使用SQL分页查询，避免内存中处理大量数据
    """
    from django.db import connection

    try:
        # 获取当前登录医生的账号
        current_doctor = request.session.get('params', {}).get('zhanghao')

        page = int(request.GET.get('page', 1))
        limit = int(request.GET.get('limit', 20))
        limit = min(limit, 100)  # 限制最大值
        risk_filter = request.GET.get('risk_level', '')
        offset = (page - 1) * limit

        with connection.cursor() as cursor:
            # 构建医生过滤条件
            doctor_filter = ""
            if current_doctor:
                doctor_filter = f"AND zhuanjia_id = '{current_doctor}'"

            # 构建风险等级条件
            risk_condition = ""
            if risk_filter == '高危':
                risk_condition = """
                    AND (CAST(xueyashousuoya AS DECIMAL(5,1)) >= 180
                         OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 110
                         OR CAST(xuetangzhi AS DECIMAL(4,2)) >= 11.1
                         OR CAST(xuetangzhi AS DECIMAL(4,2)) < 3.9)
                """
            elif risk_filter == '中危':
                risk_condition = """
                    AND ((CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140
                          AND CAST(xueyashousuoya AS DECIMAL(5,1)) < 180)
                         OR (CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 90
                             AND CAST(xueyashuzhangya AS DECIMAL(5,1)) < 110)
                         OR (CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0
                             AND CAST(xuetangzhi AS DECIMAL(4,2)) < 11.1))
                """

            # 获取总数
            count_sql = f"""
                SELECT COUNT(*)
                FROM (
                    SELECT huanzhe, xueyashousuoya, xueyashuzhangya, xuetangzhi,
                           ROW_NUMBER() OVER (PARTITION BY huanzhe ORDER BY addtime DESC) as rn
                    FROM jiankangshuju
                    WHERE huanzhe IS NOT NULL AND huanzhe != '' {doctor_filter}
                ) ranked
                WHERE rn = 1 {risk_condition}
            """
            cursor.execute(count_sql)
            total = cursor.fetchone()[0] or 0

            # 获取分页数据
            data_sql = f"""
                SELECT huanzhe, xingming, xingbie, nianling,
                       xueyashousuoya, xueyashuzhangya, xuetangzhi, xinlv,
                       jibingleixing, addtime
                FROM (
                    SELECT huanzhe, xingming, xingbie, nianling,
                           xueyashousuoya, xueyashuzhangya, xuetangzhi, xinlv,
                           jibingleixing, addtime,
                           ROW_NUMBER() OVER (PARTITION BY huanzhe ORDER BY addtime DESC) as rn,
                           CASE
                               WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) >= 180
                                    OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 110
                                    OR CAST(xuetangzhi AS DECIMAL(4,2)) >= 11.1
                                    OR CAST(xuetangzhi AS DECIMAL(4,2)) < 3.9
                               THEN 60
                               WHEN (CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140
                                     AND CAST(xueyashousuoya AS DECIMAL(5,1)) < 180)
                                    OR (CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 90
                                        AND CAST(xueyashuzhangya AS DECIMAL(5,1)) < 110)
                                    OR (CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0
                                        AND CAST(xuetangzhi AS DECIMAL(4,2)) < 11.1)
                               THEN 30
                               ELSE 0
                           END as risk_score
                    FROM jiankangshuju
                    WHERE huanzhe IS NOT NULL AND huanzhe != '' {doctor_filter}
                ) ranked
                WHERE rn = 1 {risk_condition}
                ORDER BY risk_score DESC, addtime DESC
                LIMIT {limit} OFFSET {offset}
            """
            cursor.execute(data_sql)
            rows = cursor.fetchall()

            patients = []
            for row in rows:
                risk_score = 0
                risk_factors = []
                systolic = float(row[4]) if row[4] else 0
                diastolic = float(row[5]) if row[5] else 0
                blood_sugar = float(row[6]) if row[6] else 0
                heart_rate = int(float(row[7])) if row[7] else 0

                # 计算风险评分和风险因素
                if systolic >= 180 or diastolic >= 110:
                    risk_score += 40
                    risk_factors.append(f'血压过高({systolic}/{diastolic}mmHg)')
                elif systolic >= 140 or diastolic >= 90:
                    risk_score += 20
                    risk_factors.append(f'血压偏高({systolic}/{diastolic}mmHg)')

                if blood_sugar >= 11.1 or blood_sugar < 3.9:
                    risk_score += 35
                    if blood_sugar < 3.9:
                        risk_factors.append(f'低血糖({blood_sugar}mmol/L)')
                    else:
                        risk_factors.append(f'血糖过高({blood_sugar}mmol/L)')
                elif blood_sugar >= 7.0:
                    risk_score += 15
                    risk_factors.append(f'血糖偏高({blood_sugar}mmol/L)')

                if heart_rate > 100 or heart_rate < 60:
                    risk_score += 15
                    risk_factors.append(f'心率异常({int(heart_rate)}次/分)')
                elif heart_rate > 90 or heart_rate < 65:
                    risk_factors.append(f'心率偏快({int(heart_rate)}次/分)')

                risk_score = min(100, risk_score)

                patients.append({
                    'huanzhe': row[0],
                    'xingming': row[1],
                    'xingbie': row[2],
                    'nianling': row[3],
                    'systolic': systolic,
                    'diastolic': diastolic,
                    'blood_sugar': blood_sugar,
                    'heart_rate': heart_rate,
                    'jibingleixing': row[8] or '',
                    'addtime': str(row[9]) if row[9] else '',
                    'risk_level': '高危' if risk_score >= 60 else ('中危' if risk_score >= 30 else '正常'),
                    'risk_score': risk_score,
                    'risk_factors': risk_factors
                })

        data = {
            'list': patients,
            'total': total,
            'page': page,
            'limit': limit,
            'total_pages': (total + limit - 1) // limit
        }

        return JsonResponse({"code": 0, "msg": "成功", "data": data})

    except Exception as e:
        logger.error(f"获取重点关注患者失败: {e}")
        return JsonResponse({"code": 500, "msg": str(e), "data": {}})


# 导出的视图函数
def doctor_dashboard_summary(request):
    """今日概览"""
    return dashboard_api.get_today_summary(request)


def doctor_dashboard_alerts(request):
    """异常预警"""
    return dashboard_api.get_alerts(request)


def doctor_dashboard_focus_patients(request):
    """重点关注患者"""
    return dashboard_api.get_focus_patients(request)


def doctor_dashboard_risk_trends(request):
    """风险趋势"""
    return dashboard_api.get_risk_trends(request)


def doctor_dashboard_risk_distribution(request):
    """风险分布"""
    return dashboard_api.get_risk_distribution(request)


def doctor_dashboard_top_indicators(request):
    """异常指标TOP5"""
    return dashboard_api.get_top_abnormal_indicators(request)
