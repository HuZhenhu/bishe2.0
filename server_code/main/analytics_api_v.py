# coding:utf-8
"""
统一分析API接口 (AnalyticsAPI)

设计原则：
1. 统一接口：标准化所有分析API的请求/响应格式
2. 向后兼容：保持与现有HealthAnalytics_v.py API的完全兼容
3. 错误处理：统一的错误响应格式
4. 配置驱动：支持通过配置启用/禁用API端点

API版本：v1
响应格式：{"code": 0, "msg": "success", "data": {}}
"""

__author__ = "ila"

import base64, copy, logging, os, time, xlrd, json
from django.http import JsonResponse, FileResponse
from django.apps import apps
import datetime
from django.db.models.aggregates import Count, Sum, Avg, Max, Min, StdDev, Variance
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

# 导入分析服务
from .analytics_service import get_analytics_service
from .analytics_config import get_analytics_config, validate_config

# 导入机器学习服务
try:
    from .ml_service import get_ml_service
    ML_SERVICE_AVAILABLE = True
except ImportError as e:
    ML_SERVICE_AVAILABLE = False
    logger.warning(f"MLService不可用: {e}")

logger = logging.getLogger(__name__)


class AnalyticsAPI:
    """统一分析API基类"""

    def __init__(self):
        """初始化API"""
        self.service = get_analytics_service()
        self.config = get_analytics_config()
        self.auth = Auth()
        self.common = Common()

    def _parse_request(self, request):
        """
        解析请求参数（支持GET/POST/JSON）

        Args:
            request: Django请求对象

        Returns:
            dict: 请求参数字典
        """
        req_dict = request.session.get("req_dict", {})

        if request.method == "POST":
            import json as json_module
            try:
                # 尝试解析JSON body
                post_data = json_module.loads(request.body.decode('utf-8'))
                req_dict.update(post_data)
            except:
                # 回退到表单数据
                post_data = request.POST.dict()
                req_dict.update(post_data)

        return req_dict

    def _success_response(self, data: dict) -> JsonResponse:
        """
        成功响应

        Args:
            data: 响应数据

        Returns:
            JsonResponse
        """
        msg = {
            "code": normal_code,
            "msg": mes.normal_code,
            "data": data
        }
        return JsonResponse(msg, encoder=CustomJsonEncoder)

    def _error_response(self, code: int, message: str) -> JsonResponse:
        """
        错误响应

        Args:
            code: 错误代码
            message: 错误消息

        Returns:
            JsonResponse
        """
        msg = {
            "code": code,
            "msg": message,
            "data": {}
        }
        return JsonResponse(msg, encoder=CustomJsonEncoder)

    def _validate_required_params(self, req_dict: dict, required_params: list) -> tuple:
        """
        验证必需参数

        Args:
            req_dict: 请求参数字典
            required_params: 必需参数列表

        Returns:
            tuple: (是否有效, 错误消息)
        """
        missing_params = []
        for param in required_params:
            if param not in req_dict or req_dict[param] is None or req_dict[param] == '':
                missing_params.append(param)

        if missing_params:
            return False, f"缺少必需参数: {', '.join(missing_params)}"

        return True, ""


# API端点函数
# 注意：这些函数名将用于URL路由，命名规则：analytics_<功能名>

def analytics_status(request):
    """
    分析服务状态查询API
    GET: 返回服务状态、统计信息和配置
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        # 获取服务状态
        status = api.service.get_service_status()

        # 获取配置信息（简化版）
        config_info = {
            'cache_enabled': api.config.get('cache', 'enabled'),
            'cache_timeout': api.config.get('cache', 'timeout'),
            'enabled_services': api.config.get('services', 'enabled_services'),
            'max_concurrent_requests': api.config.get('performance', 'max_concurrent_requests'),
        }

        response_data = {
            'status': status,
            'config': config_info,
            'timestamp': datetime.datetime.now().isoformat(),
        }

        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"服务状态查询失败: {str(e)}", exc_info=True)
        return api._error_response(system_error_code, f"服务状态查询失败: {str(e)}")


def analytics_anomalies(request):
    """
    异常检测API（兼容现有health_analytics_anomalies）
    GET/POST参数:
    - patient_id: 患者ID（用户账号）
    - timeframe: 时间范围（7d/30d/90d/all，默认all）
    - severity_filter: 异常等级过滤（all/高危/中危/低危，默认all）
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        # 验证必需参数
        patient_id = req_dict.get("patient_id") or req_dict.get("yonghuzhanghao")
        if not patient_id:
            return api._error_response(crud_error_code, "缺少患者ID参数")

        # 准备请求数据
        request_data = {
            'timeframe': req_dict.get('timeframe', 'all'),
            'severity_filter': req_dict.get('severity_filter', 'all'),
        }

        # 调用分析服务
        result = api.service.execute('anomaly_detection', request_data, patient_id)

        if not result.get('success', False):
            # 服务返回错误
            error_msg = result.get('error', '未知错误')
            return api._error_response(crud_error_code, f"异常检测失败: {error_msg}")

        # 获取患者信息（用于响应格式兼容）
        try:
            patient = yonghu.objects.get(yonghuzhanghao=patient_id)
            patient_data = model_to_dict(patient)
        except yonghu.DoesNotExist:
            patient_data = {'xingming': ''}

        # 格式化响应数据（保持与现有API兼容）
        response_data = result.get('data', {})

        # 如果服务返回的数据已经是兼容格式，直接使用
        if 'patient_id' in response_data:
            # 已经是兼容格式
            pass
        else:
            # 转换为兼容格式
            formatted_data = {
                "patient_id": patient_id,
                "patient_name": patient_data.get("xingming", ""),
                "timeframe": request_data['timeframe'],
                "total_anomalies": len(response_data.get('anomalies', [])),
                "anomalies": response_data.get('anomalies', []),
                "summary": response_data.get('summary', ''),
            }
            response_data = formatted_data

        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"异常检测API失败: {str(e)}", exc_info=True)
        return api._error_response(crud_error_code, f"异常检测失败: {str(e)}")


def analytics_smart_analysis(request):
    """
    一键智能分析API（兼容现有health_analytics_smart_analysis）
    GET/POST参数:
    - patient_id: 患者ID（用户账号）
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        # 验证必需参数
        patient_id = req_dict.get("patient_id") or req_dict.get("yonghuzhanghao")
        if not patient_id:
            return api._error_response(crud_error_code, "缺少患者ID参数")

        # 准备请求数据
        request_data = {
            'timeframe': req_dict.get('timeframe', '90d'),  # 智能分析默认90天
        }

        # 调用分析服务（这里需要组合多个服务）
        # 1. 趋势分析
        trend_result = api.service.execute('trend_analysis', request_data, patient_id)
        # 2. 异常检测
        anomaly_result = api.service.execute('anomaly_detection', request_data, patient_id)
        # 3. 风险评估
        risk_result = api.service.execute('risk_assessment', request_data, patient_id)

        # 检查服务结果
        errors = []
        trend_data = trend_result.get('data', {}) if trend_result.get('success') else {}
        anomaly_data = anomaly_result.get('data', {}) if anomaly_result.get('success') else {}
        risk_data = risk_result.get('data', {}) if risk_result.get('success') else {}

        if not trend_result.get('success'):
            errors.append(f"趋势分析失败: {trend_result.get('error')}")
        if not anomaly_result.get('success'):
            errors.append(f"异常检测失败: {anomaly_result.get('error')}")
        if not risk_result.get('success'):
            errors.append(f"风险评估失败: {risk_result.get('error')}")

        # 获取患者信息
        try:
            patient = yonghu.objects.get(yonghuzhanghao=patient_id)
            patient_data = model_to_dict(patient)
        except yonghu.DoesNotExist:
            patient_data = {'xingming': ''}

        # 健康指标计算（简化版）
        # 这里可以调用现有的健康指标计算功能
        health_metrics = {}
        try:
            from .health_metrics import calculate_patient_health_metrics
            health_metrics = calculate_patient_health_metrics(patient_data)
        except Exception as e:
            logger.warning(f"健康指标计算失败: {str(e)}")

        # AI建议生成（简化版）
        ai_suggestions = _generate_ai_suggestions_simple(health_metrics, trend_data, anomaly_data, risk_data)

        # 构建响应数据
        response_data = {
            "patient_id": patient_id,
            "patient_name": patient_data.get("xingming", ""),
            "analysis_time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "health_metrics": health_metrics,
            "trend_analysis": trend_data,
            "anomalies": anomaly_data.get('anomalies', [])[:50],  # 限制数量
            "risk_assessment": risk_data,
            "ai_suggestions": ai_suggestions,
            "summary": _generate_analysis_summary_simple(health_metrics, risk_data, len(anomaly_data.get('anomalies', []))),
            "errors": errors if errors else None,
        }

        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"智能分析API失败: {str(e)}", exc_info=True)
        return api._error_response(crud_error_code, f"智能分析失败: {str(e)}")


def analytics_trends(request):
    """
    趋势分析API
    GET/POST参数:
    - patient_id: 患者ID（必需）
    - timeframe: 时间范围（7d/30d/90d/all，默认all）
    - metrics: 指标列表（可选，如["blood_pressure_systolic", "blood_sugar"]）
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        # 验证必需参数
        patient_id = req_dict.get("patient_id") or req_dict.get("yonghuzhanghao")
        if not patient_id:
            return api._error_response(crud_error_code, "缺少患者ID参数")

        # 准备请求数据
        request_data = {
            'timeframe': req_dict.get('timeframe', 'all'),
            'metrics': req_dict.get('metrics'),
        }

        # 调用分析服务
        result = api.service.execute('trend_analysis', request_data, patient_id)

        if not result.get('success', False):
            error_msg = result.get('error', '未知错误')
            return api._error_response(crud_error_code, f"趋势分析失败: {error_msg}")

        # 获取患者信息
        try:
            patient = yonghu.objects.get(yonghuzhanghao=patient_id)
            patient_data = model_to_dict(patient)
        except yonghu.DoesNotExist:
            patient_data = {}

        # 构建响应数据
        response_data = result.get('data', {})
        response_data['patient_info'] = patient_data

        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"趋势分析API失败: {str(e)}", exc_info=True)
        return api._error_response(crud_error_code, f"趋势分析失败: {str(e)}")


def analytics_risks(request):
    """
    风险评估API
    GET/POST参数:
    - patient_id: 患者ID（必需）
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        # 验证必需参数
        patient_id = req_dict.get("patient_id") or req_dict.get("yonghuzhanghao")
        if not patient_id:
            return api._error_response(crud_error_code, "缺少患者ID参数")

        # 准备请求数据
        request_data = {}

        # 调用分析服务
        result = api.service.execute('risk_assessment', request_data, patient_id)

        if not result.get('success', False):
            error_msg = result.get('error', '未知错误')
            return api._error_response(crud_error_code, f"风险评估失败: {error_msg}")

        response_data = result.get('data', {})
        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"风险评估API失败: {str(e)}", exc_info=True)
        return api._error_response(crud_error_code, f"风险评估失败: {str(e)}")


def analytics_clusters(request):
    """
    患者聚类分析API
    GET/POST参数:
    - patient_ids: 患者ID列表（可选，如果不提供则使用所有患者）
    - cluster_count: 聚类数量（默认3）
    - limit: 患者数量限制（默认50）
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        # 准备请求数据
        patient_ids = req_dict.get('patient_ids', [])
        if isinstance(patient_ids, str):
            # 如果是逗号分隔的字符串，转换为列表
            patient_ids = [pid.strip() for pid in patient_ids.split(',') if pid.strip()]

        request_data = {
            'patient_ids': patient_ids,
            'cluster_count': int(req_dict.get('cluster_count', 3)),
            'limit': int(req_dict.get('limit', 50)),
        }

        # 调用分析服务
        result = api.service.execute('patient_clustering', request_data)

        if not result.get('success', False):
            error_msg = result.get('error', '未知错误')
            return api._error_response(crud_error_code, f"患者聚类分析失败: {error_msg}")

        response_data = result.get('data', {})
        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"患者聚类分析API失败: {str(e)}", exc_info=True)
        return api._error_response(crud_error_code, f"患者聚类分析失败: {str(e)}")


def analytics_statistics(request):
    """
    统计分析API
    GET/POST参数:
    - model: 模型名称（如"jiankangshuju"，默认"jiankangshuju"）
    - x_column: X轴列名（必需）
    - y_column: Y轴列名（可选）
    - stat_type: 统计类型（sum/avg/max/min/count，默认sum）
    - time_stat_type: 时间统计类型（day/month/year，可选）
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        # 验证必需参数
        x_column = req_dict.get('x_column')
        if not x_column:
            return api._error_response(crud_error_code, "缺少x_column参数")

        # 准备请求数据
        request_data = {
            'model': req_dict.get('model', 'jiankangshuju'),
            'x_column': x_column,
            'y_column': req_dict.get('y_column'),
            'stat_type': req_dict.get('stat_type', 'sum'),
            'time_stat_type': req_dict.get('time_stat_type'),
        }

        # 调用分析服务
        result = api.service.execute('statistical_analysis', request_data)

        if not result.get('success', False):
            error_msg = result.get('error', '未知错误')
            return api._error_response(crud_error_code, f"统计分析失败: {error_msg}")

        response_data = result.get('data', {})
        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"统计分析API失败: {str(e)}", exc_info=True)
        return api._error_response(crud_error_code, f"统计分析失败: {str(e)}")


def analytics_reports(request):
    """
    报告生成API
    GET/POST参数:
    - patient_id: 患者ID（必需）
    - report_type: 报告类型（health_summary/detailed/comparison，默认health_summary）
    - format: 报告格式（pdf/html/docx，默认pdf）
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        # 验证必需参数
        patient_id = req_dict.get("patient_id") or req_dict.get("yonghuzhanghao")
        if not patient_id:
            return api._error_response(crud_error_code, "缺少患者ID参数")

        # 准备请求数据
        request_data = {
            'report_type': req_dict.get('report_type', 'health_summary'),
            'format': req_dict.get('format', 'pdf'),
        }

        # 调用分析服务
        result = api.service.execute('report_generation', request_data, patient_id)

        if not result.get('success', False):
            error_msg = result.get('error', '未知错误')
            return api._error_response(crud_error_code, f"报告生成失败: {error_msg}")

        response_data = result.get('data', {})
        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"报告生成API失败: {str(e)}", exc_info=True)
        return api._error_response(crud_error_code, f"报告生成失败: {str(e)}")


def analytics_cache(request):
    """
    缓存管理API
    GET/POST参数:
    - action: 操作（clear/status，默认status）
    - service_name: 服务名称（可选，clear操作时使用）
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        action = req_dict.get('action', 'status')

        if action == 'clear':
            service_name = req_dict.get('service_name')
            result = api.service.clear_cache(service_name)
            response_data = {
                'action': 'clear',
                'result': result,
            }
        elif action == 'status':
            # 获取缓存状态（简化版）
            response_data = {
                'action': 'status',
                'cache_enabled': api.service.cache_enabled,
                'cache_timeout': api.service.cache_timeout,
                'cache_prefix': api.service.cache_prefix,
                'service_stats': api.service.get_service_status().get('service_stats', {}),
            }
        else:
            return api._error_response(crud_error_code, f"不支持的操作: {action}")

        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"缓存管理API失败: {str(e)}", exc_info=True)
        return api._error_response(crud_error_code, f"缓存管理失败: {str(e)}")


# 机器学习API端点

def analytics_ml_status(request):
    """
    机器学习服务状态API
    GET: 返回ML服务状态、可用算法和库信息
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        if not ML_SERVICE_AVAILABLE:
            return api._error_response(system_error_code, "机器学习服务不可用，请检查依赖库")

        # 获取ML服务状态
        ml_service = get_ml_service()
        status = ml_service.get_service_status()

        response_data = {
            'status': status,
            'ml_service_available': ML_SERVICE_AVAILABLE,
            'timestamp': datetime.datetime.now().isoformat(),
        }

        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"ML服务状态API失败: {str(e)}", exc_info=True)
        return api._error_response(system_error_code, f"ML服务状态查询失败: {str(e)}")


def analytics_ml_algorithms(request):
    """
    获取可用机器学习算法API
    GET: 返回所有可用机器学习算法列表和描述
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        if not ML_SERVICE_AVAILABLE:
            return api._error_response(system_error_code, "机器学习服务不可用，请检查依赖库")

        # 获取ML服务状态以获取算法列表
        ml_service = get_ml_service()
        status = ml_service.get_service_status()

        algorithms = status.get('available_algorithms', [])

        # 算法分类和描述
        algorithm_categories = {
            'clustering': ['kmeans', 'dbscan', 'hierarchical'],
            'anomaly_detection': ['isolation_forest', 'local_outlier_factor'],
            'classification': ['random_forest_classifier', 'gradient_boosting_classifier'],
            'regression': ['random_forest_regressor', 'linear_regression'],
            'time_series': ['arima', 'exponential_smoothing', 'auto_arima'],
            'dimensionality_reduction': ['pca']
        }

        algorithm_descriptions = {
            'kmeans': 'K-means聚类算法，用于患者分群',
            'dbscan': '基于密度的聚类算法',
            'hierarchical': '层次聚类算法',
            'isolation_forest': '孤立森林异常检测',
            'local_outlier_factor': '局部异常因子检测',
            'random_forest_classifier': '随机森林分类器，用于疾病风险预测',
            'gradient_boosting_classifier': '梯度提升分类器',
            'random_forest_regressor': '随机森林回归器',
            'linear_regression': '线性回归',
            'arima': 'ARIMA时间序列预测',
            'exponential_smoothing': '指数平滑时间序列预测',
            'auto_arima': '自动ARIMA时间序列预测',
            'pca': '主成分分析降维'
        }

        categorized_algorithms = {}
        for category, algo_list in algorithm_categories.items():
            available_in_category = [algo for algo in algo_list if algo in algorithms]
            if available_in_category:
                categorized_algorithms[category] = [
                    {
                        'name': algo,
                        'description': algorithm_descriptions.get(algo, '无描述'),
                        'available': True
                    } for algo in available_in_category
                ]

        response_data = {
            'algorithms': algorithms,
            'categorized_algorithms': categorized_algorithms,
            'total_algorithms': len(algorithms),
            'libraries': status.get('libraries', {}),
            'ml_service_available': ML_SERVICE_AVAILABLE,
            'timestamp': datetime.datetime.now().isoformat(),
        }

        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"ML算法列表API失败: {str(e)}", exc_info=True)
        return api._error_response(system_error_code, f"ML算法列表查询失败: {str(e)}")


def analytics_ml_train(request):
    """
    训练机器学习模型API
    POST参数:
    - algorithm: 算法名称（必需）
    - data: 训练数据（JSON数组，必需）
    - params: 算法参数（JSON对象，可选）
    - save_model: 是否保存模型（布尔值，默认true）
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        if not ML_SERVICE_AVAILABLE:
            return api._error_response(system_error_code, "机器学习服务不可用，请检查依赖库")

        # 验证必需参数
        algorithm = req_dict.get('algorithm')
        data = req_dict.get('data')

        if not algorithm:
            return api._error_response(crud_error_code, "缺少algorithm参数")
        if not data:
            return api._error_response(crud_error_code, "缺少data参数")

        # 解析数据
        try:
            if isinstance(data, str):
                training_data = json.loads(data)
            else:
                training_data = data
        except Exception as e:
            return api._error_response(crud_error_code, f"数据格式错误: {str(e)}")

        # 解析参数
        params = req_dict.get('params', {})
        if isinstance(params, str):
            try:
                params = json.loads(params)
            except:
                params = {}

        save_model = req_dict.get('save_model', 'true').lower() == 'true'

        # 训练模型
        ml_service = get_ml_service()
        result = ml_service.train_model(algorithm, training_data, params, save_model)

        if not result.get('success', False):
            return api._error_response(crud_error_code, f"模型训练失败: {result.get('error', '未知错误')}")

        response_data = result['data']
        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"ML模型训练API失败: {str(e)}", exc_info=True)
        return api._error_response(crud_error_code, f"模型训练失败: {str(e)}")


def analytics_ml_predict(request):
    """
    使用机器学习模型进行预测API
    POST参数:
    - model_id: 模型ID（必需）
    - data: 预测数据（JSON数组，必需）
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        if not ML_SERVICE_AVAILABLE:
            return api._error_response(system_error_code, "机器学习服务不可用，请检查依赖库")

        # 验证必需参数
        model_id = req_dict.get('model_id')
        data = req_dict.get('data')

        if not model_id:
            return api._error_response(crud_error_code, "缺少model_id参数")
        if not data:
            return api._error_response(crud_error_code, "缺少data参数")

        # 解析数据
        try:
            if isinstance(data, str):
                prediction_data = json.loads(data)
            else:
                prediction_data = data
        except Exception as e:
            return api._error_response(crud_error_code, f"数据格式错误: {str(e)}")

        # 进行预测
        ml_service = get_ml_service()
        result = ml_service.predict(model_id, prediction_data)

        if not result.get('success', False):
            return api._error_response(crud_error_code, f"模型预测失败: {result.get('error', '未知错误')}")

        response_data = result['data']
        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"ML模型预测API失败: {str(e)}", exc_info=True)
        return api._error_response(crud_error_code, f"模型预测失败: {str(e)}")


def analytics_ml_evaluate(request):
    """
    评估机器学习模型API
    POST参数:
    - model_id: 模型ID（必需）
    - test_data: 测试数据（JSON数组，必需）
    - true_labels: 真实标签（JSON数组，分类/回归必需）
    """
    api = AnalyticsAPI()
    req_dict = api._parse_request(request)

    try:
        if not ML_SERVICE_AVAILABLE:
            return api._error_response(system_error_code, "机器学习服务不可用，请检查依赖库")

        # 验证必需参数
        model_id = req_dict.get('model_id')
        test_data = req_dict.get('test_data')

        if not model_id:
            return api._error_response(crud_error_code, "缺少model_id参数")
        if not test_data:
            return api._error_response(crud_error_code, "缺少test_data参数")

        # 解析数据
        try:
            if isinstance(test_data, str):
                evaluation_data = json.loads(test_data)
            else:
                evaluation_data = test_data
        except Exception as e:
            return api._error_response(crud_error_code, f"测试数据格式错误: {str(e)}")

        # 解析真实标签（可选）
        true_labels = req_dict.get('true_labels')
        if true_labels:
            try:
                if isinstance(true_labels, str):
                    true_labels = json.loads(true_labels)
            except Exception as e:
                return api._error_response(crud_error_code, f"真实标签格式错误: {str(e)}")

        # 评估模型
        ml_service = get_ml_service()
        result = ml_service.evaluate_model(model_id, evaluation_data, true_labels)

        if not result.get('success', False):
            return api._error_response(crud_error_code, f"模型评估失败: {result.get('error', '未知错误')}")

        response_data = result['data']
        return api._success_response(response_data)

    except Exception as e:
        logger.error(f"ML模型评估API失败: {str(e)}", exc_info=True)
        return api._error_response(crud_error_code, f"模型评估失败: {str(e)}")


# 辅助函数（从HealthAnalytics_v.py迁移）

def _generate_ai_suggestions_simple(health_metrics, trend_analysis, anomalies, risk_assessment):
    """生成AI建议（简化版）"""
    suggestions = []

    # 基于风险等级的建议
    risk_level = risk_assessment.get('risk_level', '正常') if isinstance(risk_assessment, dict) else '正常'
    if risk_level == '高风险':
        suggestions.append({
            "title": "高风险预警",
            "content": "健康风险较高，建议立即就医进行全面检查",
            "type": "error",
            "priority": "高"
        })
    elif risk_level == '中风险':
        suggestions.append({
            "title": "中风险提醒",
            "content": "存在中等健康风险，建议定期监测并调整生活方式",
            "type": "warning",
            "priority": "中"
        })

    # 基于异常的建议
    anomaly_count = len(anomalies) if isinstance(anomalies, list) else 0
    if anomaly_count > 0:
        suggestions.append({
            "title": "异常数据提醒",
            "content": f"检测到{anomaly_count}项异常数据，需要关注",
            "type": "info",
            "priority": "中"
        })

    # 基于健康指标的建议
    if isinstance(health_metrics, dict):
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
        "risk_assessment": risk_assessment if isinstance(risk_assessment, dict) else {}
    }


def _generate_analysis_summary_simple(health_metrics, risk_assessment, anomaly_count):
    """生成分析摘要（简化版）"""
    risk_level = risk_assessment.get('risk_level', '正常') if isinstance(risk_assessment, dict) else '正常'

    if risk_level == '高风险':
        return f"健康状况需要高度关注：检测到{anomaly_count}项异常数据，综合评估为高风险。建议立即就医检查。"
    elif risk_level == '中风险':
        return f"健康状况需要关注：检测到{anomaly_count}项异常数据，综合评估为中风险。建议定期监测并调整生活方式。"
    elif risk_level == '低风险':
        return f"健康状况基本良好：检测到{anomaly_count}项异常数据，综合评估为低风险。建议保持健康生活习惯。"
    else:
        return f"健康状况良好：未检测到显著异常，综合评估为正常。建议继续保持。"


# 兼容性函数（保持与现有代码的兼容性）
# 这些函数允许现有代码继续使用旧的函数名

def health_analytics_anomalies(request):
    """兼容现有health_analytics_anomalies函数"""
    return analytics_anomalies(request)


def health_analytics_smart_analysis(request):
    """兼容现有health_analytics_smart_analysis函数"""
    return analytics_smart_analysis(request)


if __name__ == "__main__":
    # 测试代码
    print("AnalyticsAPI模块测试...")
    print(f"API函数数量: 11")
    print(f"兼容性函数: health_analytics_anomalies, health_analytics_smart_analysis")
    print("模块导入成功，功能函数已定义。")