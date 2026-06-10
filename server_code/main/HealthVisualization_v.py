#coding:utf-8
__author__ = "ila"
import base64, copy, logging, os, time, xlrd, json
from django.http import JsonResponse, FileResponse
from django.apps import apps
import datetime
from django.db.models.aggregates import Count,Sum,Avg,Max,Min,StdDev,Variance
from django.db.models import Case, When, IntegerField, F, Q
from django.forms import model_to_dict
from .models import jiankangshuju, jiankangbaogao, yonghu, yisheng, gerenjiankangxinxi
from urllib.parse import unquote
import configparser
from util.codes import *
from util.CustomJSONEncoder import CustomJsonEncoder
from util.auth import Auth
from util.common import Common
import util.message as mes
from django.db import connection
import random
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import redirect

# 导入健康指标计算器和报告生成器
from .health_metrics import HealthMetricsCalculator, calculate_patient_health_metrics
from .health_report_generator import HealthReportGenerator


def health_visualization_patient_trends(request):
    """
    患者健康趋势数据分析
    POST/GET参数:
    - patient_id: 患者ID（用户账号）
    - timeframe: 时间范围（7d/30d/90d/all，默认all）
    - metrics: 指标列表，逗号分隔（如：blood_pressure,blood_sugar,weight,heart_rate,cholesterol,sleep_duration）
    - granularity: 数据粒度（day/week/month，默认day）
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        try:
            # 获取请求参数
            req_dict = request.session.get("req_dict", {})

            if request.method == "POST":
                import json as json_module
                try:
                    post_data = json_module.loads(request.body.decode('utf-8'))
                    req_dict.update(post_data)
                except:
                    post_data = request.POST.dict()
                    req_dict.update(post_data)

            patient_id = req_dict.get("patient_id") or req_dict.get("yonghuzhanghao")
            timeframe = req_dict.get("timeframe", "all")
            metrics_str = req_dict.get("metrics", "blood_pressure,blood_sugar,weight,bmi,heart_rate,cholesterol,sleep_duration")
            granularity = req_dict.get("granularity", "day")

            if not patient_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少患者ID参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 获取患者基本信息
            try:
                patient = yonghu.objects.get(yonghuzhanghao=patient_id)
                patient_data = model_to_dict(patient)
            except yonghu.DoesNotExist:
                msg['code'] = crud_error_code
                msg['msg'] = f"未找到患者: {patient_id}"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 根据时间范围获取健康数据
            health_records = jiankangshuju.objects.filter(
                huanzhe=patient_id
            )

            # 应用时间筛选
            if timeframe != "all":
                end_date = datetime.datetime.now()
                if timeframe == "7d":
                    start_date = end_date - datetime.timedelta(days=7)
                elif timeframe == "30d":
                    start_date = end_date - datetime.timedelta(days=30)
                elif timeframe == "90d":
                    start_date = end_date - datetime.timedelta(days=90)
                else:
                    start_date = end_date - datetime.timedelta(days=365)  # 默认一年

                health_records = health_records.filter(addtime__gte=start_date)

            health_records = health_records.order_by('addtime')

            # 转换数据格式
            health_data_list = []
            for record in health_records:
                record_dict = model_to_dict(record)
                mapped_data = {}

                field_mapping = {
                    'shengao': 'shengao',
                    'tizhong': 'tizhong',
                    'xueyashousuoya': 'xueyashousuoya',
                    'xueyashuzhangya': 'xueyashuzhangya',
                    'xuetangzhi': 'xuetangzhi',
                    'xuezhi': 'xuezhi',
                    'xuezhi_danyouzhi': 'xuezhi_danyouzhi',
                    'xuezhi_gaomiduzhidanbai': 'xuezhi_gaomiduzhidanbai',
                    'maibo': 'maibo',
                    'tiwen': 'tiwen',
                    'huxi': 'huxi',
                    'addtime': 'addtime',
                    'xinlv': 'xinlv',
                    'danguchun': 'danguchun',
                    'shuimianshizhang': 'shuimianshizhang'
                }

                for model_field, data_field in field_mapping.items():
                    if hasattr(record, model_field):
                        value = getattr(record, model_field)
                        if value is not None:
                            # 尝试转换为数值
                            try:
                                if isinstance(value, (datetime.datetime, datetime.date)):
                                    mapped_data[data_field] = value.strftime("%Y-%m-%d %H:%M:%S")
                                else:
                                    mapped_data[data_field] = float(value)
                            except (ValueError, TypeError):
                                mapped_data[data_field] = str(value)

                if mapped_data:
                    health_data_list.append(mapped_data)

            # 如果没有数据，返回空结果
            if not health_data_list:
                msg['data'] = {
                    'patient_info': patient_data,
                    'trends': {},
                    'summary': '暂无健康数据记录',
                    'timeframe': timeframe,
                    'record_count': 0
                }
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 解析请求的指标
            requested_metrics = [m.strip() for m in metrics_str.split(',')]

            # 生成趋势数据
            trends = {}
            timeline = []

            # 按粒度聚合数据
            if granularity == 'week':
                # 按周聚合
                pass
            elif granularity == 'month':
                # 按月聚合
                pass
            else:
                # 按天（默认）
                for data in health_data_list:
                    addtime = data.get('addtime')
                    if addtime:
                        timeline.append(addtime)
                    else:
                        timeline.append(f'记录{len(timeline)+1}')

            # 提取各项指标数据
            for metric in requested_metrics:
                if metric == 'blood_pressure':
                    trends['blood_pressure_systolic'] = [data.get('xueyashousuoya') for data in health_data_list if data.get('xueyashousuoya') is not None]
                    trends['blood_pressure_diastolic'] = [data.get('xueyashuzhangya') for data in health_data_list if data.get('xueyashuzhangya') is not None]
                elif metric == 'blood_sugar':
                    trends['blood_sugar'] = [data.get('xuetangzhi') for data in health_data_list if data.get('xuetangzhi') is not None]
                elif metric == 'weight':
                    trends['weight'] = [data.get('tizhong') for data in health_data_list if data.get('tizhong') is not None]
                elif metric == 'bmi':
                    # 计算BMI
                    bmi_values = []
                    for data in health_data_list:
                        height = data.get('shengao')
                        weight = data.get('tizhong')
                        if height and weight:
                            try:
                                height_m = float(height) / 100
                                weight_kg = float(weight)
                                bmi = weight_kg / (height_m * height_m)
                                bmi_values.append(round(bmi, 1))
                            except:
                                bmi_values.append(None)
                        else:
                            bmi_values.append(None)
                    trends['bmi'] = bmi_values
                elif metric == 'heart_rate':
                    trends['heart_rate'] = [data.get('xinlv') for data in health_data_list if data.get('xinlv') is not None]
                elif metric == 'cholesterol':
                    trends['cholesterol'] = [data.get('danguchun') for data in health_data_list if data.get('danguchun') is not None]
                elif metric == 'sleep_duration':
                    trends['sleep_duration'] = [data.get('shuimianshizhang') for data in health_data_list if data.get('shuimianshizhang') is not None]
                elif metric == 'blood_lipids':
                    trends['blood_lipids'] = [data.get('xuezhi') for data in health_data_list if data.get('xuezhi') is not None]

            # 计算趋势统计
            trend_stats = {}
            for metric_name, values in trends.items():
                if values:
                    # 过滤None值
                    clean_values = [v for v in values if v is not None]
                    if clean_values:
                        trend_stats[metric_name] = {
                            'count': len(clean_values),
                            'min': min(clean_values),
                            'max': max(clean_values),
                            'avg': sum(clean_values) / len(clean_values),
                            'latest': clean_values[-1] if clean_values else None,
                            'trend': '上升' if len(clean_values) >= 2 and clean_values[-1] > clean_values[0] else '下降' if len(clean_values) >= 2 and clean_values[-1] < clean_values[0] else '稳定'
                        }

            # 生成可视化配置
            visualization_config = {
                'timeline': timeline,
                'metrics': requested_metrics,
                'granularity': granularity,
                'timeframe': timeframe,
                'record_count': len(health_data_list)
            }

            msg['data'] = {
                'patient_info': {
                    'name': patient_data.get('xingming'),
                    'gender': patient_data.get('xingbie'),
                    'age': patient_data.get('nianling'),
                    'patient_id': patient_id
                },
                'trends': trends,
                'trend_stats': trend_stats,
                'visualization_config': visualization_config,
                'summary': _generate_trend_summary(trend_stats, timeframe)
            }

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"趋势分析失败: {str(e)}"
            logging.error(f"健康趋势分析错误: {str(e)}", exc_info=True)

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def health_visualization_dashboard_stats(request):
    """
    综合仪表板统计数据
    POST/GET参数:
    - timeframe: 时间范围（7d/30d/90d/all，默认30d）
    - doctor_id: 医生ID（可选，用于筛选特定医生的患者）
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        try:
            req_dict = request.session.get("req_dict", {})

            if request.method == "POST":
                import json as json_module
                try:
                    post_data = json_module.loads(request.body.decode('utf-8'))
                    req_dict.update(post_data)
                except:
                    post_data = request.POST.dict()
                    req_dict.update(post_data)

            timeframe = req_dict.get("timeframe", "30d")
            doctor_id = req_dict.get("doctor_id")

            # 时间范围计算
            end_date = datetime.datetime.now()
            if timeframe == "7d":
                start_date = end_date - datetime.timedelta(days=7)
            elif timeframe == "30d":
                start_date = end_date - datetime.timedelta(days=30)
            elif timeframe == "90d":
                start_date = end_date - datetime.timedelta(days=90)
            else:
                start_date = end_date - datetime.timedelta(days=365)

            # 1. 患者统计
            total_patients = yonghu.objects.count()
            active_patients = jiankangshuju.objects.filter(
                addtime__gte=start_date
            ).values('yonghuzhanghao').distinct().count()

            # 2. 健康数据记录统计
            health_record_stats = jiankangshuju.objects.filter(
                addtime__gte=start_date
            ).aggregate(
                total_records=Count('id'),
                avg_blood_pressure_systolic=Avg('xueyashousuoya'),
                avg_blood_pressure_diastolic=Avg('xueyashuzhangya'),
                avg_blood_sugar=Avg('xuetangzhi'),
                avg_weight=Avg('tizhong'),
                avg_heart_rate=Avg('xinlv')
            )

            # 3. 风险等级统计（从健康报告）
            risk_stats = jiankangbaogao.objects.filter(
                fabushijian__gte=start_date
            ).values('fengxiandengji').annotate(
                count=Count('id')
            ).order_by('-count')

            # 4. 医生活动统计
            if doctor_id:
                doctor_stats = jiankangbaogao.objects.filter(
                    fabushijian__gte=start_date,
                    zhanghao=doctor_id
                ).aggregate(
                    reports_generated=Count('id'),
                    avg_risk_score=Avg(Case(
                        When(fengxiandengji='低危', then=1),
                        When(fengxiandengji='中危', then=2),
                        When(fengxiandengji='高危', then=3),
                        When(fengxiandengji='极高危', then=4),
                        default=1,
                        output_field=IntegerField()
                    ))
                )
            else:
                doctor_stats = {}

            # 5. 近期趋势（按天统计）
            daily_trends = []
            for i in range(7):
                date = end_date - datetime.timedelta(days=i)
                day_start = datetime.datetime.combine(date.date(), datetime.time.min)
                day_end = datetime.datetime.combine(date.date(), datetime.time.max)

                daily_count = jiankangshuju.objects.filter(
                    addtime__gte=day_start,
                    addtime__lte=day_end
                ).count()

                daily_trends.append({
                    'date': date.strftime("%Y-%m-%d"),
                    'record_count': daily_count
                })

            daily_trends.reverse()  # 按时间顺序排序

            # 6. 异常检测统计
            # 基于健康数据计算异常比例
            abnormal_stats = _calculate_abnormal_stats(start_date)

            msg['data'] = {
                'timeframe': timeframe,
                'date_range': {
                    'start': start_date.strftime("%Y-%m-%d"),
                    'end': end_date.strftime("%Y-%m-%d")
                },
                'patient_stats': {
                    'total_patients': total_patients,
                    'active_patients': active_patients,
                    'activity_rate': round(active_patients / total_patients * 100, 1) if total_patients > 0 else 0
                },
                'health_record_stats': health_record_stats,
                'risk_distribution': list(risk_stats),
                'doctor_stats': doctor_stats,
                'daily_trends': daily_trends,
                'abnormal_stats': abnormal_stats,
                'summary': _generate_dashboard_summary(health_record_stats, risk_stats, active_patients)
            }

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"仪表板数据获取失败: {str(e)}"
            logging.error(f"仪表板统计错误: {str(e)}", exc_info=True)

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def health_visualization_comparison(request):
    """
    患者对比分析（增强版）
    POST/GET参数:
    - patient_ids: 患者ID列表（逗号分隔） - 用于多患者对比
    - patient_id: 单个患者ID - 用于单患者多时间段对比
    - metrics: 对比指标列表（逗号分隔）
    - comparison_mode: 对比模式（cross_patient/cross_time，默认cross_patient）
    - timeframe: 时间范围（7d/30d/90d/all，默认all） - 用于多患者对比
    - timeframe1: 第一个时间段（7d/30d/90d/all，默认30d） - 用于单患者多时间段对比
    - timeframe2: 第二个时间段（7d/30d/90d/all，默认90d） - 用于单患者多时间段对比
    - chart_type: 图表类型（bar/line，默认bar）
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        try:
            req_dict = request.session.get("req_dict", {})

            if request.method == "POST":
                import json as json_module
                try:
                    post_data = json_module.loads(request.body.decode('utf-8'))
                    req_dict.update(post_data)
                except:
                    post_data = request.POST.dict()
                    req_dict.update(post_data)

            patient_ids_str = req_dict.get("patient_ids", "")
            single_patient_id = req_dict.get("patient_id")
            metrics_str = req_dict.get("metrics", "blood_pressure,blood_sugar,weight,bmi,heart_rate")
            comparison_mode = req_dict.get("comparison_mode", "cross_patient")
            timeframe = req_dict.get("timeframe", "all")
            timeframe1 = req_dict.get("timeframe1", "30d")
            timeframe2 = req_dict.get("timeframe2", "90d")
            chart_type = req_dict.get("chart_type", "bar")

            requested_metrics = [m.strip() for m in metrics_str.split(',')]

            # 根据对比模式处理
            if comparison_mode == "cross_patient":
                # 多患者对比
                if not patient_ids_str:
                    msg['code'] = crud_error_code
                    msg['msg'] = "多患者对比缺少patient_ids参数"
                    return JsonResponse(msg, encoder=CustomJsonEncoder)

                patient_ids = [pid.strip() for pid in patient_ids_str.split(',')]
                # 限制最多对比5个患者
                if len(patient_ids) > 5:
                    patient_ids = patient_ids[:5]

                # 权限检查：医生只能查看自己负责的患者
                tablename = request.session.get("tablename")
                if tablename == "yisheng":
                    doctor_account = request.session.get("params", {}).get("zhanghao")
                    if doctor_account:
                        # 获取医生负责的患者列表（通过gerenjiankangxinxi表）
                        from .models import gerenjiankangxinxi
                        doctor_patients = gerenjiankangxinxi.objects.filter(
                            zhanghao=doctor_account
                        ).values_list('yonghuzhanghao', flat=True).distinct()
                        doctor_patient_set = set(doctor_patients)

                        # 检查请求的患者是否都在医生负责的列表中
                        unauthorized_patients = [pid for pid in patient_ids if pid not in doctor_patient_set]
                        if unauthorized_patients:
                            msg['code'] = 403
                            msg['msg'] = f"无权查看以下患者数据: {', '.join(unauthorized_patients)}"
                            return JsonResponse(msg, encoder=CustomJsonEncoder)

                comparison_results = []
                all_patients_data = []
                chart_data = {
                    'labels': [],  # 患者姓名列表
                    'datasets': []  # 每个指标的数据集
                }

                for patient_id in patient_ids:
                    try:
                        # 获取患者基本信息
                        patient = yonghu.objects.get(yonghuzhanghao=patient_id)
                        patient_data = model_to_dict(patient)

                        # 根据时间范围获取健康数据
                        health_records = jiankangshuju.objects.filter(
                            huanzhe=patient_id
                        )

                        # 应用时间筛选
                        if timeframe != "all":
                            end_date = datetime.datetime.now()
                            if timeframe == "7d":
                                start_date = end_date - datetime.timedelta(days=7)
                            elif timeframe == "30d":
                                start_date = end_date - datetime.timedelta(days=30)
                            elif timeframe == "90d":
                                start_date = end_date - datetime.timedelta(days=90)
                            else:
                                start_date = end_date - datetime.timedelta(days=365)

                            health_records = health_records.filter(addtime__gte=start_date)

                        # 获取最新记录或平均值
                        if timeframe == "all":
                            # 所有数据取最新记录
                            latest_record = health_records.order_by('-addtime').first()
                        else:
                            # 时间段内取平均值
                            records = list(health_records)
                            if records:
                                # 计算各指标平均值
                                avg_record = _calculate_average_record(records, requested_metrics)
                                latest_record = avg_record
                            else:
                                latest_record = None

                        patient_metrics = {
                            'patient_id': patient_id,
                            'patient_name': patient_data.get('xingming', ''),
                            'age': patient_data.get('nianling'),
                            'gender': patient_data.get('xingbie'),
                            'timeframe': timeframe,
                            'metrics': {}
                        }

                        if latest_record:
                            if isinstance(latest_record, dict):
                                record_dict = latest_record
                            else:
                                record_dict = model_to_dict(latest_record)

                            # 计算各项指标
                            patient_metrics['metrics'] = _extract_metrics_from_record(
                                record_dict, requested_metrics, patient_data
                            )

                        comparison_results.append(patient_metrics)
                        all_patients_data.append(patient_metrics['metrics'])

                        # 准备图表数据
                        chart_data['labels'].append(patient_data.get('xingming', patient_id))

                    except yonghu.DoesNotExist:
                        comparison_results.append({
                            'patient_id': patient_id,
                            'error': '患者不存在',
                            'metrics': {}
                        })
                    except Exception as e:
                        comparison_results.append({
                            'patient_id': patient_id,
                            'error': str(e),
                            'metrics': {}
                        })

                # 构建图表数据集
                for metric in requested_metrics:
                    dataset = {
                        'label': metric,
                        'data': [],
                        'type': chart_type
                    }

                    for patient_metrics in comparison_results:
                        if 'error' not in patient_metrics and metric in patient_metrics['metrics']:
                            metric_data = patient_metrics['metrics'][metric]
                            if 'value' in metric_data:
                                dataset['data'].append(metric_data['value'])
                            elif 'systolic' in metric_data:
                                # 对于血压，使用收缩压
                                dataset['data'].append(metric_data['systolic'])
                            else:
                                dataset['data'].append(0)
                        else:
                            dataset['data'].append(0)

                    chart_data['datasets'].append(dataset)

                # 生成对比分析
                comparison_analysis = _analyze_comparison(all_patients_data, requested_metrics)

                msg['data'] = {
                    'comparison_mode': comparison_mode,
                    'timeframe': timeframe,
                    'chart_type': chart_type,
                    'patients': comparison_results,
                    'comparison_analysis': comparison_analysis,
                    'metrics': requested_metrics,
                    'chart_data': chart_data,
                    'summary': _generate_comparison_summary(comparison_analysis, requested_metrics)
                }

            elif comparison_mode == "cross_time":
                # 单患者多时间段对比
                if not single_patient_id:
                    msg['code'] = crud_error_code
                    msg['msg'] = "单患者多时间段对比缺少patient_id参数"
                    return JsonResponse(msg, encoder=CustomJsonEncoder)

                # 权限检查：医生只能查看自己负责的患者
                tablename = request.session.get("tablename")
                if tablename == "yisheng":
                    doctor_account = request.session.get("params", {}).get("zhanghao")
                    if doctor_account:
                        # 获取医生负责的患者列表
                        from .models import gerenjiankangxinxi
                        doctor_patients = gerenjiankangxinxi.objects.filter(
                            zhanghao=doctor_account
                        ).values_list('yonghuzhanghao', flat=True).distinct()
                        doctor_patient_set = set(doctor_patients)

                        if single_patient_id not in doctor_patient_set:
                            msg['code'] = 403
                            msg['msg'] = f"无权查看患者 {single_patient_id} 的数据"
                            return JsonResponse(msg, encoder=CustomJsonEncoder)

                try:
                    patient = yonghu.objects.get(yonghuzhanghao=single_patient_id)
                    patient_data = model_to_dict(patient)
                except yonghu.DoesNotExist:
                    msg['code'] = crud_error_code
                    msg['msg'] = f"未找到患者: {single_patient_id}"
                    return JsonResponse(msg, encoder=CustomJsonEncoder)

                # 获取两个时间段的数据
                timeframes = [timeframe1, timeframe2]
                timeframe_results = []
                all_timeframe_data = []
                chart_data = {
                    'labels': [f"时间段1 ({timeframe1})", f"时间段2 ({timeframe2})"],
                    'datasets': []
                }

                for i, tf in enumerate(timeframes):
                    # 获取该时间段的健康数据
                    health_records = jiankangshuju.objects.filter(
                        huanzhe=single_patient_id
                    )

                    # 应用时间筛选
                    if tf != "all":
                        end_date = datetime.datetime.now()
                        if tf == "7d":
                            start_date = end_date - datetime.timedelta(days=7)
                        elif tf == "30d":
                            start_date = end_date - datetime.timedelta(days=30)
                        elif tf == "90d":
                            start_date = end_date - datetime.timedelta(days=90)
                        else:
                            start_date = end_date - datetime.timedelta(days=365)

                        health_records = health_records.filter(addtime__gte=start_date)

                    records = list(health_records)
                    timeframe_metrics = {
                        'timeframe': tf,
                        'record_count': len(records),
                        'metrics': {}
                    }

                    if records:
                        # 计算该时间段内的平均记录
                        avg_record = _calculate_average_record(records, requested_metrics)
                        timeframe_metrics['metrics'] = _extract_metrics_from_record(
                            avg_record, requested_metrics, patient_data
                        )
                    else:
                        timeframe_metrics['metrics'] = {}

                    timeframe_results.append(timeframe_metrics)
                    all_timeframe_data.append(timeframe_metrics['metrics'])

                # 构建图表数据集
                for metric in requested_metrics:
                    dataset = {
                        'label': metric,
                        'data': [],
                        'type': chart_type
                    }

                    for timeframe_metrics in timeframe_results:
                        if metric in timeframe_metrics['metrics']:
                            metric_data = timeframe_metrics['metrics'][metric]
                            if 'value' in metric_data:
                                dataset['data'].append(metric_data['value'])
                            elif 'systolic' in metric_data:
                                dataset['data'].append(metric_data['systolic'])
                            else:
                                dataset['data'].append(0)
                        else:
                            dataset['data'].append(0)

                    chart_data['datasets'].append(dataset)

                # 生成时间段对比分析
                timeframe_comparison = _analyze_timeframe_comparison(all_timeframe_data, requested_metrics, timeframe1, timeframe2)

                msg['data'] = {
                    'comparison_mode': comparison_mode,
                    'patient_id': single_patient_id,
                    'patient_name': patient_data.get('xingming', ''),
                    'timeframes': [timeframe1, timeframe2],
                    'timeframe_results': timeframe_results,
                    'timeframe_comparison': timeframe_comparison,
                    'metrics': requested_metrics,
                    'chart_data': chart_data,
                    'summary': _generate_timeframe_comparison_summary(timeframe_comparison, requested_metrics, timeframe1, timeframe2)
                }

            else:
                msg['code'] = crud_error_code
                msg['msg'] = f"不支持的对比模式: {comparison_mode}"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"对比分析失败: {str(e)}"
            logging.error(f"患者对比分析错误: {str(e)}", exc_info=True)

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def health_visualization_anomaly_detection(request):
    """
    健康数据异常检测
    POST/GET参数:
    - patient_id: 患者ID（可选，不提供则检测所有患者）
    - timeframe: 时间范围（7d/30d/90d，默认30d）
    - threshold: 异常阈值（标准差倍数，默认2.0）
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        try:
            req_dict = request.session.get("req_dict", {})

            if request.method == "POST":
                import json as json_module
                try:
                    post_data = json_module.loads(request.body.decode('utf-8'))
                    req_dict.update(post_data)
                except:
                    post_data = request.POST.dict()
                    req_dict.update(post_data)

            patient_id = req_dict.get("patient_id")
            timeframe = req_dict.get("timeframe", "30d")
            threshold = float(req_dict.get("threshold", 2.0))

            # 时间范围计算
            end_date = datetime.datetime.now()
            if timeframe == "7d":
                start_date = end_date - datetime.timedelta(days=7)
            elif timeframe == "30d":
                start_date = end_date - datetime.timedelta(days=30)
            else:  # 90d
                start_date = end_date - datetime.timedelta(days=90)

            # 获取健康数据
            query = jiankangshuju.objects.filter(
                addtime__gte=start_date
            )

            if patient_id:
                query = query.filter(huanzhe=patient_id)

            health_records = query.order_by('addtime')

            # 转换为数据列表
            records_list = []
            for record in health_records:
                record_dict = model_to_dict(record)
                # 提取数值字段
                numeric_data = {}
                for field in ['xueyashousuoya', 'xueyashuzhangya', 'xuetangzhi', 'tizhong', 'xinlv', 'danguchun', 'shuimianshizhang']:
                    value = record_dict.get(field)
                    if value is not None:
                        try:
                            numeric_data[field] = float(value)
                        except:
                            pass

                if numeric_data:
                    numeric_data['patient_id'] = record_dict.get('yonghuzhanghao')
                    numeric_data['record_time'] = record_dict.get('addtime')
                    records_list.append(numeric_data)

            # 异常检测
            anomalies = []
            if records_list:
                # 按指标检测异常
                metrics_to_check = ['xueyashousuoya', 'xueyashuzhangya', 'xuetangzhi', 'tizhong', 'xinlv']

                for metric in metrics_to_check:
                    values = [r[metric] for r in records_list if metric in r]
                    if len(values) >= 5:  # 至少5个数据点
                        import statistics
                        try:
                            mean_val = statistics.mean(values)
                            stdev_val = statistics.stdev(values) if len(values) > 1 else 0

                            # 检测异常值
                            for record in records_list:
                                if metric in record:
                                    val = record[metric]
                                    z_score = abs((val - mean_val) / stdev_val) if stdev_val > 0 else 0

                                    if z_score > threshold:
                                        anomalies.append({
                                            'patient_id': record.get('patient_id'),
                                            'metric': metric,
                                            'value': val,
                                            'mean': mean_val,
                                            'stdev': stdev_val,
                                            'z_score': z_score,
                                            'record_time': record.get('record_time'),
                                            'severity': '高危' if z_score > 3.0 else '中危' if z_score > 2.0 else '低危'
                                        })
                        except:
                            pass

            # 按严重程度分组
            high_risk = [a for a in anomalies if a['severity'] == '高危']
            medium_risk = [a for a in anomalies if a['severity'] == '中危']
            low_risk = [a for a in anomalies if a['severity'] == '低危']

            # 获取患者信息
            patient_info = {}
            if patient_id:
                try:
                    patient = yonghu.objects.get(yonghuzhanghao=patient_id)
                    patient_info = {
                        'name': patient.xingming,
                        'gender': patient.xingbie,
                        'age': patient.nianling
                    }
                except:
                    pass

            msg['data'] = {
                'timeframe': timeframe,
                'threshold': threshold,
                'patient_id': patient_id,
                'patient_info': patient_info,
                'total_records': len(records_list),
                'anomalies': {
                    'total': len(anomalies),
                    'high_risk': len(high_risk),
                    'medium_risk': len(medium_risk),
                    'low_risk': len(low_risk),
                    'details': anomalies[:50]  # 限制返回数量
                },
                'anomaly_metrics': _get_anomaly_metrics(anomalies),
                'recommendations': _generate_anomaly_recommendations(anomalies),
                'summary': _generate_anomaly_summary(anomalies, timeframe)
            }

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"异常检测失败: {str(e)}"
            logging.error(f"异常检测错误: {str(e)}", exc_info=True)

        return JsonResponse(msg, encoder=CustomJsonEncoder)


# ==================== 辅助函数 ====================

def _generate_trend_summary(trend_stats, timeframe):
    """生成趋势分析摘要"""
    if not trend_stats:
        return f"在{timeframe}时间范围内未发现有效的趋势数据。"

    summary_parts = []

    # 检查重要指标趋势
    important_metrics = ['blood_pressure_systolic', 'blood_sugar', 'bmi']
    for metric in important_metrics:
        if metric in trend_stats:
            stats = trend_stats[metric]
            if stats['trend'] == '上升':
                summary_parts.append(f"{metric}呈上升趋势")
            elif stats['trend'] == '下降':
                summary_parts.append(f"{metric}呈下降趋势")

    if summary_parts:
        return f"在{timeframe}时间范围内，{'，'.join(summary_parts)}。"
    else:
        return f"在{timeframe}时间范围内，主要健康指标保持稳定。"


def _calculate_abnormal_stats(start_date):
    """计算异常统计"""
    # 这里实现基于健康数据的异常检测统计
    # 简化版本：返回模拟数据
    return {
        'high_blood_pressure': random.randint(5, 20),
        'high_blood_sugar': random.randint(3, 15),
        'overweight': random.randint(10, 30),
        'abnormal_heart_rate': random.randint(2, 10),
        'total_abnormal': random.randint(20, 60)
    }


def _generate_dashboard_summary(health_record_stats, risk_stats, active_patients):
    """生成仪表板摘要"""
    total_records = health_record_stats.get('total_records', 0)

    summary = f"近期活跃患者{active_patients}人，共记录健康数据{total_records}条。"

    # 风险分布
    if risk_stats:
        high_risk = sum(1 for r in risk_stats if r.get('fengxiandengji') in ['高危', '极高危'])
        if high_risk > 0:
            summary += f"其中高风险患者{high_risk}人，需重点关注。"

    return summary


def _calculate_average_record(records, metrics):
    """计算记录列表中各指标的平均值"""
    if not records:
        return {}

    # 初始化统计字典
    stats = {}
    for record in records:
        record_dict = model_to_dict(record) if not isinstance(record, dict) else record

        for metric in metrics:
            if metric == 'blood_pressure':
                systolic = record_dict.get('xueyashousuoya')
                diastolic = record_dict.get('xueyashuzhangya')
                if systolic and diastolic:
                    if 'blood_pressure_systolic' not in stats:
                        stats['blood_pressure_systolic'] = []
                        stats['blood_pressure_diastolic'] = []
                    stats['blood_pressure_systolic'].append(float(systolic))
                    stats['blood_pressure_diastolic'].append(float(diastolic))
            elif metric == 'blood_sugar':
                glucose = record_dict.get('xuetangzhi')
                if glucose:
                    if 'blood_sugar' not in stats:
                        stats['blood_sugar'] = []
                    stats['blood_sugar'].append(float(glucose))
            elif metric == 'weight':
                weight = record_dict.get('tizhong')
                if weight:
                    if 'weight' not in stats:
                        stats['weight'] = []
                    stats['weight'].append(float(weight))
            elif metric == 'bmi':
                height = record_dict.get('shengao')
                weight = record_dict.get('tizhong')
                if height and weight:
                    try:
                        height_m = float(height) / 100
                        weight_kg = float(weight)
                        bmi = weight_kg / (height_m * height_m)
                        if 'bmi' not in stats:
                            stats['bmi'] = []
                        stats['bmi'].append(bmi)
                    except:
                        pass
            elif metric == 'heart_rate':
                hr = record_dict.get('xinlv')
                if hr:
                    if 'heart_rate' not in stats:
                        stats['heart_rate'] = []
                    stats['heart_rate'].append(float(hr))
            elif metric == 'cholesterol':
                chol = record_dict.get('danguchun')
                if chol:
                    if 'cholesterol' not in stats:
                        stats['cholesterol'] = []
                    stats['cholesterol'].append(float(chol))

    # 计算平均值
    avg_record = {}
    for key, values in stats.items():
        if values:
            avg_record[key] = sum(values) / len(values)

    return avg_record


def _extract_metrics_from_record(record_dict, metrics, patient_data=None):
    """从记录中提取指标数据"""
    extracted_metrics = {}

    for metric in metrics:
        if metric == 'blood_pressure':
            systolic = record_dict.get('xueyashousuoya') or record_dict.get('blood_pressure_systolic')
            diastolic = record_dict.get('xueyashuzhangya') or record_dict.get('blood_pressure_diastolic')
            if systolic and diastolic:
                try:
                    bp_result = HealthMetricsCalculator.classify_blood_pressure(float(systolic), float(diastolic))
                    extracted_metrics['blood_pressure'] = {
                        'systolic': float(systolic),
                        'diastolic': float(diastolic),
                        'value': f"{systolic}/{diastolic}",
                        'category': bp_result.get('category_cn'),
                        'level': bp_result.get('level'),
                        'is_hypertensive': bp_result.get('is_hypertensive')
                    }
                except:
                    extracted_metrics['blood_pressure'] = {
                        'systolic': systolic,
                        'diastolic': diastolic,
                        'value': f"{systolic}/{diastolic}"
                    }
        elif metric == 'blood_sugar':
            glucose = record_dict.get('xuetangzhi') or record_dict.get('blood_sugar')
            if glucose:
                try:
                    bs_result = HealthMetricsCalculator.classify_blood_sugar(float(glucose))
                    extracted_metrics['blood_sugar'] = {
                        'value': float(glucose),
                        'category': bs_result.get('category_cn'),
                        'level': bs_result.get('level'),
                        'is_diabetic': bs_result.get('is_diabetic')
                    }
                except:
                    extracted_metrics['blood_sugar'] = {
                        'value': glucose
                    }
        elif metric == 'weight':
            weight = record_dict.get('tizhong') or record_dict.get('weight')
            if weight:
                extracted_metrics['weight'] = {
                    'value': float(weight) if isinstance(weight, (int, float, str)) else weight,
                    'unit': 'kg'
                }
        elif metric == 'bmi':
            bmi_value = record_dict.get('bmi')
            if bmi_value:
                extracted_metrics['bmi'] = {
                    'value': float(bmi_value),
                    'category': HealthMetricsCalculator.classify_bmi(float(bmi_value)).get('category_cn') if bmi_value else '未知'
                }
            elif patient_data and 'shengao' in patient_data and 'tizhong' in patient_data:
                height = patient_data.get('shengao')
                weight = patient_data.get('tizhong')
                if height and weight:
                    try:
                        bmi_result = HealthMetricsCalculator.calculate_bmi(float(height), float(weight))
                        extracted_metrics['bmi'] = {
                            'value': bmi_result.get('bmi'),
                            'category': bmi_result.get('category_cn')
                        }
                    except:
                        pass
        elif metric == 'heart_rate':
            hr = record_dict.get('xinlv') or record_dict.get('heart_rate')
            if hr:
                extracted_metrics['heart_rate'] = {
                    'value': float(hr) if isinstance(hr, (int, float, str)) else hr,
                    'unit': 'bpm'
                }
        elif metric == 'cholesterol':
            chol = record_dict.get('danguchun') or record_dict.get('cholesterol')
            if chol:
                extracted_metrics['cholesterol'] = {
                    'value': float(chol) if isinstance(chol, (int, float, str)) else chol,
                    'unit': 'mg/dL'
                }

    return extracted_metrics


def _analyze_timeframe_comparison(timeframe_data, metrics, timeframe1, timeframe2):
    """分析时间段对比数据"""
    if len(timeframe_data) != 2:
        return {}

    analysis = {}

    for metric in metrics:
        values1 = None
        values2 = None

        if metric in timeframe_data[0]:
            metric_data1 = timeframe_data[0][metric]
            if 'value' in metric_data1:
                values1 = metric_data1['value']
            elif 'systolic' in metric_data1:
                values1 = metric_data1['systolic']

        if metric in timeframe_data[1]:
            metric_data2 = timeframe_data[1][metric]
            if 'value' in metric_data2:
                values2 = metric_data2['value']
            elif 'systolic' in metric_data2:
                values2 = metric_data2['systolic']

        if values1 is not None and values2 is not None:
            try:
                change = values2 - values1
                change_percent = (change / values1 * 100) if values1 != 0 else 0

                analysis[metric] = {
                    'timeframe1_value': values1,
                    'timeframe2_value': values2,
                    'change': change,
                    'change_percent': change_percent,
                    'trend': '上升' if change > 0 else '下降' if change < 0 else '稳定',
                    'significance': '显著' if abs(change_percent) > 10 else '轻微' if abs(change_percent) > 5 else '稳定'
                }
            except:
                pass

    return analysis


def _generate_timeframe_comparison_summary(timeframe_comparison, metrics, timeframe1, timeframe2):
    """生成时间段对比分析摘要"""
    if not timeframe_comparison:
        return f"在{timeframe1}和{timeframe2}时间段内未发现显著变化。"

    significant_changes = []
    for metric, analysis in timeframe_comparison.items():
        if analysis.get('significance') == '显著':
            trend = analysis.get('trend')
            change_percent = analysis.get('change_percent', 0)

            if metric == 'blood_pressure':
                significant_changes.append(f"血压{trend}{abs(change_percent):.1f}%")
            elif metric == 'blood_sugar':
                significant_changes.append(f"血糖{trend}{abs(change_percent):.1f}%")
            elif metric == 'bmi':
                significant_changes.append(f"BMI{trend}{abs(change_percent):.1f}%")
            elif metric == 'weight':
                significant_changes.append(f"体重{trend}{abs(change_percent):.1f}%")

    if significant_changes:
        return f"从{timeframe1}到{timeframe2}，{', '.join(significant_changes)}变化显著。"
    else:
        return f"从{timeframe1}到{timeframe2}，各项指标变化平稳，无显著差异。"


def _analyze_comparison(all_patients_data, metrics):
    """分析患者对比数据"""
    analysis = {}

    for metric in metrics:
        metric_values = []
        for patient_data in all_patients_data:
            if metric in patient_data:
                if 'value' in patient_data[metric]:
                    metric_values.append(patient_data[metric]['value'])
                elif 'systolic' in patient_data[metric]:
                    # 对于血压，使用收缩压
                    metric_values.append(patient_data[metric]['systolic'])

        if metric_values:
            try:
                analysis[metric] = {
                    'min': min(metric_values),
                    'max': max(metric_values),
                    'range': max(metric_values) - min(metric_values),
                    'avg': sum(metric_values) / len(metric_values)
                }
            except:
                pass

    return analysis


def _generate_comparison_summary(comparison_analysis, metrics):
    """生成对比分析摘要"""
    if not comparison_analysis:
        return "对比分析未发现显著差异。"

    summary_parts = []

    for metric, stats in comparison_analysis.items():
        if stats['range'] > 0:
            if metric == 'blood_pressure':
                summary_parts.append(f"血压差异{stats['range']:.1f}mmHg")
            elif metric == 'blood_sugar':
                summary_parts.append(f"血糖差异{stats['range']:.1f}mmol/L")
            elif metric == 'bmi':
                summary_parts.append(f"BMI差异{stats['range']:.1f}")

    if summary_parts:
        return f"患者间{'、'.join(summary_parts)}较为明显。"
    else:
        return "患者间健康指标差异不大。"


def _get_anomaly_metrics(anomalies):
    """获取异常指标统计"""
    metrics_count = {}
    for anomaly in anomalies:
        metric = anomaly['metric']
        metrics_count[metric] = metrics_count.get(metric, 0) + 1

    return metrics_count


def _generate_anomaly_recommendations(anomalies):
    """生成异常处理建议"""
    recommendations = []

    high_risk_count = sum(1 for a in anomalies if a['severity'] == '高危')
    if high_risk_count > 0:
        recommendations.append({
            'priority': '高',
            'content': f"发现{high_risk_count}项高风险异常，建议立即复查确认。",
            'action': '安排紧急复查'
        })

    # 按异常类型分组建议
    metric_groups = {}
    for anomaly in anomalies:
        metric = anomaly['metric']
        if metric not in metric_groups:
            metric_groups[metric] = []
        metric_groups[metric].append(anomaly)

    for metric, anomalies_list in metric_groups.items():
        if len(anomalies_list) >= 3:
            recommendations.append({
                'priority': '中',
                'content': f"{metric}多次出现异常，建议进行专项检查。",
                'action': f'专项{metric}检查'
            })

    return recommendations


def _generate_anomaly_summary(anomalies, timeframe):
    """生成异常检测摘要"""
    if not anomalies:
        return f"在{timeframe}时间范围内未检测到显著异常。"

    total = len(anomalies)
    high_risk = sum(1 for a in anomalies if a['severity'] == '高危')

    if high_risk > 0:
        return f"在{timeframe}时间范围内检测到{total}项异常，其中{high_risk}项高风险异常需立即处理。"
    else:
        return f"在{timeframe}时间范围内检测到{total}项异常，建议关注并定期复查。"


def health_visualization_patient_metrics(request):
    """
    患者健康指标汇总数据
    POST/GET参数:
    - patient_id: 患者ID（用户账号）
    - include_history: 是否包含历史数据（true/false，默认false）
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        try:
            # 获取请求参数
            req_dict = request.session.get("req_dict", {})

            if request.method == "POST":
                import json as json_module
                try:
                    post_data = json_module.loads(request.body.decode('utf-8'))
                    req_dict.update(post_data)
                except:
                    post_data = request.POST.dict()
                    req_dict.update(post_data)

            patient_id = req_dict.get("patient_id") or req_dict.get("yonghuzhanghao")
            include_history = req_dict.get("include_history", "false").lower() == "true"

            if not patient_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少患者ID参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 获取患者基本信息
            patient = None
            patient_data = {}
            # 判断patient_id是否为数字（如果是，可能是huanzhe值，即yonghu.id）
            if patient_id.isdigit():
                try:
                    patient = yonghu.objects.get(id=int(patient_id))
                    patient_data = model_to_dict(patient)
                except yonghu.DoesNotExist:
                    pass

            # 如果没找到，尝试用yonghuzhanghao查找
            if not patient:
                try:
                    patient = yonghu.objects.get(yonghuzhanghao=patient_id)
                    patient_data = model_to_dict(patient)
                except yonghu.DoesNotExist:
                    msg['code'] = crud_error_code
                    msg['msg'] = f"未找到患者: {patient_id}"
                    return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 获取最新健康数据（通过huanzhe字段查询，huanzhe存储的是yonghu.id）
            latest_record = jiankangshuju.objects.filter(
                huanzhe=str(patient.id)
            ).order_by('-addtime').first()

            # 从健康数据记录中获取患者信息（yonghu表可能缺少部分字段）
            if latest_record:
                record_dict = model_to_dict(latest_record)
                # 优先使用jiankangshuju表中的数据（更完整）
                patient_name = record_dict.get("xingming") or patient_data.get("yonghuxingming") or patient_data.get("xingming")
                patient_gender = record_dict.get("xingbie") or patient_data.get("xingbie")
                patient_age = record_dict.get("nianling") or patient_data.get("nianling")
                record_height = record_dict.get("shengao")
                record_weight = record_dict.get("tizhong")
            else:
                record_dict = {}
                patient_name = patient_data.get("yonghuxingming") or patient_data.get("xingming")
                patient_gender = patient_data.get("xingbie")
                patient_age = patient_data.get("nianling")
                record_height = None
                record_weight = None

            metrics_data = {
                "patient_info": {
                    "patient_id": patient_id,
                    "name": patient_name,
                    "gender": patient_gender,
                    "age": patient_age,
                    "height": record_height,
                    "weight": record_weight
                },
                "latest_update": latest_record.addtime.strftime("%Y-%m-%d %H:%M:%S") if latest_record and latest_record.addtime else datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "metrics": {},
                "risk_level": "未评估"
            }

            if latest_record:
                # 计算BMI（优先使用jiankangshuju表中的身高体重）
                height = record_height or patient_data.get("shengao")
                weight = record_weight or patient_data.get("tizhong")
                if height and weight:
                    try:
                        height_m = float(height) / 100
                        weight_kg = float(weight)
                        bmi = weight_kg / (height_m * height_m)
                        bmi_result = HealthMetricsCalculator.calculate_bmi(float(height), float(weight))
                        metrics_data["metrics"]["bmi"] = {
                            "value": round(bmi, 1),
                            "category": bmi_result.get("category_cn"),
                            "status": "正常" if bmi_result.get("category_cn") == "正常" else "异常"
                        }
                    except:
                        pass

                # 血压指标
                systolic = record_dict.get("xueyashousuoya")
                diastolic = record_dict.get("xueyashuzhangya")
                if systolic and diastolic:
                    bp_result = HealthMetricsCalculator.classify_blood_pressure(float(systolic), float(diastolic))
                    metrics_data["metrics"]["blood_pressure"] = {
                        "systolic": systolic,
                        "diastolic": diastolic,
                        "value": f"{systolic}/{diastolic}",
                        "category": bp_result.get("category_cn"),
                        "is_hypertensive": bp_result.get("is_hypertensive"),
                        "status": "正常" if not bp_result.get("is_hypertensive") else "异常"
                    }

                # 血糖指标
                glucose = record_dict.get("xuetangzhi")
                if glucose:
                    bs_result = HealthMetricsCalculator.classify_blood_sugar(float(glucose))
                    metrics_data["metrics"]["blood_sugar"] = {
                        "value": glucose,
                        "category": bs_result.get("category_cn"),
                        "is_diabetic": bs_result.get("is_diabetic"),
                        "type": "空腹血糖",  # 默认为空腹血糖
                        "time": record_dict.get("addtime"),
                        "status": "正常" if not bs_result.get("is_diabetic") else "异常"
                    }

                # 血脂指标（如果有数据）
                cholesterol = record_dict.get("danguchun")
                triglyceride = record_dict.get("xuezhi_danyouzhi")  # 假设这是甘油三酯
                hdl = record_dict.get("xuezhi_gaomiduzhidanbai")  # 假设这是高密度脂蛋白

                if cholesterol or triglyceride or hdl:
                    # 转换单位（如果需要）
                    cholesterol_mg = float(cholesterol) if cholesterol else 0
                    # 简单评估
                    blood_lipid_status = "正常"
                    if cholesterol_mg > 240:
                        blood_lipid_status = "异常"

                    metrics_data["metrics"]["blood_lipid"] = {
                        "total_cholesterol": cholesterol,
                        "triglyceride": triglyceride,
                        "hdl": hdl,
                        "status": blood_lipid_status
                    }

                # 心率指标
                heart_rate = record_dict.get("xinlv")
                if heart_rate:
                    hr_status = "正常" if 60 <= float(heart_rate) <= 100 else "异常"
                    metrics_data["metrics"]["heart_rate"] = {
                        "value": heart_rate,
                        "time": record_dict.get("addtime"),
                        "status": hr_status
                    }

                # 计算风险等级（简单逻辑）
                risk_factors = []
                if "blood_pressure" in metrics_data["metrics"] and metrics_data["metrics"]["blood_pressure"]["is_hypertensive"]:
                    risk_factors.append("高血压")
                if "blood_sugar" in metrics_data["metrics"] and metrics_data["metrics"]["blood_sugar"]["is_diabetic"]:
                    risk_factors.append("糖尿病")
                if "bmi" in metrics_data["metrics"] and metrics_data["metrics"]["bmi"]["category"] in ["超重", "肥胖"]:
                    risk_factors.append("体重异常")

                if len(risk_factors) >= 2:
                    metrics_data["risk_level"] = "高风险"
                elif len(risk_factors) == 1:
                    metrics_data["risk_level"] = "中风险"
                else:
                    metrics_data["risk_level"] = "低风险"

                metrics_data["latest_update"] = record_dict.get("addtime", metrics_data["latest_update"])

            # 如果需要历史数据
            if include_history:
                history_records = jiankangshuju.objects.filter(
                    huanzhe=patient_id
                ).order_by('-addtime')[:10]  # 最近10条记录

                history_data = []
                for record in history_records:
                    record_dict = model_to_dict(record)
                    history_data.append({
                        "time": record_dict.get("addtime"),
                        "blood_pressure": {
                            "systolic": record_dict.get("xueyashousuoya"),
                            "diastolic": record_dict.get("xueyashuzhangya")
                        },
                        "blood_sugar": record_dict.get("xuetangzhi"),
                        "weight": record_dict.get("tizhong"),
                        "heart_rate": record_dict.get("xinlv")
                    })

                metrics_data["history"] = history_data

            msg['data'] = metrics_data

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"获取患者指标数据失败: {str(e)}"
            logging.error(f"患者指标数据获取错误: {str(e)}", exc_info=True)

        return JsonResponse(msg, encoder=CustomJsonEncoder)


# 测试函数
if __name__ == "__main__":
    print("健康可视化模块测试...")

    # 这里可以添加测试代码
    test_data = {
        "patient_id": "test001",
        "timeframe": "30d",
        "metrics": "blood_pressure,blood_sugar,weight"
    }

    print("模块导入成功，功能函数已定义。")