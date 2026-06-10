# coding:utf-8
"""
患者详情分析API接口

功能：
1. 智能诊断摘要 - 自动推断疾病、风险等级、评分、关键发现、并发症风险
2. 血压趋势图 - 双Y轴+参考线，展示收缩压/舒张压趋势
3. 血糖趋势图 - 空腹血糖+餐后血糖趋势
4. 体重/BMI趋势图 - 减重效果追踪
5. 详细指标分析表 - 各指标最新值、参考范围、趋势、评价
6. AI智能建议 - 用药调整、生活方式、检查建议、随访计划

设计理念：医生点击患者后，看到一个完整的病情分析报告+AI建议
"""

__author__ = "ila"

import logging
import math
from datetime import datetime, timedelta, date
from typing import Dict, List, Optional, Tuple
from collections import defaultdict
import statistics

from django.http import JsonResponse
from django.db.models import Count, Sum, Avg, Max, Min, Q, F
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


class PatientAnalysisAPI:
    """患者详情分析API类"""

    # 正常范围参考值
    NORMAL_RANGES = {
        'blood_pressure_systolic': {'min': 90, 'max': 140, 'unit': 'mmHg', 'name': '收缩压'},
        'blood_pressure_diastolic': {'min': 60, 'max': 90, 'unit': 'mmHg', 'name': '舒张压'},
        'blood_sugar_fasting': {'min': 3.9, 'max': 6.1, 'unit': 'mmol/L', 'name': '空腹血糖'},
        'blood_sugar_postprandial': {'min': 3.9, 'max': 7.8, 'unit': 'mmol/L', 'name': '餐后血糖'},
        'heart_rate': {'min': 60, 'max': 100, 'unit': '次/分钟', 'name': '心率'},
        'bmi': {'min': 18.5, 'max': 23.9, 'unit': 'kg/m²', 'name': 'BMI'},
        'cholesterol': {'min': 0, 'max': 200, 'unit': 'mg/dL', 'name': '总胆固醇'},
    }

    # 疾病诊断规则
    DISEASE_RULES = [
        {
            'name': '高血压3级',
            'condition': lambda d: d.get('systolic', 0) >= 180 or d.get('diastolic', 0) >= 110,
            'priority': 1
        },
        {
            'name': '高血压2级',
            'condition': lambda d: (d.get('systolic', 0) >= 160 and d.get('systolic', 0) < 180) or
                                   (d.get('diastolic', 0) >= 100 and d.get('diastolic', 0) < 110),
            'priority': 2
        },
        {
            'name': '高血压1级',
            'condition': lambda d: (d.get('systolic', 0) >= 140 and d.get('systolic', 0) < 160) or
                                   (d.get('diastolic', 0) >= 90 and d.get('diastolic', 0) < 100),
            'priority': 3
        },
        {
            'name': '糖尿病',
            'condition': lambda d: d.get('blood_sugar', 0) >= 7.0,
            'priority': 1
        },
        {
            'name': '空腹血糖受损',
            'condition': lambda d: 6.1 <= d.get('blood_sugar', 0) < 7.0,
            'priority': 4
        },
        {
            'name': '低血糖',
            'condition': lambda d: d.get('blood_sugar', 0) < 3.9 and d.get('blood_sugar', 0) > 0,
            'priority': 1
        },
        {
            'name': '心动过速',
            'condition': lambda d: d.get('heart_rate', 0) > 100,
            'priority': 3
        },
        {
            'name': '心动过缓',
            'condition': lambda d: 0 < d.get('heart_rate', 0) < 60,
            'priority': 3
        },
        {
            'name': '肥胖',
            'condition': lambda d: d.get('bmi', 0) >= 28,
            'priority': 4
        },
        {
            'name': '超重',
            'condition': lambda d: 24 <= d.get('bmi', 0) < 28,
            'priority': 5
        },
        {
            'name': '体重过轻',
            'condition': lambda d: 0 < d.get('bmi', 0) < 18.5,
            'priority': 5
        },
    ]

    def __init__(self):
        """初始化"""
        self.auth = Auth()
        self.common = Common()

    def _parse_request(self, request) -> dict:
        """解析请求参数"""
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

    def _get_patient_records(self, patient_id: str, doctor_id: str = None) -> List[dict]:
        """获取患者所有健康记录，可按医生ID过滤"""
        try:
            filter_params = {'huanzhe': patient_id}
            # 如果提供了doctor_id，则只显示该医生的患者数据
            if doctor_id:
                filter_params['zhuanjia_id'] = doctor_id

            records = jiankangshuju.objects.filter(**filter_params).order_by('addtime')

            result = []
            for r in records:
                result.append({
                    'id': r.huanzhe,  # huanzhe是模型主键，没有id属性
                    'huanzhe': r.huanzhe,
                    'xingming': r.xingming,
                    'xingbie': r.xingbie,
                    'nianling': r.nianling,
                    'shengao': r.shengao,
                    'tizhong': r.tizhong,
                    'xueyashousuoya': r.xueyashousuoya,
                    'xueyashuzhangya': r.xueyashuzhangya,
                    'xinlv': r.xinlv,
                    'xuetangzhi': r.xuetangzhi,
                    'danguchun': r.danguchun,
                    'jibingleixing': r.jibingleixing,
                    'xiyanshi': r.xiyanshi,
                    'yinjiushi': r.yinjiushi,
                    'addtime': r.addtime.strftime('%Y-%m-%d %H:%M:%S') if r.addtime else None,
                    'zhuanjia_id': r.zhuanjia_id,
                    'zhuanjia_name': r.zhuanjia_name,
                })
            return result
        except Exception as e:
            logger.error(f"获取患者记录失败: {e}")
            return []

    def _get_latest_record(self, patient_id: str) -> Optional[dict]:
        """获取患者最新健康记录"""
        records = self._get_patient_records(patient_id)
        if records:
            return records[-1]
        return None

    def _diagnose_diseases(self, metrics: dict) -> List[str]:
        """根据指标诊断疾病"""
        diseases = []
        for rule in sorted(self.DISEASE_RULES, key=lambda x: x['priority']):
            try:
                if rule['condition'](metrics):
                    diseases.append(rule['name'])
            except:
                continue
        return diseases

    def _calculate_risk_score(self, metrics: dict) -> Tuple[str, int, List[str]]:
        """
        计算综合风险评分
        返回: (风险等级, 风险评分, 风险因素列表)
        """
        risk_factors = []
        score = 0

        # 血压风险评估
        systolic = metrics.get('systolic', 0)
        diastolic = metrics.get('diastolic', 0)
        if systolic >= 180 or diastolic >= 110:
            score += 40
            risk_factors.append(f'血压严重升高({int(systolic)}/{int(diastolic)}mmHg)')
        elif systolic >= 140 or diastolic >= 90:
            score += 25
            risk_factors.append(f'血压偏高({int(systolic)}/{int(diastolic)}mmHg)')

        # 血糖风险评估
        blood_sugar = metrics.get('blood_sugar', 0)
        if blood_sugar >= 11.1:
            score += 35
            risk_factors.append(f'血糖严重升高({blood_sugar}mmol/L)')
        elif blood_sugar >= 7.0:
            score += 25
            risk_factors.append(f'血糖偏高({blood_sugar}mmol/L)')
        elif 0 < blood_sugar < 3.9:
            score += 30
            risk_factors.append(f'低血糖风险({blood_sugar}mmol/L)')

        # 心率风险评估
        heart_rate = metrics.get('heart_rate', 0)
        if heart_rate > 100:
            score += 15
            risk_factors.append(f'心动过速({int(heart_rate)}次/分)')
        elif 0 < heart_rate < 60:
            score += 15
            risk_factors.append(f'心动过缓({int(heart_rate)}次/分)')

        # BMI风险评估
        bmi = metrics.get('bmi', 0)
        if bmi >= 28:
            score += 15
            risk_factors.append(f'肥胖(BMI={bmi})')
        elif bmi >= 24:
            score += 8
            risk_factors.append(f'超重(BMI={bmi})')
        elif 0 < bmi < 18.5:
            score += 5
            risk_factors.append(f'体重过轻(BMI={bmi})')

        # 确定风险等级
        score = min(100, score)
        if score >= 60:
            risk_level = '高危'
        elif score >= 30:
            risk_level = '中危'
        else:
            risk_level = '正常'

        return risk_level, score, risk_factors

    def _calculate_cardiovascular_risk(self, metrics: dict, records: List[dict]) -> dict:
        """
        计算心血管并发症风险（10年风险预测）
        基于简化的Framingham风险模型
        """
        try:
            age = self._safe_float(metrics.get('age', 50))
            systolic = self._safe_float(metrics.get('systolic', 120))
            is_smoker = metrics.get('smoking', '无') in ['有', '是', '吸烟']
            is_diabetic = metrics.get('blood_sugar', 0) >= 7.0

            # 简化风险计算
            base_risk = 5  # 基础风险5%

            # 年龄因素
            if age >= 70:
                base_risk += 15
            elif age >= 60:
                base_risk += 10
            elif age >= 50:
                base_risk += 5

            # 血压因素
            if systolic >= 160:
                base_risk += 8
            elif systolic >= 140:
                base_risk += 5

            # 吸烟因素
            if is_smoker:
                base_risk += 5

            # 糖尿病因素
            if is_diabetic:
                base_risk += 7

            risk_percent = min(50, base_risk)

            if risk_percent >= 20:
                level = '高风险'
            elif risk_percent >= 10:
                level = '中风险'
            else:
                level = '低风险'

            return {
                'ten_year_risk': f'{risk_percent}%',
                'level': level,
                'factors': {
                    'age': age,
                    'systolic': systolic,
                    'smoking': is_smoker,
                    'diabetic': is_diabetic
                }
            }
        except Exception as e:
            logger.error(f"计算心血管风险失败: {e}")
            return {'ten_year_risk': '无法评估', 'level': '未知'}

    def get_diagnosis_summary(self, request) -> JsonResponse:
        """
        智能诊断摘要

        返回:
            - 主要诊断: 自动推断的疾病
            - 风险等级: 综合评估
            - 风险评分: 0-100分
            - 关键发现: 异常指标总结
            - 并发症风险: 心脑血管事件10年风险预测
            - AI建议摘要: 最核心的1-2条建议
        """
        try:
            req_dict = self._parse_request(request)
            patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')

            if not patient_id:
                return self._error_response(system_error_code, "缺少患者ID")

            # 获取当前登录医生的账号，用于过滤数据
            current_doctor = request.session.get('params', {}).get('zhanghao')

            # 获取患者记录（按医生过滤）
            records = self._get_patient_records(patient_id, current_doctor)

            # 如果没有记录，返回空数据而非错误，让前端显示空状态
            if not records:
                data = {
                    'patient_id': patient_id,
                    'patient_name': '',
                    'diagnosis': [],
                    'primary_diagnosis': '暂无数据',
                    'risk_level': '未知',
                    'risk_score': 0,
                    'risk_factors': [],
                    'cardiovascular_risk': {'ten_year_risk': '无法评估', 'level': '未知', 'factors': {}},
                    'ai_summary': '暂无健康数据，请先收集患者健康记录后进行分析。',
                    'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'latest_record_time': None,
                    'attendingDoctor': '未分配'
                }
                return self._success_response(data)

            latest = records[-1]

            # 提取关键指标
            metrics = {
                'systolic': self._safe_float(latest.get('xueyashousuoya')),
                'diastolic': self._safe_float(latest.get('xueyashuzhangya')),
                'blood_sugar': self._safe_float(latest.get('xuetangzhi')),
                'heart_rate': self._safe_float(latest.get('xinlv')),
                'bmi': self._calculate_bmi(latest.get('shengao'), latest.get('tizhong')),
                'age': self._safe_float(latest.get('nianling')),
                'smoking': latest.get('xiyanshi', ''),
                'cholesterol': self._safe_float(latest.get('danguchun'))
            }

            # 诊断疾病
            diseases = self._diagnose_diseases(metrics)

            # 计算风险
            risk_level, risk_score, risk_factors = self._calculate_risk_score(metrics)

            # 计算心血管风险
            cv_risk = self._calculate_cardiovascular_risk(metrics, records)

            # 生成AI建议摘要
            ai_summary = self._generate_ai_summary(diseases, risk_level, risk_factors)

            data = {
                'patient_id': patient_id,
                'patient_name': latest.get('xingming', ''),
                'patient_gender': latest.get('xingbie', ''),
                'diagnosis': diseases,
                'primary_diagnosis': diseases[0] if diseases else '暂无明确诊断',
                'risk_level': risk_level,
                'risk_score': risk_score,
                'risk_factors': risk_factors,
                'cardiovascular_risk': cv_risk,
                'ai_summary': ai_summary,
                'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'latest_record_time': latest.get('addtime'),
                'attendingDoctor': latest.get('zhuanjia_name', '') or latest.get('zhuanjia_id', '未分配')
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取智能诊断摘要失败: {e}")
            return self._error_response(system_error_code, f"获取智能诊断摘要失败: {str(e)}")

    def _generate_ai_summary(self, diseases: List[str], risk_level: str, risk_factors: List[str]) -> str:
        """生成AI建议摘要"""
        if not diseases:
            return "患者各项指标基本正常，建议保持健康生活方式，定期复查。"

        summary_parts = []
        if risk_level == '高危':
            summary_parts.append("患者存在多个高风险因素，需紧急干预。")
        elif risk_level == '中危':
            summary_parts.append("患者存在一定健康风险，需积极干预。")

        if '高血压' in str(diseases):
            summary_parts.append("建议加强血压监测，必要时调整降压方案。")
        if '糖尿病' in str(diseases) or '血糖' in str(diseases):
            summary_parts.append("需严格控制血糖，注意饮食管理。")

        return ' '.join(summary_parts) if summary_parts else "建议定期复查，关注指标变化。"

    def get_blood_pressure_trend(self, request) -> JsonResponse:
        """
        血压趋势图数据

        返回双Y轴+参考线的数据:
            - 收缩压曲线数据
            - 舒张压曲线数据
            - 正常范围标注
            - 警戒线标注
            - 异常点标注
            - 统计值: 均值、达标率
        """
        try:
            req_dict = self._parse_request(request)
            patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')
            days = int(req_dict.get('days', 30))
            hourly = req_dict.get('hourly', 'false').lower() == 'true'

            if not patient_id:
                return self._error_response(system_error_code, "缺少患者ID")

            current_doctor = request.session.get('params', {}).get('zhanghao')
            records = self._get_patient_records(patient_id, current_doctor)

            # 筛选时间范围内的数据
            if days > 0:
                start_date = datetime.now() - timedelta(days=days)
                records = [r for r in records if r.get('addtime') and
                          datetime.strptime(r['addtime'], '%Y-%m-%d %H:%M:%S') >= start_date]

            # 如果是小时视图(1天)，按小时分组
            if hourly:
                # 按小时分组统计
                hourly_data = {i: {'systolic': [], 'diastolic': []} for i in range(24)}
                for r in records:
                    if r.get('xueyashousuoya') or r.get('xueyashuzhangya'):
                        record_time = datetime.strptime(r.get('addtime'), '%Y-%m-%d %H:%M:%S')
                        hour = record_time.hour
                        sys_val = self._safe_float(r.get('xueyashousuoya'))
                        dia_val = self._safe_float(r.get('xueyashuzhangya'))
                        if sys_val > 0:
                            hourly_data[hour]['systolic'].append(sys_val)
                        if dia_val > 0:
                            hourly_data[hour]['diastolic'].append(dia_val)

                # 构建时间线和数据
                timeline = [f'{i}:00' for i in range(24)]
                systolic_data = []
                diastolic_data = []
                for i in range(24):
                    sys_vals = hourly_data[i]['systolic']
                    dia_vals = hourly_data[i]['diastolic']
                    systolic_data.append(round(statistics.mean(sys_vals), 1) if sys_vals else 0)
                    diastolic_data.append(round(statistics.mean(dia_vals), 1) if dia_vals else 0)

                # 异常点标记
                abnormal_points = []
                for i in range(24):
                    if systolic_data[i] >= 140 or diastolic_data[i] >= 90:
                        abnormal_points.append({
                            'index': i,
                            'systolic': systolic_data[i],
                            'diastolic': diastolic_data[i],
                            'type': '偏高'
                        })
                    elif systolic_data[i] < 90 or diastolic_data[i] < 60:
                        abnormal_points.append({
                            'index': i,
                            'systolic': systolic_data[i],
                            'diastolic': diastolic_data[i],
                            'type': '偏低'
                        })
            else:
                # 原始按记录提取数据
                timeline = []
                systolic_data = []
                diastolic_data = []
                abnormal_points = []

                for i, r in enumerate(records):
                    if r.get('xueyashousuoya') or r.get('xueyashuzhangya'):
                        timeline.append(r.get('addtime', f'记录{i+1}'))

                        sys_val = self._safe_float(r.get('xueyashousuoya'))
                        dia_val = self._safe_float(r.get('xueyashuzhangya'))

                        systolic_data.append(sys_val)
                        diastolic_data.append(dia_val)

                        # 标记异常点
                        if sys_val >= 140 or dia_val >= 90:
                            abnormal_points.append({
                                'index': len(timeline) - 1,
                                'systolic': sys_val,
                                'diastolic': dia_val,
                                'type': '偏高'
                            })
                        elif sys_val < 90 or dia_val < 60:
                            abnormal_points.append({
                                'index': len(timeline) - 1,
                                'systolic': sys_val,
                                'diastolic': dia_val,
                                'type': '偏低'
                            })

            # 计算统计值
            valid_systolic = [v for v in systolic_data if v > 0]
            valid_diastolic = [v for v in diastolic_data if v > 0]

            stats = {
                'systolic_avg': round(statistics.mean(valid_systolic), 1) if valid_systolic else 0,
                'diastolic_avg': round(statistics.mean(valid_diastolic), 1) if valid_diastolic else 0,
                'systolic_max': max(valid_systolic) if valid_systolic else 0,
                'systolic_min': min(valid_systolic) if valid_systolic else 0,
                'diastolic_max': max(valid_diastolic) if valid_diastolic else 0,
                'diastolic_min': min(valid_diastolic) if valid_diastolic else 0,
            }

            # 计算达标率
            normal_count = sum(1 for i in range(len(systolic_data))
                              if 90 <= systolic_data[i] <= 140 and 60 <= diastolic_data[i] <= 90)
            total_count = len([v for v in systolic_data if v > 0])
            stats['control_rate'] = round(normal_count / total_count * 100, 1) if total_count > 0 else 0

            # 参考线配置
            reference_lines = {
                'systolic_normal_max': 140,  # 收缩压正常上限
                'systolic_warning': 160,      # 收缩压警戒线
                'diastolic_normal_max': 90,   # 舒张压正常上限
                'diastolic_warning': 100,     # 舒张压警戒线
                'systolic_normal_min': 90,    # 收缩压正常下限
                'diastolic_normal_min': 60,   # 舒张压正常下限
            }

            # 正常范围区域
            normal_range = {
                'systolic': {'min': 90, 'max': 140},
                'diastolic': {'min': 60, 'max': 90}
            }

            data = {
                'patient_id': patient_id,
                'timeline': timeline,
                'systolic_data': systolic_data,
                'diastolic_data': diastolic_data,
                'abnormal_points': abnormal_points,
                'reference_lines': reference_lines,
                'normal_range': normal_range,
                'statistics': stats,
                'data_count': len(timeline)
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取血压趋势失败: {e}")
            return self._error_response(system_error_code, f"获取血压趋势失败: {str(e)}")

    def get_blood_sugar_trend(self, request) -> JsonResponse:
        """
        血糖趋势图数据

        返回:
            - 空腹血糖曲线
            - 餐后血糖曲线（如有数据）
            - 目标范围填充
            - 低血糖事件标注
            - 统计值: 均值、TIR（目标范围内时间）
        """
        try:
            req_dict = self._parse_request(request)
            patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')
            days = int(req_dict.get('days', 30))
            hourly = req_dict.get('hourly', 'false').lower() == 'true'

            if not patient_id:
                return self._error_response(system_error_code, "缺少患者ID")

            current_doctor = request.session.get('params', {}).get('zhanghao')
            records = self._get_patient_records(patient_id, current_doctor)

            # 筛选时间范围
            if days > 0:
                start_date = datetime.now() - timedelta(days=days)
                records = [r for r in records if r.get('addtime') and
                          datetime.strptime(r['addtime'], '%Y-%m-%d %H:%M:%S') >= start_date]

            # 如果是小时视图(1天)，按小时分组
            if hourly:
                hourly_data = {i: [] for i in range(24)}
                for r in records:
                    if r.get('xuetangzhi'):
                        record_time = datetime.strptime(r.get('addtime'), '%Y-%m-%d %H:%M:%S')
                        hour = record_time.hour
                        bs_val = self._safe_float(r.get('xuetangzhi'))
                        if bs_val > 0:
                            hourly_data[hour].append(bs_val)

                # 构建时间线和数据
                timeline = [f'{i}:00' for i in range(24)]
                blood_sugar_data = []
                low_sugar_events = []
                for i in range(24):
                    vals = hourly_data[i]
                    blood_sugar_data.append(round(statistics.mean(vals), 2) if vals else 0)
                    # 标记低血糖事件
                    if vals and min(vals) < 3.9:
                        low_sugar_events.append({
                            'index': i,
                            'value': min(vals),
                            'time': f'{i}:00'
                        })
            else:
                # 原始按记录提取数据
                timeline = []
                blood_sugar_data = []
                low_sugar_events = []

                for i, r in enumerate(records):
                    if r.get('xuetangzhi'):
                        timeline.append(r.get('addtime', f'记录{i+1}'))
                        bs_val = self._safe_float(r.get('xuetangzhi'))
                        blood_sugar_data.append(bs_val)

                        # 标记低血糖事件
                        if bs_val < 3.9:
                            low_sugar_events.append({
                                'index': len(timeline) - 1,
                                'value': bs_val,
                                'time': r.get('addtime')
                            })

            # 计算统计值
            valid_data = [v for v in blood_sugar_data if v > 0]

            stats = {
                'avg': round(statistics.mean(valid_data), 2) if valid_data else 0,
                'max': max(valid_data) if valid_data else 0,
                'min': min(valid_data) if valid_data else 0,
            }

            # 计算TIR（目标范围内时间比例）
            in_range_count = sum(1 for v in valid_data if 3.9 <= v <= 10.0)
            stats['tir'] = round(in_range_count / len(valid_data) * 100, 1) if valid_data else 0

            # 目标范围配置
            target_range = {
                'fasting': {'min': 3.9, 'max': 6.1},
                'postprandial': {'min': 3.9, 'max': 10.0}
            }

            # 参考线
            reference_lines = {
                'normal_max': 6.1,      # 正常上限
                'diabetes_threshold': 7.0,  # 糖尿病诊断阈值
                'low_sugar': 3.9,       # 低血糖阈值
                'high_sugar': 11.1,     # 高血糖阈值
            }

            data = {
                'patient_id': patient_id,
                'timeline': timeline,
                'blood_sugar_data': blood_sugar_data,
                'low_sugar_events': low_sugar_events,
                'target_range': target_range,
                'reference_lines': reference_lines,
                'statistics': stats,
                'data_count': len(timeline)
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取血糖趋势失败: {e}")
            return self._error_response(system_error_code, f"获取血糖趋势失败: {str(e)}")

    def get_weight_bmi_trend(self, request) -> JsonResponse:
        """
        体重/BMI趋势图数据

        返回:
            - 体重变化曲线
            - BMI变化曲线
            - 标准体重范围标注
            - 减重目标线（可配置）
        """
        try:
            req_dict = self._parse_request(request)
            patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')
            days = int(req_dict.get('days', 30))

            if not patient_id:
                return self._error_response(system_error_code, "缺少患者ID")

            current_doctor = request.session.get('params', {}).get('zhanghao')
            records = self._get_patient_records(patient_id, current_doctor)

            # 筛选时间范围
            if days > 0:
                start_date = datetime.now() - timedelta(days=days)
                records = [r for r in records if r.get('addtime') and
                          datetime.strptime(r['addtime'], '%Y-%m-%d %H:%M:%S') >= start_date]

            # 提取体重数据
            timeline = []
            weight_data = []
            bmi_data = []
            height = None

            for i, r in enumerate(records):
                if r.get('tizhong'):
                    timeline.append(r.get('addtime', f'记录{i+1}'))
                    weight_val = self._safe_float(r.get('tizhong'))
                    weight_data.append(weight_val)

                    # 计算BMI
                    if not height:
                        height = self._safe_float(r.get('shengao'))
                    if height and height > 0:
                        height_m = height / 100
                        bmi = round(weight_val / (height_m * height_m), 1)
                        bmi_data.append(bmi)
                    else:
                        bmi_data.append(None)

            # 计算统计值
            valid_weight = [v for v in weight_data if v > 0]
            valid_bmi = [v for v in bmi_data if v]

            stats = {
                'weight_avg': round(statistics.mean(valid_weight), 1) if valid_weight else 0,
                'weight_max': max(valid_weight) if valid_weight else 0,
                'weight_min': min(valid_weight) if valid_weight else 0,
                'weight_change': round(valid_weight[-1] - valid_weight[0], 1) if len(valid_weight) >= 2 else 0,
                'bmi_avg': round(statistics.mean(valid_bmi), 1) if valid_bmi else 0,
                'bmi_latest': valid_bmi[-1] if valid_bmi else 0,
            }

            # 标准体重范围（基于BMI 18.5-24计算）
            standard_weight_range = None
            if height and height > 0:
                height_m = height / 100
                standard_weight_range = {
                    'min': round(18.5 * height_m * height_m, 1),
                    'max': round(24 * height_m * height_m, 1)
                }

            # BMI标准范围
            bmi_range = {
                'underweight': 18.5,  # 偏瘦
                'normal_min': 18.5,
                'normal_max': 24,
                'overweight': 24,     # 超重
                'obese': 28           # 肥胖
            }

            data = {
                'patient_id': patient_id,
                'timeline': timeline,
                'weight_data': weight_data,
                'bmi_data': bmi_data,
                'standard_weight_range': standard_weight_range,
                'bmi_range': bmi_range,
                'statistics': stats,
                'height': height,
                'data_count': len(timeline)
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取体重BMI趋势失败: {e}")
            return self._error_response(system_error_code, f"获取体重BMI趋势失败: {str(e)}")

    def get_detailed_indicators(self, request) -> JsonResponse:
        """
        详细指标分析表

        返回各指标的:
            - 最新值
            - 参考范围
            - 趋势（上升/下降/稳定）
            - 评价（正常/偏高/偏低）
        """
        try:
            req_dict = self._parse_request(request)
            patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')

            if not patient_id:
                return self._error_response(system_error_code, "缺少患者ID")

            current_doctor = request.session.get('params', {}).get('zhanghao')
            records = self._get_patient_records(patient_id, current_doctor)

            # 如果没有记录，返回空数据而非错误
            if not records:
                data = {
                    'patient_id': patient_id,
                    'patient_name': '',
                    'indicators': [],
                    'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                return self._success_response(data)

            latest = records[-1]

            # 分析各指标
            indicators = []

            # 收缩压
            indicators.append(self._analyze_indicator(
                'xueyashousuoya', '收缩压', latest.get('xueyashousuoya'),
                90, 140, 'mmHg', records, 'xueyashousuoya'
            ))

            # 舒张压
            indicators.append(self._analyze_indicator(
                'xueyashuzhangya', '舒张压', latest.get('xueyashuzhangya'),
                60, 90, 'mmHg', records, 'xueyashuzhangya'
            ))

            # 血糖
            indicators.append(self._analyze_indicator(
                'xuetangzhi', '血糖', latest.get('xuetangzhi'),
                3.9, 6.1, 'mmol/L', records, 'xuetangzhi'
            ))

            # 心率
            indicators.append(self._analyze_indicator(
                'xinlv', '心率', latest.get('xinlv'),
                60, 100, '次/分钟', records, 'xinlv'
            ))

            # 体重
            indicators.append(self._analyze_indicator(
                'tizhong', '体重', latest.get('tizhong'),
                None, None, 'kg', records, 'tizhong'
            ))

            # BMI
            bmi = self._calculate_bmi(latest.get('shengao'), latest.get('tizhong'))
            indicators.append(self._analyze_indicator(
                'bmi', 'BMI', bmi,
                18.5, 24, 'kg/m²', None, None
            ))

            # 胆固醇
            indicators.append(self._analyze_indicator(
                'danguchun', '胆固醇', latest.get('danguchun'),
                0, 200, 'mg/dL', records, 'danguchun'
            ))

            data = {
                'patient_id': patient_id,
                'patient_name': latest.get('xingming', ''),
                'indicators': indicators,
                'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取详细指标分析失败: {e}")
            return self._error_response(system_error_code, f"获取详细指标分析失败: {str(e)}")

    def _analyze_indicator(self, key: str, name: str, value, min_val: float, max_val: float,
                           unit: str, records: List[dict], field: str) -> dict:
        """分析单个指标"""
        value = self._safe_float(value)

        # 确定评价
        if min_val is not None and max_val is not None:
            if value < min_val:
                status = '偏低'
                status_class = 'warning'
            elif value > max_val:
                status = '偏高'
                status_class = 'danger'
            else:
                status = '正常'
                status_class = 'normal'
        else:
            status = '-'
            status_class = 'unknown'

        # 计算趋势
        trend = '→'
        if records and field:
            values = [self._safe_float(r.get(field)) for r in records if r.get(field)]
            if len(values) >= 2:
                recent = values[-3:] if len(values) >= 3 else values
                earlier = values[:-3] if len(values) >= 6 else values[:len(values)//2]

                recent_avg = statistics.mean(recent) if recent else 0
                earlier_avg = statistics.mean(earlier) if earlier else 0

                if earlier_avg > 0:
                    change = (recent_avg - earlier_avg) / earlier_avg * 100
                    if change > 5:
                        trend = '↑'
                    elif change < -5:
                        trend = '↓'

        return {
            'key': key,
            'name': name,
            'value': value if value else '-',
            'unit': unit,
            'reference_min': min_val,
            'reference_max': max_val,
            'reference_range': f'{min_val}-{max_val}' if min_val is not None else '-',
            'trend': trend,
            'status': status,
            'status_class': status_class
        }

    def get_ai_recommendations(self, request) -> JsonResponse:
        """
        AI智能建议

        基于数据分析+临床指南生成:
            - 用药调整建议
            - 生活方式建议
            - 检查建议
            - 随访计划
        """
        try:
            req_dict = self._parse_request(request)
            patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')

            if not patient_id:
                return self._error_response(system_error_code, "缺少患者ID")

            current_doctor = request.session.get('params', {}).get('zhanghao')
            records = self._get_patient_records(patient_id, current_doctor)

            # 如果没有记录，返回空建议而非错误
            if not records:
                data = {
                    'patient_id': patient_id,
                    'patient_name': '',
                    'diagnosis': [],
                    'risk_level': '未知',
                    'risk_score': 0,
                    'medication_advice': [],
                    'lifestyle_advice': [{
                        'category': '健康',
                        'content': '暂无健康数据',
                        'detail': '请先收集患者健康记录后再获取个性化建议'
                    }],
                    'examination_advice': [],
                    'followup_plan': {
                        'next_visit': '待定',
                        'frequency': '待定',
                        'monitoring': ['等待数据收集'],
                        'alert': '暂无数据，无法生成随访计划'
                    },
                    'generation_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                return self._success_response(data)

            latest = records[-1]

            # 提取指标
            metrics = {
                'systolic': self._safe_float(latest.get('xueyashousuoya')),
                'diastolic': self._safe_float(latest.get('xueyashuzhangya')),
                'blood_sugar': self._safe_float(latest.get('xuetangzhi')),
                'heart_rate': self._safe_float(latest.get('xinlv')),
                'bmi': self._calculate_bmi(latest.get('shengao'), latest.get('tizhong')),
                'cholesterol': self._safe_float(latest.get('danguchun'))
            }

            # 诊断疾病
            diseases = self._diagnose_diseases(metrics)

            # 计算风险
            risk_level, risk_score, risk_factors = self._calculate_risk_score(metrics)

            # 生成各类建议
            medication_advice = self._generate_medication_advice(diseases, metrics)
            lifestyle_advice = self._generate_lifestyle_advice(diseases, metrics)
            examination_advice = self._generate_examination_advice(diseases, metrics)
            followup_plan = self._generate_followup_plan(diseases, risk_level)

            data = {
                'patient_id': patient_id,
                'patient_name': latest.get('xingming', ''),
                'diagnosis': diseases,
                'risk_level': risk_level,
                'risk_score': risk_score,
                'medication_advice': medication_advice,
                'lifestyle_advice': lifestyle_advice,
                'examination_advice': examination_advice,
                'followup_plan': followup_plan,
                'generation_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取AI建议失败: {e}")
            return self._error_response(system_error_code, f"获取AI建议失败: {str(e)}")

    def _generate_medication_advice(self, diseases: List[str], metrics: dict) -> List[dict]:
        """生成用药调整建议"""
        advice = []

        if '高血压3级' in diseases:
            advice.append({
                'type': '紧急',
                'content': '血压严重升高，建议紧急就医调整降压方案',
                'detail': '可考虑联合用药，如ACEI+CCB或ARB+利尿剂'
            })
        elif '高血压2级' in diseases:
            advice.append({
                'type': '重要',
                'content': '血压控制不理想，建议调整降压方案',
                'detail': '可考虑增加剂量或联合用药'
            })
        elif '高血压1级' in diseases:
            advice.append({
                'type': '一般',
                'content': '血压轻度升高，建议加强生活方式干预',
                'detail': '如3个月后血压仍未达标，考虑启动药物治疗'
            })

        if '糖尿病' in diseases:
            advice.append({
                'type': '重要',
                'content': '血糖控制需要加强',
                'detail': '建议复查糖化血红蛋白，评估是否需要调整降糖方案'
            })

        return advice

    def _generate_lifestyle_advice(self, diseases: List[str], metrics: dict) -> List[dict]:
        """生成生活方式建议"""
        advice = []

        # 饮食建议
        if '高血压' in str(diseases):
            advice.append({
                'category': '饮食',
                'content': '低盐饮食，每日盐摄入<6g',
                'detail': '避免高盐食物如腌制品、加工肉类'
            })

        if '糖尿病' in str(diseases) or '血糖' in str(diseases):
            advice.append({
                'category': '饮食',
                'content': '控制碳水化合物摄入',
                'detail': '选择低GI食物，少食多餐'
            })

        # 运动建议
        bmi = metrics.get('bmi', 0)
        if bmi >= 24 or '高血压' in str(diseases) or '糖尿病' in str(diseases):
            advice.append({
                'category': '运动',
                'content': '建议每周至少150分钟中等强度有氧运动',
                'detail': '如快走、游泳、骑自行车，每次30分钟以上'
            })

        # 体重管理
        if bmi >= 28:
            advice.append({
                'category': '体重管理',
                'content': f'建议减重{(bmi - 24) * (metrics.get("height", 170) / 100) ** 2:.1f}kg以上',
                'detail': '目标是BMI降至24以下'
            })
        elif bmi >= 24:
            advice.append({
                'category': '体重管理',
                'content': '建议适当控制体重',
                'detail': '目标是BMI维持在18.5-24之间'
            })

        return advice

    def _generate_examination_advice(self, diseases: List[str], metrics: dict) -> List[dict]:
        """生成检查建议"""
        advice = []

        if '高血压' in str(diseases):
            advice.append({
                'urgency': '立即',
                'content': '24小时动态血压监测',
                'reason': '了解血压波动规律，评估降压效果'
            })
            advice.append({
                'urgency': '3个月内',
                'content': '心电图、心脏超声检查',
                'reason': '评估心脏结构和功能'
            })

        if '糖尿病' in str(diseases):
            advice.append({
                'urgency': '1个月内',
                'content': '糖化血红蛋白、肾功能、眼底检查',
                'reason': '评估血糖控制情况和并发症'
            })

        if metrics.get('bmi', 0) >= 28:
            advice.append({
                'urgency': '建议',
                'content': '血脂全套、肝功能检查',
                'reason': '排除脂肪肝等代谢问题'
            })

        return advice

    def _generate_followup_plan(self, diseases: List[str], risk_level: str) -> dict:
        """生成随访计划"""
        if risk_level == '高危':
            return {
                'next_visit': (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d'),
                'frequency': '每周复诊',
                'monitoring': ['每日血压监测', '每日血糖监测'],
                'alert': '如出现严重不适请立即就医'
            }
        elif risk_level == '中危':
            return {
                'next_visit': (datetime.now() + timedelta(days=30)).strftime('%Y-%m-%d'),
                'frequency': '每月复诊',
                'monitoring': ['每周血压监测2-3次', '每周血糖监测2-3次'],
                'alert': '注意观察指标变化'
            }
        else:
            return {
                'next_visit': (datetime.now() + timedelta(days=90)).strftime('%Y-%m-%d'),
                'frequency': '每季度复诊',
                'monitoring': ['定期健康体检'],
                'alert': '保持健康生活方式'
            }


# 创建API实例
patient_analysis_api = PatientAnalysisAPI()


# 导出的视图函数
def patient_analysis_diagnosis(request):
    """智能诊断摘要"""
    return patient_analysis_api.get_diagnosis_summary(request)


def patient_analysis_bp_trend(request):
    """血压趋势图"""
    return patient_analysis_api.get_blood_pressure_trend(request)


def patient_analysis_bs_trend(request):
    """血糖趋势图"""
    return patient_analysis_api.get_blood_sugar_trend(request)


def patient_analysis_weight_trend(request):
    """体重BMI趋势图"""
    return patient_analysis_api.get_weight_bmi_trend(request)


def patient_analysis_indicators(request):
    """详细指标分析"""
    return patient_analysis_api.get_detailed_indicators(request)


def patient_analysis_ai_recommendations(request):
    """AI智能建议"""
    return patient_analysis_api.get_ai_recommendations(request)


def patient_analysis_all(request):
    """获取患者完整分析数据（一次性获取所有数据）"""
    try:
        req_dict = patient_analysis_api._parse_request(request)
        patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')

        if not patient_id:
            return patient_analysis_api._error_response(system_error_code, "缺少患者ID")

        # 模拟调用各个接口获取数据
        # 这里简化处理，直接调用内部方法
        records = patient_analysis_api._get_patient_records(patient_id)
        if not records:
            return patient_analysis_api._error_response(system_error_code, "未找到患者健康数据")

        latest = records[-1]

        # 提取关键指标
        metrics = {
            'systolic': patient_analysis_api._safe_float(latest.get('xueyashousuoya')),
            'diastolic': patient_analysis_api._safe_float(latest.get('xueyashuzhangya')),
            'blood_sugar': patient_analysis_api._safe_float(latest.get('xuetangzhi')),
            'heart_rate': patient_analysis_api._safe_float(latest.get('xinlv')),
            'bmi': patient_analysis_api._calculate_bmi(latest.get('shengao'), latest.get('tizhong')),
            'age': patient_analysis_api._safe_float(latest.get('nianling')),
            'smoking': latest.get('xiyanshi', ''),
            'cholesterol': patient_analysis_api._safe_float(latest.get('danguchun'))
        }

        # 诊断疾病
        diseases = patient_analysis_api._diagnose_diseases(metrics)

        # 计算风险
        risk_level, risk_score, risk_factors = patient_analysis_api._calculate_risk_score(metrics)

        # 心血管风险
        cv_risk = patient_analysis_api._calculate_cardiovascular_risk(metrics, records)

        # AI建议
        medication_advice = patient_analysis_api._generate_medication_advice(diseases, metrics)
        lifestyle_advice = patient_analysis_api._generate_lifestyle_advice(diseases, metrics)
        examination_advice = patient_analysis_api._generate_examination_advice(diseases, metrics)
        followup_plan = patient_analysis_api._generate_followup_plan(diseases, risk_level)

        data = {
            'patient_id': patient_id,
            'patient_name': latest.get('xingming', ''),
            'diagnosis': {
                'primary': diseases[0] if diseases else '暂无明确诊断',
                'all': diseases
            },
            'risk': {
                'level': risk_level,
                'score': risk_score,
                'factors': risk_factors
            },
            'cardiovascular_risk': cv_risk,
            'recommendations': {
                'medication': medication_advice,
                'lifestyle': lifestyle_advice,
                'examination': examination_advice,
                'followup': followup_plan
            },
            'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }

        return patient_analysis_api._success_response(data)

    except Exception as e:
        logger.error(f"获取完整分析数据失败: {e}")
        return patient_analysis_api._error_response(system_error_code, f"获取完整分析数据失败: {str(e)}")


# ============== 第四阶段：深度分析API ==============

class DeepAnalysisAPI:
    """深度分析API类"""

    def __init__(self):
        self.auth = Auth()
        self.common = Common()

    def _parse_request(self, request) -> dict:
        """解析请求参数"""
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
        msg = {"code": normal_code, "msg": mes.normal_code, "data": data}
        return JsonResponse(msg, encoder=CustomJsonEncoder)

    def _error_response(self, code: int, message: str) -> JsonResponse:
        """错误响应"""
        msg = {"code": code, "msg": message, "data": {}}
        return JsonResponse(msg, encoder=CustomJsonEncoder)

    def _safe_float(self, value, default=0.0) -> float:
        """安全转换为浮点数"""
        if value is None:
            return default
        try:
            return float(value)
        except (ValueError, TypeError):
            return default

    def _get_patient_records(self, patient_id: str, doctor_id: str = None) -> List[dict]:
        """获取患者所有健康记录，可按医生ID过滤"""
        try:
            filter_params = {'huanzhe': patient_id}
            if doctor_id:
                filter_params['zhuanjia_id'] = doctor_id

            records = jiankangshuju.objects.filter(**filter_params).order_by('addtime')
            result = []
            for r in records:
                result.append({
                    'id': r.huanzhe,  # huanzhe是模型主键，没有id属性
                    'huanzhe': r.huanzhe,
                    'xingming': r.xingming,
                    'xueyashousuoya': r.xueyashousuoya,
                    'xueyashuzhangya': r.xueyashuzhangya,
                    'xinlv': r.xinlv,
                    'xuetangzhi': r.xuetangzhi,
                    'danguchun': r.danguchun,
                    'tizhong': r.tizhong,
                    'shengao': r.shengao,
                    'nianling': r.nianling,
                    'xiyanshi': r.xiyanshi,
                    'yinjiushi': r.yinjiushi,
                    'jibingleixing': r.jibingleixing,
                    'addtime': r.addtime.strftime('%Y-%m-%d %H:%M:%S') if r.addtime else None,
                    'zhuanjia_id': r.zhuanjia_id,
                    'zhuanjia_name': r.zhuanjia_name,
                })
            return result
        except Exception as e:
            logger.error(f"获取患者记录失败: {e}")
            return []

    def get_bp_variability(self, request) -> JsonResponse:
        """
        血压变异性分析（箱线图数据）

        返回:
            - 收缩压分布（按时间段分组）
            - 舒张压分布
            - 各时段统计值（最小值、Q1、中位数、Q3、最大值）
            - 异常波动识别
        """
        try:
            req_dict = self._parse_request(request)
            patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')

            if not patient_id:
                return self._error_response(system_error_code, "缺少患者ID")

            current_doctor = request.session.get('params', {}).get('zhanghao')
            records = self._get_patient_records(patient_id, current_doctor)
            if not records:
                # 返回空数据而非错误
                data = {
                    'patient_id': patient_id,
                    'boxplot_data': [],
                    'variability': {},
                    'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                return self._success_response(data)

            # 按时间段分组（近7天、近30天、近90天、全部）
            now = datetime.now()
            groups = {
                '近7天': [],
                '近30天': [],
                '近90天': [],
                '全部': []
            }

            for r in records:
                if not r.get('addtime'):
                    continue
                record_time = datetime.strptime(r['addtime'], '%Y-%m-%d %H:%M:%S')
                days_diff = (now - record_time).days

                if days_diff <= 7:
                    groups['近7天'].append(r)
                if days_diff <= 30:
                    groups['近30天'].append(r)
                if days_diff <= 90:
                    groups['近90天'].append(r)
                groups['全部'].append(r)

            # 计算各组的箱线图数据
            boxplot_data = []
            for period, group_records in groups.items():
                if not group_records:
                    continue

                systolic_values = [self._safe_float(r.get('xueyashousuoya')) for r in group_records if r.get('xueyashousuoya')]
                diastolic_values = [self._safe_float(r.get('xueyashuzhangya')) for r in group_records if r.get('xueyashuzhangya')]

                if systolic_values:
                    systolic_values.sort()
                    n = len(systolic_values)

                    boxplot_data.append({
                        'period': period,
                        'metric': '收缩压',
                        'min': min(systolic_values),
                        'q1': systolic_values[n // 4] if n >= 4 else systolic_values[0],
                        'median': statistics.median(systolic_values),
                        'q3': systolic_values[3 * n // 4] if n >= 4 else systolic_values[-1],
                        'max': max(systolic_values),
                        'mean': statistics.mean(systolic_values),
                        'std': statistics.stdev(systolic_values) if n >= 2 else 0,
                        'count': n,
                        'iqr': systolic_values[3 * n // 4] - systolic_values[n // 4] if n >= 4 else 0
                    })

                if diastolic_values:
                    diastolic_values.sort()
                    n = len(diastolic_values)

                    boxplot_data.append({
                        'period': period,
                        'metric': '舒张压',
                        'min': min(diastolic_values),
                        'q1': diastolic_values[n // 4] if n >= 4 else diastolic_values[0],
                        'median': statistics.median(diastolic_values),
                        'q3': diastolic_values[3 * n // 4] if n >= 4 else diastolic_values[-1],
                        'max': max(diastolic_values),
                        'mean': statistics.mean(diastolic_values),
                        'std': statistics.stdev(diastolic_values) if n >= 2 else 0,
                        'count': n,
                        'iqr': diastolic_values[3 * n // 4] - diastolic_values[n // 4] if n >= 4 else 0
                    })

            # 计算血压变异性指标
            all_systolic = [self._safe_float(r.get('xueyashousuoya')) for r in records if r.get('xueyashousuoya')]
            variability = {}
            if len(all_systolic) >= 2:
                variability = {
                    'std': round(statistics.stdev(all_systolic), 2),
                    'cv': round(statistics.stdev(all_systolic) / statistics.mean(all_systolic) * 100, 2) if statistics.mean(all_systolic) > 0 else 0,
                    'range': max(all_systolic) - min(all_systolic),
                    'assessment': '血压波动较大' if statistics.stdev(all_systolic) > 15 else '血压波动正常'
                }

            data = {
                'patient_id': patient_id,
                'boxplot_data': boxplot_data,
                'variability': variability,
                'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取血压变异性分析失败: {e}")
            return self._error_response(system_error_code, f"获取血压变异性分析失败: {str(e)}")

    def get_cardiovascular_radar(self, request) -> JsonResponse:
        """
        心血管风险评估（雷达图数据）

        多维度评估:
            - 血压
            - 血糖
            - 血脂
            - 体重
            - 年龄
            - 生活习惯
        """
        try:
            req_dict = self._parse_request(request)
            patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')

            if not patient_id:
                return self._error_response(system_error_code, "缺少患者ID")

            current_doctor = request.session.get('params', {}).get('zhanghao')
            records = self._get_patient_records(patient_id, current_doctor)
            if not records:
                # 返回空数据而非错误
                data = {
                    'patient_id': patient_id,
                    'patient_name': '',
                    'dimensions': [],
                    'overall_risk': '无法评估',
                    'total_score': 0,
                    'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                return self._success_response(data)

            latest = records[-1]

            # 计算各维度得分（0-100，越高风险越大）
            dimensions = []

            # 1. 血压评分
            systolic = self._safe_float(latest.get('xueyashousuoya'))
            diastolic = self._safe_float(latest.get('xueyashuzhangya'))
            bp_score = 0
            if systolic > 0:
                if systolic >= 180:
                    bp_score = 100
                elif systolic >= 160:
                    bp_score = 80
                elif systolic >= 140:
                    bp_score = 60
                elif systolic >= 130:
                    bp_score = 40
                elif systolic >= 120:
                    bp_score = 20
                else:
                    bp_score = 10
            dimensions.append({
                'name': '血压',
                'score': bp_score,
                'value': f'{int(systolic)}/{int(diastolic)}',
                'max': 100,
                'status': '危险' if bp_score >= 60 else ('注意' if bp_score >= 40 else '正常')
            })

            # 2. 血糖评分
            blood_sugar = self._safe_float(latest.get('xuetangzhi'))
            bs_score = 0
            if blood_sugar > 0:
                if blood_sugar >= 11.1:
                    bs_score = 100
                elif blood_sugar >= 7.0:
                    bs_score = 70
                elif blood_sugar >= 6.1:
                    bs_score = 50
                elif blood_sugar >= 5.6:
                    bs_score = 30
                else:
                    bs_score = 10
            dimensions.append({
                'name': '血糖',
                'score': bs_score,
                'value': f'{blood_sugar}',
                'max': 100,
                'status': '危险' if bs_score >= 60 else ('注意' if bs_score >= 40 else '正常')
            })

            # 3. 血脂评分
            cholesterol = self._safe_float(latest.get('danguchun'))
            lipid_score = 0
            if cholesterol > 0:
                if cholesterol >= 280:
                    lipid_score = 100
                elif cholesterol >= 240:
                    lipid_score = 70
                elif cholesterol >= 200:
                    lipid_score = 50
                elif cholesterol >= 170:
                    lipid_score = 30
                else:
                    lipid_score = 10
            dimensions.append({
                'name': '血脂',
                'score': lipid_score,
                'value': f'{int(cholesterol)}',
                'max': 100,
                'status': '危险' if lipid_score >= 60 else ('注意' if lipid_score >= 40 else '正常')
            })

            # 4. 体重/BMI评分
            height = self._safe_float(latest.get('shengao'))
            weight = self._safe_float(latest.get('tizhong'))
            bmi = 0
            bmi_score = 0
            if height and weight and height > 0:
                bmi = round(weight / ((height / 100) ** 2), 1)
                if bmi >= 35:
                    bmi_score = 100
                elif bmi >= 30:
                    bmi_score = 80
                elif bmi >= 28:
                    bmi_score = 65
                elif bmi >= 24:
                    bmi_score = 45
                elif bmi >= 18.5:
                    bmi_score = 10
                else:
                    bmi_score = 40  # 偏瘦
            dimensions.append({
                'name': '体重',
                'score': bmi_score,
                'value': f'{bmi}',
                'max': 100,
                'status': '危险' if bmi_score >= 60 else ('注意' if bmi_score >= 40 else '正常')
            })

            # 5. 年龄评分
            age = self._safe_float(latest.get('nianling'))
            age_score = 0
            if age > 0:
                if age >= 75:
                    age_score = 80
                elif age >= 65:
                    age_score = 60
                elif age >= 55:
                    age_score = 45
                elif age >= 45:
                    age_score = 30
                else:
                    age_score = 10
            dimensions.append({
                'name': '年龄',
                'score': age_score,
                'value': f'{int(age)}岁',
                'max': 100,
                'status': '注意' if age_score >= 45 else '正常'
            })

            # 6. 生活习惯评分
            smoking = latest.get('xiyanshi', '')
            drinking = latest.get('yinjiushi', '')
            habit_score = 0
            if smoking in ['有', '是', '吸烟', '经常']:
                habit_score += 50
            if drinking in ['有', '是', '饮酒', '经常']:
                habit_score += 30
            dimensions.append({
                'name': '生活习惯',
                'score': habit_score,
                'value': f'吸烟:{smoking or "无"},饮酒:{drinking or "无"}',
                'max': 100,
                'status': '危险' if habit_score >= 50 else ('注意' if habit_score >= 30 else '正常')
            })

            # 计算综合风险
            total_score = sum(d['score'] for d in dimensions) / len(dimensions)
            if total_score >= 60:
                overall_risk = '高风险'
            elif total_score >= 40:
                overall_risk = '中风险'
            else:
                overall_risk = '低风险'

            data = {
                'patient_id': patient_id,
                'patient_name': latest.get('xingming', ''),
                'dimensions': dimensions,
                'overall_risk': overall_risk,
                'total_score': round(total_score, 1),
                'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取心血管风险评估失败: {e}")
            return self._error_response(system_error_code, f"获取心血管风险评估失败: {str(e)}")

    def get_complication_matrix(self, request) -> JsonResponse:
        """
        并发症风险矩阵

        行: 并发症类型（心血管、肾脏、视网膜、足部）
        列: 风险因素（高血压、糖尿病、高血脂、吸烟）
        """
        try:
            req_dict = self._parse_request(request)
            patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')

            if not patient_id:
                return self._error_response(system_error_code, "缺少患者ID")

            current_doctor = request.session.get('params', {}).get('zhanghao')
            records = self._get_patient_records(patient_id, current_doctor)
            if not records:
                # 返回空数据而非错误
                data = {
                    'patient_id': patient_id,
                    'patient_name': '',
                    'risk_matrix': [],
                    'complications': [],
                    'risk_factors': [],
                    'summary': {},
                    'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                return self._success_response(data)

            latest = records[-1]

            # 评估风险因素存在情况
            systolic = self._safe_float(latest.get('xueyashousuoya'))
            diastolic = self._safe_float(latest.get('xueyashuzhangya'))
            blood_sugar = self._safe_float(latest.get('xuetangzhi'))
            cholesterol = self._safe_float(latest.get('danguchun'))
            smoking = latest.get('xiyanshi', '') in ['有', '是', '吸烟', '经常']

            has_hypertension = systolic >= 140 or diastolic >= 90
            has_diabetes = blood_sugar >= 7.0
            has_hyperlipidemia = cholesterol >= 200
            has_smoking = smoking

            # 并发症类型
            complications = ['心血管疾病', '肾脏疾病', '视网膜病变', '糖尿病足', '脑血管疾病']

            # 风险因素
            risk_factors = ['高血压', '糖尿病', '高血脂', '吸烟']

            # 风险矩阵（每种并发症对应各风险因素的风险程度）
            # 风险等级: 0-无风险, 1-低风险, 2-中风险, 3-高风险
            risk_matrix = []

            for comp in complications:
                row = {'complication': comp, 'risks': {}}

                # 根据并发症类型和风险因素计算风险
                if comp == '心血管疾病':
                    row['risks']['高血压'] = 3 if has_hypertension else 0
                    row['risks']['糖尿病'] = 2 if has_diabetes else 0
                    row['risks']['高血脂'] = 3 if has_hyperlipidemia else 0
                    row['risks']['吸烟'] = 2 if has_smoking else 0

                elif comp == '肾脏疾病':
                    row['risks']['高血压'] = 2 if has_hypertension else 0
                    row['risks']['糖尿病'] = 3 if has_diabetes else 0
                    row['risks']['高血脂'] = 1 if has_hyperlipidemia else 0
                    row['risks']['吸烟'] = 1 if has_smoking else 0

                elif comp == '视网膜病变':
                    row['risks']['高血压'] = 2 if has_hypertension else 0
                    row['risks']['糖尿病'] = 3 if has_diabetes else 0
                    row['risks']['高血脂'] = 1 if has_hyperlipidemia else 0
                    row['risks']['吸烟'] = 1 if has_smoking else 0

                elif comp == '糖尿病足':
                    row['risks']['高血压'] = 1 if has_hypertension else 0
                    row['risks']['糖尿病'] = 3 if has_diabetes else 0
                    row['risks']['高血脂'] = 1 if has_hyperlipidemia else 0
                    row['risks']['吸烟'] = 2 if has_smoking else 0

                elif comp == '脑血管疾病':
                    row['risks']['高血压'] = 3 if has_hypertension else 0
                    row['risks']['糖尿病'] = 2 if has_diabetes else 0
                    row['risks']['高血脂'] = 2 if has_hyperlipidemia else 0
                    row['risks']['吸烟'] = 2 if has_smoking else 0

                # 计算该并发症的总风险
                row['total_risk'] = sum(row['risks'].values())
                row['risk_level'] = '高危' if row['total_risk'] >= 6 else ('中危' if row['total_risk'] >= 3 else '低危')

                risk_matrix.append(row)

            # 总结
            summary = {
                'hypertension': has_hypertension,
                'diabetes': has_diabetes,
                'hyperlipidemia': has_hyperlipidemia,
                'smoking': has_smoking,
                'total_risk_factors': sum([has_hypertension, has_diabetes, has_hyperlipidemia, has_smoking])
            }

            data = {
                'patient_id': patient_id,
                'patient_name': latest.get('xingming', ''),
                'risk_matrix': risk_matrix,
                'complications': complications,
                'risk_factors': risk_factors,
                'summary': summary,
                'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取并发症风险矩阵失败: {e}")
            return self._error_response(system_error_code, f"获取并发症风险矩阵失败: {str(e)}")

    def get_treatment_tracking(self, request) -> JsonResponse:
        """
        治疗效果追踪

        对比当前与3个月前的数据:
            - 各项指标变化趋势
            - 目标达成情况
            - 总体评价
        """
        try:
            req_dict = self._parse_request(request)
            patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')
            
            if not patient_id:
                return self._error_response(system_error_code, "缺少患者ID")

            records = self._get_patient_records(patient_id)
            if len(records) < 2:
                # 返回空数据而非错误，避免前端显示错误提示
                data = {
                    'patient_id': patient_id,
                    'patient_name': records[-1].get('xingming', '') if records else '',
                    'indicators_tracking': [],
                    'overall_evaluation': '暂无足够数据进行治疗效果对比',
                    'improved_count': 0,
                    'worsened_count': 0,
                    'achieved_count': 0,
                    'total_indicators': 0,
                    'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                return self._success_response(data)

            # 分组：当前数据和3个月前的数据
            now = datetime.now()
            three_months_ago = now - timedelta(days=90)

            current_records = []
            previous_records = []

            for r in records:
                if not r.get('addtime'):
                    continue
                record_time = datetime.strptime(r['addtime'], '%Y-%m-%d %H:%M:%S')
                if record_time >= three_months_ago:
                    current_records.append(r)
                else:
                    previous_records.append(r)

            # 获取两组的代表值（取平均值）
            def get_avg_value(records_list, field):
                values = [self._safe_float(r.get(field)) for r in records_list if r.get(field)]
                return statistics.mean(values) if values else 0

            # 计算各指标变化
            indicators_tracking = []

            # 血压
            current_sys = get_avg_value(current_records, 'xueyashousuoya')
            previous_sys = get_avg_value(previous_records, 'xueyashousuoya')
            if current_sys and previous_sys:
                change = current_sys - previous_sys
                indicators_tracking.append({
                    'name': '收缩压',
                    'current': round(current_sys, 1),
                    'previous': round(previous_sys, 1),
                    'change': round(change, 1),
                    'change_percent': round(change / previous_sys * 100, 1) if previous_sys else 0,
                    'target': 140,
                    'achieved': current_sys < 140,
                    'trend': '下降' if change < -5 else ('上升' if change > 5 else '稳定'),
                    'evaluation': '改善' if change < -5 else ('恶化' if change > 5 else '稳定')
                })

            current_dia = get_avg_value(current_records, 'xueyashuzhangya')
            previous_dia = get_avg_value(previous_records, 'xueyashuzhangya')
            if current_dia and previous_dia:
                change = current_dia - previous_dia
                indicators_tracking.append({
                    'name': '舒张压',
                    'current': round(current_dia, 1),
                    'previous': round(previous_dia, 1),
                    'change': round(change, 1),
                    'change_percent': round(change / previous_dia * 100, 1) if previous_dia else 0,
                    'target': 90,
                    'achieved': current_dia < 90,
                    'trend': '下降' if change < -3 else ('上升' if change > 3 else '稳定'),
                    'evaluation': '改善' if change < -3 else ('恶化' if change > 3 else '稳定')
                })

            # 血糖
            current_bs = get_avg_value(current_records, 'xuetangzhi')
            previous_bs = get_avg_value(previous_records, 'xuetangzhi')
            if current_bs and previous_bs:
                change = current_bs - previous_bs
                indicators_tracking.append({
                    'name': '血糖',
                    'current': round(current_bs, 2),
                    'previous': round(previous_bs, 2),
                    'change': round(change, 2),
                    'change_percent': round(change / previous_bs * 100, 1) if previous_bs else 0,
                    'target': 6.1,
                    'achieved': current_bs < 6.1,
                    'trend': '下降' if change < -0.5 else ('上升' if change > 0.5 else '稳定'),
                    'evaluation': '改善' if change < -0.5 else ('恶化' if change > 0.5 else '稳定')
                })

            # 心率
            current_hr = get_avg_value(current_records, 'xinlv')
            previous_hr = get_avg_value(previous_records, 'xinlv')
            if current_hr and previous_hr:
                change = current_hr - previous_hr
                indicators_tracking.append({
                    'name': '心率',
                    'current': round(current_hr, 0),
                    'previous': round(previous_hr, 0),
                    'change': round(change, 0),
                    'change_percent': round(change / previous_hr * 100, 1) if previous_hr else 0,
                    'target': 80,
                    'achieved': 60 <= current_hr <= 100,
                    'trend': '下降' if change < -5 else ('上升' if change > 5 else '稳定'),
                    'evaluation': '稳定'
                })

            # 体重
            current_weight = get_avg_value(current_records, 'tizhong')
            previous_weight = get_avg_value(previous_records, 'tizhong')
            if current_weight and previous_weight:
                change = current_weight - previous_weight
                indicators_tracking.append({
                    'name': '体重',
                    'current': round(current_weight, 1),
                    'previous': round(previous_weight, 1),
                    'change': round(change, 1),
                    'change_percent': round(change / previous_weight * 100, 1) if previous_weight else 0,
                    'target': None,
                    'achieved': abs(change) < 5,  # 体重变化不超过5kg视为稳定
                    'trend': '下降' if change < -1 else ('上升' if change > 1 else '稳定'),
                    'evaluation': '改善' if change < -1 else ('需关注' if change > 1 else '稳定')
                })

            # 总体评价
            improved_count = sum(1 for i in indicators_tracking if i['evaluation'] == '改善')
            worsened_count = sum(1 for i in indicators_tracking if i['evaluation'] == '恶化')
            achieved_count = sum(1 for i in indicators_tracking if i['achieved'])

            if improved_count > worsened_count:
                overall_evaluation = '治疗有效，指标整体改善'
            elif worsened_count > improved_count:
                overall_evaluation = '需调整治疗方案，部分指标恶化'
            else:
                overall_evaluation = '指标基本稳定，继续观察'

            data = {
                'patient_id': patient_id,
                'patient_name': records[-1].get('xingming', ''),
                'indicators_tracking': indicators_tracking,
                'overall_evaluation': overall_evaluation,
                'improved_count': improved_count,
                'worsened_count': worsened_count,
                'achieved_count': achieved_count,
                'total_indicators': len(indicators_tracking),
                'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }

            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取治疗效果追踪失败: {e}")
            return self._error_response(system_error_code, f"获取治疗效果追踪失败: {str(e)}")

    def get_correlation_analysis(self, request) -> JsonResponse:
        """指标相关性热力图数据"""
        try:
            req_dict = self._parse_request(request)
            patient_id = req_dict.get('patient_id') or req_dict.get('huanzhe')

            if not patient_id:
                return self._error_response(system_error_code, "缺少患者ID")

            current_doctor = request.session.get('params', {}).get('zhanghao')
            records = self._get_patient_records(patient_id, current_doctor)
            if not records or len(records) < 3:
                data = {
                    'patient_id': patient_id,
                    'patient_name': '',
                    'indicators': [],
                    'correlation_matrix': [],
                    'correlation_pairs': [],
                    'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                return self._success_response(data)

            # 指标字段映射
            metric_fields = {
                '收缩压': 'xueyashousuoya',
                '舒张压': 'xueyashuzhangya',
                '血糖': 'xuetangzhi',
                '心率': 'xinlv',
                '体重': 'tizhong',
                '总胆固醇': 'danguchun',
            }
            metric_names = list(metric_fields.keys())

            # 从记录中提取有效数值
            from statistics import mean
            metric_values = {}
            for name, field in metric_fields.items():
                vals = []
                for r in records:
                    v = self._safe_float(r.get(field))
                    if v is not None and v > 0:
                        vals.append(v)
                if len(vals) >= 3:
                    metric_values[name] = vals

            if len(metric_values) < 2:
                data = {
                    'patient_id': patient_id,
                    'patient_name': records[-1].get('xingming', ''),
                    'indicators': list(metric_values.keys()),
                    'correlation_matrix': [],
                    'correlation_pairs': [],
                    'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                return self._success_response(data)

            # 计算Pearson相关系数矩阵
            indicators = list(metric_values.keys())
            n = len(indicators)
            matrix = []
            for i in range(n):
                row = []
                for j in range(n):
                    if i == j:
                        row.append(1.0)
                    elif j < i:
                        v = matrix[j][i] if j < len(matrix) and i < len(matrix[j]) else 0
                        row.append(v)
                    else:
                        vals1 = metric_values[indicators[i]]
                        vals2 = metric_values[indicators[j]]
                        min_len = min(len(vals1), len(vals2))
                        r = self._pearson(vals1[:min_len], vals2[:min_len])
                        row.append(round(r, 3))
                matrix.append(row)

            # 相关性配对列表
            pairs = []
            for i in range(n):
                for j in range(i + 1, n):
                    r = matrix[i][j]
                    abs_r = abs(r)
                    pairs.append({
                        'metric1': indicators[i],
                        'metric2': indicators[j],
                        'correlation': r,
                        'strength': '强' if abs_r >= 0.7 else ('中' if abs_r >= 0.4 else ('弱' if abs_r >= 0.2 else '无')),
                        'direction': '正相关' if r > 0 else ('负相关' if r < 0 else '无')
                    })

            data = {
                'patient_id': patient_id,
                'patient_name': records[-1].get('xingming', ''),
                'indicators': indicators,
                'correlation_matrix': matrix,
                'correlation_pairs': sorted(pairs, key=lambda x: abs(x['correlation']), reverse=True),
                'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            return self._success_response(data)

        except Exception as e:
            logger.error(f"获取相关性分析失败: {e}")
            return self._error_response(system_error_code, f"获取相关性分析失败: {str(e)}")

    @staticmethod
    def _pearson(x: list, y: list) -> float:
        n = len(x)
        if n < 2:
            return 0.0
        mean_x = sum(x) / n
        mean_y = sum(y) / n
        cov = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
        var_x = sum((v - mean_x) ** 2 for v in x)
        var_y = sum((v - mean_y) ** 2 for v in y)
        if var_x == 0 or var_y == 0:
            return 0.0
        return cov / (var_x ** 0.5 * var_y ** 0.5)


# 创建深度分析API实例
deep_analysis_api = DeepAnalysisAPI()


# 导出的视图函数
def patient_analysis_bp_variability(request):
    """血压变异性分析"""
    return deep_analysis_api.get_bp_variability(request)


def patient_analysis_cv_radar(request):
    """心血管风险评估"""
    return deep_analysis_api.get_cardiovascular_radar(request)


def patient_analysis_complication_matrix(request):
    """并发症风险矩阵"""
    return deep_analysis_api.get_complication_matrix(request)


def patient_analysis_treatment_tracking(request):
    """治疗效果追踪"""
    return deep_analysis_api.get_treatment_tracking(request)


def patient_analysis_correlation(request):
    """指标相关性热力图"""
    return deep_analysis_api.get_correlation_analysis(request)
