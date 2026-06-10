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

# 导入健康分析模块
from .health_analytics import HealthDataAnalyzer
from .health_metrics import HealthMetricsCalculator, calculate_patient_health_metrics
from .health_report_generator import HealthReportGenerator

# 导入缓存工具
from util.cache_utils import health_cache, cache_health_analysis


def health_analytics_anomalies(request):
    """
    患者异常数据检测
    POST/GET参数:
    - patient_id: 患者ID（用户账号）
    - timeframe: 时间范围（7d/30d/90d/all，默认all）
    - severity_filter: 异常等级过滤（all/高危/中危/低危，默认all）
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
            severity_filter = req_dict.get("severity_filter", "all")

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
                # 映射字段名
                mapped_data = {}

                # 血压数据
                if record_dict.get("xueyashousuoya"):
                    mapped_data["blood_pressure_systolic"] = float(record_dict.get("xueyashousuoya", 0))
                    mapped_data["blood_pressure_diastolic"] = float(record_dict.get("xueyashuzhangya", 0))

                # 血糖数据
                if record_dict.get("xuetangzhi"):
                    mapped_data["blood_sugar"] = float(record_dict.get("xuetangzhi", 0))

                # 心率数据
                if record_dict.get("xinlv"):
                    mapped_data["heart_rate"] = float(record_dict.get("xinlv", 0))

                # 体重数据
                if record_dict.get("tizhong"):
                    mapped_data["weight"] = float(record_dict.get("tizhong", 0))

                # 添加时间戳
                mapped_data["addtime"] = record_dict.get("addtime", "")

                health_data_list.append(mapped_data)

            # 使用健康分析器检测异常
            analyzer = HealthDataAnalyzer()
            anomalies_result = analyzer.analyze_patient_trends_advanced(health_data_list)

            # 格式化异常数据
            formatted_anomalies = []
            if "trend_analysis" in anomalies_result:
                for metric, analysis in anomalies_result["trend_analysis"].items():
                    if "anomalies" in analysis and analysis["anomalies"]:
                        for anomaly_idx in analysis["anomalies"]:
                            if anomaly_idx < len(health_data_list):
                                anomaly_data = health_data_list[anomaly_idx]

                                # 获取指标值
                                if metric == "blood_pressure_systolic":
                                    value = anomaly_data.get("blood_pressure_systolic", 0)
                                    unit = "mmHg"
                                    metric_name = "收缩压"
                                    normal_min, normal_max = 90, 140
                                elif metric == "blood_pressure_diastolic":
                                    value = anomaly_data.get("blood_pressure_diastolic", 0)
                                    unit = "mmHg"
                                    metric_name = "舒张压"
                                    normal_min, normal_max = 60, 90
                                elif metric == "blood_sugar":
                                    value = anomaly_data.get("blood_sugar", 0)
                                    unit = "mmol/L"
                                    metric_name = "血糖"
                                    normal_min, normal_max = 3.9, 6.1
                                elif metric == "heart_rate":
                                    value = anomaly_data.get("heart_rate", 0)
                                    unit = "次/分钟"
                                    metric_name = "心率"
                                    normal_min, normal_max = 60, 100
                                elif metric == "weight":
                                    value = anomaly_data.get("weight", 0)
                                    unit = "kg"
                                    metric_name = "体重"
                                    normal_min, normal_max = 0, 200  # 示例值
                                else:
                                    continue

                                # 确定异常等级
                                if normal_min <= value <= normal_max:
                                    severity = "正常"
                                else:
                                    deviation = abs(value - ((normal_min + normal_max) / 2))
                                    range_size = normal_max - normal_min
                                    if deviation > range_size:
                                        severity = "高危"
                                    elif deviation > range_size * 0.5:
                                        severity = "中危"
                                    else:
                                        severity = "低危"

                                # 跳过正常数据
                                if severity == "正常":
                                    continue

                                # 应用严重性过滤
                                if severity_filter != "all" and severity != severity_filter:
                                    continue

                                formatted_anomalies.append({
                                    "metric": metric,
                                    "metric_name": metric_name,
                                    "value": round(value, 2),
                                    "unit": unit,
                                    "normal_range": f"{normal_min}-{normal_max} {unit}",
                                    "severity": severity,
                                    "time": anomaly_data.get("addtime", ""),
                                    "suggestion": _generate_anomaly_suggestion(metric_name, value, severity)
                                })

            # 按时间倒序排序
            formatted_anomalies.sort(key=lambda x: x["time"], reverse=True)

            msg['data'] = {
                "patient_id": patient_id,
                "patient_name": patient_data.get("xingming", ""),
                "timeframe": timeframe,
                "total_anomalies": len(formatted_anomalies),
                "anomalies": formatted_anomalies[:100],  # 限制返回数量
                "summary": _generate_anomaly_summary(formatted_anomalies, timeframe)
            }

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"检测异常数据失败: {str(e)}"
            logging.error(f"异常检测错误: {str(e)}", exc_info=True)

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def health_analytics_smart_analysis(request):
    """
    一键智能分析
    POST/GET参数:
    - patient_id: 患者ID（用户账号）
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

            # 获取患者健康数据（最近90天）
            end_date = datetime.datetime.now()
            start_date = end_date - datetime.timedelta(days=90)

            health_records = jiankangshuju.objects.filter(
                huanzhe=patient_id,
                addtime__gte=start_date
            ).order_by('addtime')

            # 转换数据格式
            health_data_list = []
            for record in health_records:
                record_dict = model_to_dict(record)
                mapped_data = {}

                # 血压数据
                if record_dict.get("xueyashousuoya"):
                    mapped_data["blood_pressure_systolic"] = float(record_dict.get("xueyashousuoya", 0))
                    mapped_data["blood_pressure_diastolic"] = float(record_dict.get("xueyashuzhangya", 0))

                # 血糖数据
                if record_dict.get("xuetangzhi"):
                    mapped_data["blood_sugar"] = float(record_dict.get("xuetangzhi", 0))

                # 心率数据
                if record_dict.get("xinlv"):
                    mapped_data["heart_rate"] = float(record_dict.get("xinlv", 0))

                # 体重数据
                if record_dict.get("tizhong"):
                    mapped_data["weight"] = float(record_dict.get("tizhong", 0))

                # 血脂数据（如果有）
                if record_dict.get("xuezhi"):
                    # 这里简化处理，实际应根据字段解析
                    pass

                mapped_data["addtime"] = record_dict.get("addtime", "")
                health_data_list.append(mapped_data)

            # 执行智能分析
            analyzer = HealthDataAnalyzer()

            # 趋势分析
            trend_analysis = {}
            if health_data_list:
                trend_analysis = analyzer.analyze_patient_trends_advanced(health_data_list)

            # 健康指标计算
            metrics_calculator = HealthMetricsCalculator()
            health_metrics = calculate_patient_health_metrics(patient_data)

            # 异常检测
            anomalies_result = []
            if "trend_analysis" in trend_analysis:
                for metric, analysis in trend_analysis["trend_analysis"].items():
                    if "anomalies" in analysis and analysis["anomalies"]:
                        for anomaly_idx in analysis["anomalies"]:
                            if anomaly_idx < len(health_data_list):
                                anomaly_data = health_data_list[anomaly_idx]
                                anomalies_result.append({
                                    "metric": metric,
                                    "value": anomaly_data.get(metric, 0),
                                    "time": anomaly_data.get("addtime", "")
                                })

            # 风险评估
            risk_assessment = _assess_health_risk(health_metrics, trend_analysis, anomalies_result)

            # AI建议生成
            ai_suggestions = _generate_ai_suggestions(health_metrics, trend_analysis, anomalies_result, risk_assessment)

            msg['data'] = {
                "patient_id": patient_id,
                "patient_name": patient_data.get("xingming", ""),
                "analysis_time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "health_metrics": health_metrics,
                "trend_analysis": trend_analysis,
                "anomalies": anomalies_result[:50],  # 限制数量
                "risk_assessment": risk_assessment,
                "ai_suggestions": ai_suggestions,
                "summary": _generate_analysis_summary(health_metrics, risk_assessment, len(anomalies_result))
            }

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"智能分析失败: {str(e)}"
            logging.error(f"智能分析错误: {str(e)}", exc_info=True)

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def _generate_anomaly_suggestion(metric_name, value, severity):
    """生成异常建议"""
    suggestions = {
        "血压": {
            "高危": "血压严重异常，建议立即就医检查",
            "中危": "血压偏高/偏低，建议调整生活方式并定期监测",
            "低危": "血压轻微异常，建议注意饮食和运动"
        },
        "血糖": {
            "高危": "血糖严重异常，可能存在糖尿病风险，建议立即就医",
            "中危": "血糖偏高/偏低，建议控制饮食并定期检测",
            "低危": "血糖轻微异常，建议注意碳水化合物摄入"
        },
        "心率": {
            "高危": "心率严重异常，可能存在心脏问题，建议立即检查",
            "中危": "心率偏快/偏慢，建议适当休息并避免剧烈运动",
            "低危": "心率轻微异常，建议保持规律作息"
        }
    }

    default_suggestions = {
        "高危": f"{metric_name}严重异常，建议立即就医检查",
        "中危": f"{metric_name}异常，建议调整生活方式并定期监测",
        "低危": f"{metric_name}轻微异常，建议注意观察"
    }

    if metric_name in suggestions and severity in suggestions[metric_name]:
        return suggestions[metric_name][severity]
    else:
        return default_suggestions.get(severity, "建议定期复查")


def _generate_anomaly_summary(anomalies, timeframe):
    """生成异常检测摘要"""
    if not anomalies:
        return f"在{timeframe}时间范围内未检测到显著异常。"

    total = len(anomalies)
    high_risk = sum(1 for a in anomalies if a['severity'] == '高危')
    medium_risk = sum(1 for a in anomalies if a['severity'] == '中危')
    low_risk = sum(1 for a in anomalies if a['severity'] == '低危')

    if high_risk > 0:
        return f"在{timeframe}时间范围内检测到{total}项异常，其中{high_risk}项高风险异常需立即处理。"
    elif medium_risk > 0:
        return f"在{timeframe}时间范围内检测到{total}项异常，其中{medium_risk}项中等风险异常需关注。"
    else:
        return f"在{timeframe}时间范围内检测到{total}项轻微异常，建议定期复查。"


def _assess_health_risk(health_metrics, trend_analysis, anomalies):
    """评估健康风险"""
    risk_score = 0
    risk_factors = []

    # 基于健康指标评估
    if health_metrics.get("blood_pressure_status") == "高血压":
        risk_score += 30
        risk_factors.append("血压偏高")

    if health_metrics.get("blood_sugar_status") == "高血糖":
        risk_score += 25
        risk_factors.append("血糖偏高")

    # 基于异常数量评估
    anomaly_count = len(anomalies)
    if anomaly_count > 10:
        risk_score += 20
        risk_factors.append(f"多项异常({anomaly_count}项)")
    elif anomaly_count > 5:
        risk_score += 10
        risk_factors.append(f"较多异常({anomaly_count}项)")

    # 基于趋势评估
    if "trend_analysis" in trend_analysis:
        for metric, analysis in trend_analysis["trend_analysis"].items():
            if analysis.get("direction") == "上升" and analysis.get("change_percent", 0) > 10:
                risk_score += 5
                risk_factors.append(f"{metric}呈上升趋势")

    # 确定风险等级
    if risk_score >= 50:
        risk_level = "高风险"
    elif risk_score >= 30:
        risk_level = "中风险"
    elif risk_score >= 15:
        risk_level = "低风险"
    else:
        risk_level = "正常"

    return {
        "risk_score": min(risk_score, 100),
        "risk_level": risk_level,
        "risk_factors": risk_factors,
        "risk_reason": "、".join(risk_factors) if risk_factors else "无显著风险因素"
    }


def _generate_ai_suggestions(health_metrics, trend_analysis, anomalies, risk_assessment):
    """生成AI建议"""
    suggestions = []

    # 基于风险等级的建议
    risk_level = risk_assessment.get("risk_level", "正常")
    if risk_level == "高风险":
        suggestions.append({
            "title": "高风险预警",
            "content": "健康风险较高，建议立即就医进行全面检查",
            "type": "error",
            "priority": "高"
        })
    elif risk_level == "中风险":
        suggestions.append({
            "title": "中风险提醒",
            "content": "存在中等健康风险，建议定期监测并调整生活方式",
            "type": "warning",
            "priority": "中"
        })

    # 基于异常的建议
    if anomalies:
        anomaly_count = len(anomalies)
        suggestions.append({
            "title": "异常数据提醒",
            "content": f"检测到{anomaly_count}项异常数据，需要关注",
            "type": "info",
            "priority": "中"
        })

    # 基于健康指标的建议
    if health_metrics.get("blood_pressure_status") == "高血压":
        suggestions.append({
            "title": "血压管理建议",
            "content": "血压偏高，建议低盐饮食、适度运动、定期监测血压",
            "type": "info",
            "priority": "高"
        })

    if health_metrics.get("blood_sugar_status") == "高血糖":
        suggestions.append({
            "title": "血糖控制建议",
            "content": "血糖偏高，建议控制碳水化合物摄入，适当运动，定期检测血糖",
            "type": "info",
            "priority": "高"
        })

    # 如果没有具体建议，提供通用建议
    if not suggestions:
        suggestions.append({
            "title": "保持健康",
            "content": "当前健康状况良好，建议继续保持健康生活方式，定期体检",
            "type": "success",
            "priority": "低"
        })

    return {
        "suggestions": suggestions[:5],  # 限制建议数量
        "risk_assessment": risk_assessment
    }


def _generate_analysis_summary(health_metrics, risk_assessment, anomaly_count):
    """生成分析摘要"""
    risk_level = risk_assessment.get("risk_level", "正常")

    if risk_level == "高风险":
        return f"健康状况需要高度关注：检测到{anomaly_count}项异常数据，综合评估为高风险。建议立即就医检查。"
    elif risk_level == "中风险":
        return f"健康状况需要关注：检测到{anomaly_count}项异常数据，综合评估为中风险。建议定期监测并调整生活方式。"
    elif risk_level == "低风险":
        return f"健康状况基本良好：检测到{anomaly_count}项异常数据，综合评估为低风险。建议保持健康生活习惯。"
    else:
        return f"健康状况良好：未检测到显著异常，综合评估为正常。建议继续保持。"


# 测试函数
if __name__ == "__main__":
    print("健康分析模块测试...")
    print("模块导入成功，功能函数已定义。")