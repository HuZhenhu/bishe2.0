#coding:utf-8
"""
AI助手视图模块
提供AI辅助诊断建议的API接口
"""
__author__ = "ila"

import base64, copy, logging, os, time, xlrd, json
from typing import Dict
from django.http import JsonResponse, FileResponse
from django.apps import apps
import datetime
from django.db.models.aggregates import Count, Sum, Avg, Max, Min
from django.db.models import Case, When, IntegerField, F, Q
from django.forms import model_to_dict
from .models import jiankangshuju, jiankangbaogao, yonghu, yisheng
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

# 导入AI助手模块
from .ai_assistant import AIHealthAssistant, generate_ai_health_recommendations, save_doctor_modifications
from .health_metrics import HealthMetricsCalculator, calculate_patient_health_metrics
from .health_analytics import HealthDataAnalyzer, analyze_health_trends_advanced


def ai_assistant_generate_recommendations(request):
    """
    AI生成健康建议
    POST/GET参数:
    - patient_id: 患者ID（用户账号）
    - include_history: 是否包含历史数据分析（true/false，默认true）
    - timeframe: 历史数据时间范围（7d/30d/90d/all，默认30d）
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
            include_history = req_dict.get("include_history", "true").lower() == "true"
            timeframe = req_dict.get("timeframe", "30d")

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

            # 获取患者最新健康数据
            try:
                latest_record = jiankangshuju.objects.filter(
                    huanzhe=patient_id
                ).order_by('-addtime').first()

                if latest_record:
                    latest_data = model_to_dict(latest_record)
                    # 合并患者基本信息和健康数据
                    for key, value in latest_data.items():
                        if key not in patient_data or not patient_data[key]:
                            patient_data[key] = value
                else:
                    msg['code'] = crud_error_code
                    msg['msg'] = f"患者 {patient_id} 无健康数据记录"
                    return JsonResponse(msg, encoder=CustomJsonEncoder)
            except Exception as e:
                msg['code'] = crud_error_code
                msg['msg'] = f"获取健康数据失败: {str(e)}"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 计算健康指标
            health_metrics = calculate_patient_health_metrics(patient_data)

            # 趋势分析数据
            trend_analysis = None
            if include_history:
                try:
                    # 根据时间范围获取历史数据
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

                    health_records = health_records.order_by('addtime')

                    # 转换为字典列表
                    historical_data = []
                    for record in health_records:
                        record_dict = model_to_dict(record)
                        historical_data.append(record_dict)

                    if len(historical_data) >= 2:
                        # 进行趋势分析
                        analyzer = HealthDataAnalyzer()
                        trend_analysis = analyzer.analyze_patient_trends_advanced(historical_data)

                except Exception as e:
                    logging.warning(f"趋势分析失败，继续生成建议: {str(e)}")
                    # 趋势分析失败不影响生成建议

            # 生成AI建议
            assistant = AIHealthAssistant()
            recommendations = assistant.generate_health_recommendations(
                patient_data, health_metrics, trend_analysis
            )

            # 准备返回数据
            response_data = {
                "patient_id": patient_id,
                "patient_name": patient_data.get('xingming', ''),
                "generation_time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "recommendations": recommendations,
                "health_metrics_summary": {
                    "bmi": health_metrics.get("calculated_metrics", {}).get("bmi", {}),
                    "blood_pressure": health_metrics.get("calculated_metrics", {}).get("blood_pressure", {}),
                    "blood_sugar": health_metrics.get("calculated_metrics", {}).get("blood_sugar", {})
                }
            }

            msg['data'] = response_data
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"生成AI建议失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)


def ai_assistant_save_modifications(request):
    """
    保存医生修改的建议
    POST参数:
    - patient_id: 患者ID
    - original_recommendations: 原始AI建议（JSON字符串）
    - modified_recommendations: 修改后的建议（JSON字符串）
    - doctor_id: 医生ID（可选）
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

            patient_id = req_dict.get("patient_id")
            original_recommendations_str = req_dict.get("original_recommendations")
            modified_recommendations_str = req_dict.get("modified_recommendations")
            doctor_id = req_dict.get("doctor_id")

            if not patient_id or not original_recommendations_str or not modified_recommendations_str:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少必要参数：patient_id, original_recommendations, modified_recommendations"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 解析JSON数据
            try:
                original_recommendations = json.loads(original_recommendations_str)
                modified_recommendations = json.loads(modified_recommendations_str)
            except json.JSONDecodeError as e:
                msg['code'] = crud_error_code
                msg['msg'] = f"JSON解析失败: {str(e)}"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 保存修改
            result = save_doctor_modifications(
                patient_id, original_recommendations, modified_recommendations, doctor_id
            )

            if result.get("success"):
                msg['data'] = result
            else:
                msg['code'] = crud_error_code
                msg['msg'] = result.get("message", "保存失败")
                msg['data'] = result

            return JsonResponse(msg, encoder=CustomJsonEncoder)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"保存修改失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)


def ai_assistant_quick_analyze(request):
    """
    一键智能分析（整合健康指标计算、趋势分析和AI建议）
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

            # 获取所有健康数据
            try:
                health_records = jiankangshuju.objects.filter(
                    huanzhe=patient_id
                ).order_by('addtime')

                if not health_records.exists():
                    msg['code'] = crud_error_code
                    msg['msg'] = f"患者 {patient_id} 无健康数据记录"
                    return JsonResponse(msg, encoder=CustomJsonEncoder)

                # 转换为字典列表
                historical_data = []
                for record in health_records:
                    record_dict = model_to_dict(record)
                    historical_data.append(record_dict)

                # 使用最新数据作为当前数据
                current_data = historical_data[-1] if historical_data else patient_data

            except Exception as e:
                msg['code'] = crud_error_code
                msg['msg'] = f"获取健康数据失败: {str(e)}"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 执行一键智能分析流程
            analysis_results = {}

            # 1. 计算健康指标
            health_metrics = calculate_patient_health_metrics(current_data)
            analysis_results["health_metrics"] = health_metrics

            # 2. 趋势分析（如果有足够历史数据）
            if len(historical_data) >= 2:
                analyzer = HealthDataAnalyzer()
                trend_analysis = analyzer.analyze_patient_trends_advanced(historical_data)
                analysis_results["trend_analysis"] = trend_analysis

                # 3. 健康风险评估
                risk_prediction = analyzer.predict_health_risks(current_data, historical_data)
                analysis_results["risk_prediction"] = risk_prediction
            else:
                analysis_results["trend_analysis"] = {"error": "数据不足，无法进行趋势分析"}
                analysis_results["risk_prediction"] = {"error": "数据不足，无法进行风险评估"}

            # 4. 生成AI建议
            assistant = AIHealthAssistant()
            recommendations = assistant.generate_health_recommendations(
                current_data, health_metrics,
                analysis_results.get("trend_analysis") if "error" not in analysis_results.get("trend_analysis", {}) else None
            )
            analysis_results["ai_recommendations"] = recommendations

            # 5. 生成分析摘要
            analysis_summary = _generate_analysis_summary(analysis_results)
            analysis_results["summary"] = analysis_summary

            # 准备返回数据
            response_data = {
                "patient_id": patient_id,
                "patient_name": patient_data.get('xingming', ''),
                "analysis_time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "data_points": len(historical_data),
                "analysis_results": analysis_results
            }

            msg['data'] = response_data
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"一键智能分析失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)


def ai_assistant_get_history(request):
    """
    获取患者的AI建议历史
    POST/GET参数:
    - patient_id: 患者ID
    - limit: 返回记录数量（默认10）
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
            limit = int(req_dict.get("limit", 10))

            if not patient_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少患者ID参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 这里应该从数据库查询历史记录
            # 暂时返回模拟数据
            assistant = AIHealthAssistant()
            history_result = assistant.get_patient_recommendation_history(patient_id, limit)

            msg['data'] = history_result
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"获取历史记录失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)


def _generate_analysis_summary(analysis_results: Dict) -> str:
    """生成分析摘要"""
    summary_parts = []

    # 健康指标摘要
    health_metrics = analysis_results.get("health_metrics", {})
    calc_metrics = health_metrics.get("calculated_metrics", {})

    if calc_metrics:
        # BMI
        bmi_info = calc_metrics.get("bmi", {})
        if isinstance(bmi_info, dict):
            bmi_category = bmi_info.get("category_cn", "")
            if bmi_category:
                summary_parts.append(f"体重状况：{bmi_category}")

        # 血压
        bp_info = calc_metrics.get("blood_pressure", {})
        if isinstance(bp_info, dict) and bp_info.get("is_hypertensive", False):
            bp_category = bp_info.get("category_cn", "")
            summary_parts.append(f"血压状况：{bp_category}")

        # 血糖
        bs_info = calc_metrics.get("blood_sugar", {})
        if isinstance(bs_info, dict):
            bs_category = bs_info.get("category_cn", "")
            if bs_category != "正常":
                summary_parts.append(f"血糖状况：{bs_category}")

    # 趋势分析摘要
    trend_analysis = analysis_results.get("trend_analysis", {})
    if "summary" in trend_analysis:
        summary_parts.append(f"趋势分析：{trend_analysis['summary']}")

    # AI建议摘要
    ai_recommendations = analysis_results.get("ai_recommendations", {})
    if "summary" in ai_recommendations:
        summary_parts.append(f"AI建议：{ai_recommendations['summary']}")

    # 风险预测摘要
    risk_prediction = analysis_results.get("risk_prediction", {})
    if "current_risk_assessment" in risk_prediction:
        risk_assessment = risk_prediction["current_risk_assessment"]
        risk_level = risk_assessment.get("risk_level", "")
        if risk_level and risk_level != "低危":
            summary_parts.append(f"风险等级：{risk_level}")

    if summary_parts:
        return "；".join(summary_parts)
    else:
        return "分析完成，未发现明显异常"


def ai_assistant_test(request):
    """测试接口"""
    msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

    test_data = {
        "module": "AI健康助手",
        "version": "1.0",
        "available_functions": [
            "ai_assistant_generate_recommendations - 生成AI健康建议",
            "ai_assistant_save_modifications - 保存医生修改",
            "ai_assistant_quick_analyze - 一键智能分析",
            "ai_assistant_get_history - 获取建议历史"
        ],
        "status": "运行正常",
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    msg['data'] = test_data
    return JsonResponse(msg, encoder=CustomJsonEncoder)