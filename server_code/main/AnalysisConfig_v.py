#coding:utf-8
"""
医生分析配置管理视图模块
提供医生个性化分析配置的CRUD接口
"""
__author__ = "ila"

import base64, copy, logging, os, time, xlrd, json
from django.http import JsonResponse, FileResponse
from django.apps import apps
import datetime
from django.db.models.aggregates import Count, Sum, Avg, Max, Min
from django.db.models import Case, When, IntegerField, F, Q
from django.forms import model_to_dict
from .models import doctor_analysis_config, yisheng, users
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


def analysis_config_save(request):
    """
    保存医生分析配置
    POST参数:
    - doctor_id: 医生ID
    - config_name: 配置名称
    - config_type: 配置类型（general/risk/trend/anomaly）
    - is_default: 是否设为默认配置（true/false）
    - 各配置字段（根据config_type不同而不同）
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

            doctor_id = req_dict.get("doctor_id") or req_dict.get("yishengzhanghao")
            config_name = req_dict.get("config_name", "默认配置")
            config_type = req_dict.get("config_type", "general")
            is_default = req_dict.get("is_default", "false").lower() == "true"

            if not doctor_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少医生ID参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 验证医生是否存在
            try:
                doctor = yisheng.objects.get(yishengzhanghao=doctor_id)
            except yisheng.DoesNotExist:
                msg['code'] = crud_error_code
                msg['msg'] = f"未找到医生: {doctor_id}"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 如果设为默认配置，先取消其他默认配置
            if is_default:
                doctor_analysis_config.objects.filter(
                    doctor_id=doctor_id,
                    is_default="是"
                ).update(is_default="否")

            # 准备配置数据
            config_data = {
                "doctor_id": doctor_id,
                "config_name": config_name,
                "config_type": config_type,
                "is_default": "是" if is_default else "否",
                "addtime": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            # 根据配置类型处理不同字段
            if config_type == "general" or config_type == "all":
                # 指标正常范围
                config_data["blood_pressure_systolic_min"] = req_dict.get("blood_pressure_systolic_min", 90)
                config_data["blood_pressure_systolic_max"] = req_dict.get("blood_pressure_systolic_max", 120)
                config_data["blood_pressure_diastolic_min"] = req_dict.get("blood_pressure_diastolic_min", 60)
                config_data["blood_pressure_diastolic_max"] = req_dict.get("blood_pressure_diastolic_max", 80)
                config_data["blood_sugar_fasting_min"] = req_dict.get("blood_sugar_fasting_min", 3.9)
                config_data["blood_sugar_fasting_max"] = req_dict.get("blood_sugar_fasting_max", 6.1)
                config_data["bmi_min"] = req_dict.get("bmi_min", 18.5)
                config_data["bmi_max"] = req_dict.get("bmi_max", 24)
                config_data["heart_rate_min"] = req_dict.get("heart_rate_min", 60)
                config_data["heart_rate_max"] = req_dict.get("heart_rate_max", 100)
                config_data["cholesterol_max"] = req_dict.get("cholesterol_max", 200)

            if config_type == "risk" or config_type == "all":
                # 风险评估权重
                config_data["risk_weight_age"] = req_dict.get("risk_weight_age", 0.15)
                config_data["risk_weight_bmi"] = req_dict.get("risk_weight_bmi", 0.15)
                config_data["risk_weight_blood_pressure"] = req_dict.get("risk_weight_blood_pressure", 0.20)
                config_data["risk_weight_blood_sugar"] = req_dict.get("risk_weight_blood_sugar", 0.20)
                config_data["risk_weight_cholesterol"] = req_dict.get("risk_weight_cholesterol", 0.15)
                config_data["risk_weight_family_history"] = req_dict.get("risk_weight_family_history", 0.10)
                config_data["risk_weight_smoking"] = req_dict.get("risk_weight_smoking", 0.05)

            if config_type == "trend" or config_type == "all":
                # 趋势分析周期
                config_data["trend_period_short"] = req_dict.get("trend_period_short", 7)  # 7天
                config_data["trend_period_medium"] = req_dict.get("trend_period_medium", 30)  # 30天
                config_data["trend_period_long"] = req_dict.get("trend_period_long", 90)  # 90天

            if config_type == "anomaly" or config_type == "all":
                # 异常检测阈值（标准差倍数）
                config_data["anomaly_threshold_mild"] = req_dict.get("anomaly_threshold_mild", 1.5)
                config_data["anomaly_threshold_moderate"] = req_dict.get("anomaly_threshold_moderate", 2.0)
                config_data["anomaly_threshold_severe"] = req_dict.get("anomaly_threshold_severe", 3.0)

            # 其他配置（JSON格式）
            other_config = {}
            other_config_keys = ["report_template", "alert_rules", "display_preferences"]
            for key in other_config_keys:
                if key in req_dict:
                    try:
                        other_config[key] = json.loads(req_dict[key])
                    except:
                        other_config[key] = req_dict[key]

            config_data["other_config"] = json.dumps(other_config, ensure_ascii=False)
            config_data["description"] = req_dict.get("description", "")

            # 保存配置
            try:
                # 检查是否已存在同名配置
                existing_config = doctor_analysis_config.objects.filter(
                    doctor_id=doctor_id,
                    config_name=config_name
                ).first()

                if existing_config:
                    # 更新现有配置
                    for key, value in config_data.items():
                        setattr(existing_config, key, value)
                    existing_config.save()
                    config_id = existing_config.id
                    operation = "更新"
                else:
                    # 创建新配置
                    new_config = doctor_analysis_config(**config_data)
                    new_config.save()
                    config_id = new_config.id
                    operation = "创建"

                msg['msg'] = f"配置{operation}成功"
                msg['data'] = {
                    "config_id": config_id,
                    "config_name": config_name,
                    "config_type": config_type,
                    "is_default": is_default,
                    "operation": operation
                }

            except Exception as e:
                msg['code'] = crud_error_code
                msg['msg'] = f"保存配置失败: {str(e)}"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            return JsonResponse(msg, encoder=CustomJsonEncoder)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"保存配置失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)


def analysis_config_list(request):
    """
    获取医生的配置列表
    POST/GET参数:
    - doctor_id: 医生ID
    - config_type: 配置类型（可选，用于筛选）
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

            doctor_id = req_dict.get("doctor_id") or req_dict.get("yishengzhanghao")
            config_type = req_dict.get("config_type")

            if not doctor_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少医生ID参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 查询配置
            query = doctor_analysis_config.objects.filter(doctor_id=doctor_id)

            if config_type:
                query = query.filter(config_type=config_type)

            query = query.order_by('-addtime')

            configs = []
            for config in query:
                config_dict = model_to_dict(config)

                # 解析其他配置
                if config_dict.get("other_config"):
                    try:
                        config_dict["other_config"] = json.loads(config_dict["other_config"])
                    except:
                        pass

                configs.append(config_dict)

            msg['data'] = {
                "doctor_id": doctor_id,
                "config_count": len(configs),
                "configs": configs
            }

            return JsonResponse(msg, encoder=CustomJsonEncoder)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"获取配置列表失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)


def analysis_config_detail(request):
    """
    获取配置详情
    POST/GET参数:
    - config_id: 配置ID
    或
    - doctor_id: 医生ID
    - config_name: 配置名称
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

            config_id = req_dict.get("config_id")
            doctor_id = req_dict.get("doctor_id") or req_dict.get("yishengzhanghao")
            config_name = req_dict.get("config_name")

            # 查询配置
            if config_id:
                try:
                    config = doctor_analysis_config.objects.get(id=config_id)
                except doctor_analysis_config.DoesNotExist:
                    msg['code'] = crud_error_code
                    msg['msg'] = f"未找到配置ID: {config_id}"
                    return JsonResponse(msg, encoder=CustomJsonEncoder)
            elif doctor_id and config_name:
                try:
                    config = doctor_analysis_config.objects.get(
                        doctor_id=doctor_id,
                        config_name=config_name
                    )
                except doctor_analysis_config.DoesNotExist:
                    msg['code'] = crud_error_code
                    msg['msg'] = f"未找到配置: {doctor_id}/{config_name}"
                    return JsonResponse(msg, encoder=CustomJsonEncoder)
            else:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少配置ID或医生ID和配置名称"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            config_dict = model_to_dict(config)

            # 解析其他配置
            if config_dict.get("other_config"):
                try:
                    config_dict["other_config"] = json.loads(config_dict["other_config"])
                except:
                    pass

            msg['data'] = config_dict
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"获取配置详情失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)


def analysis_config_delete(request):
    """
    删除配置
    POST参数:
    - config_id: 配置ID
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

            config_id = req_dict.get("config_id")

            if not config_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少配置ID参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            try:
                config = doctor_analysis_config.objects.get(id=config_id)
                config_name = config.config_name
                doctor_id = config.doctor_id

                # 检查是否为默认配置
                if config.is_default == "是":
                    msg['code'] = crud_error_code
                    msg['msg'] = "不能删除默认配置，请先设置其他配置为默认"
                    return JsonResponse(msg, encoder=CustomJsonEncoder)

                config.delete()

                msg['msg'] = f"配置删除成功: {config_name}"
                msg['data'] = {
                    "config_id": config_id,
                    "config_name": config_name,
                    "doctor_id": doctor_id
                }

            except doctor_analysis_config.DoesNotExist:
                msg['code'] = crud_error_code
                msg['msg'] = f"未找到配置ID: {config_id}"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            return JsonResponse(msg, encoder=CustomJsonEncoder)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"删除配置失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)


def analysis_config_set_default(request):
    """
    设置默认配置
    POST参数:
    - config_id: 配置ID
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

            config_id = req_dict.get("config_id")

            if not config_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少配置ID参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            try:
                config = doctor_analysis_config.objects.get(id=config_id)
                doctor_id = config.doctor_id

                # 取消该医生的所有默认配置
                doctor_analysis_config.objects.filter(
                    doctor_id=doctor_id,
                    is_default="是"
                ).update(is_default="否")

                # 设置新的默认配置
                config.is_default = "是"
                config.save()

                msg['msg'] = f"已设置为默认配置: {config.config_name}"
                msg['data'] = {
                    "config_id": config_id,
                    "config_name": config.config_name,
                    "doctor_id": doctor_id
                }

            except doctor_analysis_config.DoesNotExist:
                msg['code'] = crud_error_code
                msg['msg'] = f"未找到配置ID: {config_id}"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            return JsonResponse(msg, encoder=CustomJsonEncoder)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"设置默认配置失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)


def analysis_config_get_default(request):
    """
    获取医生的默认配置
    POST/GET参数:
    - doctor_id: 医生ID
    - config_type: 配置类型（可选）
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

            doctor_id = req_dict.get("doctor_id") or req_dict.get("yishengzhanghao")
            config_type = req_dict.get("config_type")

            if not doctor_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少医生ID参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 查询默认配置
            query = doctor_analysis_config.objects.filter(
                doctor_id=doctor_id,
                is_default="是"
            )

            if config_type:
                query = query.filter(config_type=config_type)

            default_configs = []
            for config in query:
                config_dict = model_to_dict(config)

                # 解析其他配置
                if config_dict.get("other_config"):
                    try:
                        config_dict["other_config"] = json.loads(config_dict["other_config"])
                    except:
                        pass

                default_configs.append(config_dict)

            if not default_configs:
                # 如果没有默认配置，返回系统默认值
                default_configs = [_get_system_default_config(config_type)]

            msg['data'] = {
                "doctor_id": doctor_id,
                "default_configs": default_configs
            }

            return JsonResponse(msg, encoder=CustomJsonEncoder)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"获取默认配置失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)


def _get_system_default_config(config_type=None):
    """获取系统默认配置"""
    system_default = {
        "config_name": "系统默认",
        "config_type": "all",
        "is_default": "是",
        "blood_pressure_systolic_min": 90,
        "blood_pressure_systolic_max": 120,
        "blood_pressure_diastolic_min": 60,
        "blood_pressure_diastolic_max": 80,
        "blood_sugar_fasting_min": 3.9,
        "blood_sugar_fasting_max": 6.1,
        "bmi_min": 18.5,
        "bmi_max": 24,
        "heart_rate_min": 60,
        "heart_rate_max": 100,
        "cholesterol_max": 200,
        "risk_weight_age": 0.15,
        "risk_weight_bmi": 0.15,
        "risk_weight_blood_pressure": 0.20,
        "risk_weight_blood_sugar": 0.20,
        "risk_weight_cholesterol": 0.15,
        "risk_weight_family_history": 0.10,
        "risk_weight_smoking": 0.05,
        "trend_period_short": 7,
        "trend_period_medium": 30,
        "trend_period_long": 90,
        "anomaly_threshold_mild": 1.5,
        "anomaly_threshold_moderate": 2.0,
        "anomaly_threshold_severe": 3.0,
        "other_config": "{}",
        "description": "系统默认配置"
    }

    if config_type == "general":
        # 只返回常规配置
        keys_to_keep = [
            "config_name", "config_type", "is_default",
            "blood_pressure_systolic_min", "blood_pressure_systolic_max",
            "blood_pressure_diastolic_min", "blood_pressure_diastolic_max",
            "blood_sugar_fasting_min", "blood_sugar_fasting_max",
            "bmi_min", "bmi_max", "heart_rate_min", "heart_rate_max",
            "cholesterol_max", "description"
        ]
        return {k: v for k, v in system_default.items() if k in keys_to_keep}
    elif config_type == "risk":
        keys_to_keep = [
            "config_name", "config_type", "is_default",
            "risk_weight_age", "risk_weight_bmi", "risk_weight_blood_pressure",
            "risk_weight_blood_sugar", "risk_weight_cholesterol",
            "risk_weight_family_history", "risk_weight_smoking",
            "description"
        ]
        return {k: v for k, v in system_default.items() if k in keys_to_keep}
    elif config_type == "trend":
        keys_to_keep = [
            "config_name", "config_type", "is_default",
            "trend_period_short", "trend_period_medium", "trend_period_long",
            "description"
        ]
        return {k: v for k, v in system_default.items() if k in keys_to_keep}
    elif config_type == "anomaly":
        keys_to_keep = [
            "config_name", "config_type", "is_default",
            "anomaly_threshold_mild", "anomaly_threshold_moderate",
            "anomaly_threshold_severe", "description"
        ]
        return {k: v for k, v in system_default.items() if k in keys_to_keep}
    else:
        return system_default


def analysis_config_test(request):
    """测试接口"""
    msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

    test_data = {
        "module": "医生分析配置管理",
        "version": "1.0",
        "available_functions": [
            "analysis_config_save - 保存配置",
            "analysis_config_list - 获取配置列表",
            "analysis_config_detail - 获取配置详情",
            "analysis_config_delete - 删除配置",
            "analysis_config_set_default - 设置默认配置",
            "analysis_config_get_default - 获取默认配置"
        ],
        "status": "运行正常",
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    msg['data'] = test_data
    return JsonResponse(msg, encoder=CustomJsonEncoder)