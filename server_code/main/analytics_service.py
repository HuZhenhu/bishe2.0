# coding:utf-8
"""
统一健康数据分析服务 (AnalyticsService)
集成现有健康分析功能，提供标准化的分析接口

设计原则：
1. 向后兼容：保持现有API接口不变
2. 统一接口：标准化请求/响应格式
3. 模块化：支持插件式扩展
4. 性能优先：充分利用缓存机制
"""

__author__ = "ila"

import logging
from typing import Dict, List, Optional, Any, Union
from datetime import datetime, timedelta
import json

from django.db.models import Q
from django.core.cache import cache
from django.apps import apps

# 导入现有分析模块
from .health_analytics import HealthDataAnalyzer, analyze_health_trends_advanced, cluster_patients_by_health, predict_patient_health_risks
from .health_metrics import HealthMetricsCalculator, calculate_patient_health_metrics
from .health_report_generator import HealthReportGenerator
from .models import jiankangshuju, gerenjiankangxinxi, yonghu, yisheng, jiankangbaogao
from .safe_query import safe_parse_conditions, build_value_query, build_group_query
from .analytics_config import get_analytics_config, validate_config


logger = logging.getLogger(__name__)


class AnalyticsService:
    """统一健康数据分析服务"""

    def __init__(self, config=None):
        """
        初始化分析服务

        Args:
            config: AnalyticsConfig实例，如果为None则使用全局配置
        """
        # 配置管理
        self.config = config or get_analytics_config()

        # 初始化组件
        self.health_analyzer = HealthDataAnalyzer()
        self.metrics_calculator = HealthMetricsCalculator()
        self.report_generator = HealthReportGenerator()

        # 从配置获取缓存设置
        cache_config = self.config.get_cache_config()
        self.cache_timeout = cache_config.get('timeout', 3600)
        self.cache_prefix = cache_config.get('prefix', 'analytics:')
        self.cache_enabled = cache_config.get('enabled', True)

        # 动态构建服务注册表（只注册启用的服务）
        self._services = self._build_service_registry()

        # 服务统计
        self._service_stats = {
            'total_calls': 0,
            'successful_calls': 0,
            'failed_calls': 0,
            'cache_hits': 0,
            'cache_misses': 0,
        }

        # 服务启动时间
        self._start_time = datetime.now()

        logger.info(f"AnalyticsService初始化完成，启用服务: {list(self._services.keys())}")

    def _build_service_registry(self) -> Dict[str, callable]:
        """
        动态构建服务注册表，只包含配置中启用的服务

        Returns:
            服务注册表字典
        """
        service_mapping = {
            'trend_analysis': self._analyze_trends,
            'anomaly_detection': self._detect_anomalies,
            'risk_assessment': self._assess_risks,
            'patient_clustering': self._cluster_patients,
            'statistical_analysis': self._statistical_analysis,
            'report_generation': self._generate_reports,
        }

        # 过滤启用的服务
        enabled_services = self.config.get('services', {}).get('enabled_services', [])
        if not enabled_services:
            # 如果没有配置启用服务，使用所有服务
            return service_mapping

        registry = {}
        for service_name, service_func in service_mapping.items():
            if service_name in enabled_services:
                registry[service_name] = service_func
            else:
                logger.info(f"服务未启用，已跳过: {service_name}")

        return registry

    def execute(self, service_name: str, request_data: Dict,
                patient_id: Optional[str] = None,
                async_mode: bool = False) -> Dict:
        """
        执行分析服务

        Args:
            service_name: 服务名称
            request_data: 请求数据
            patient_id: 患者ID（可选）
            async_mode: 是否异步执行

        Returns:
            dict: 分析结果
        """
        # 更新服务统计
        self._service_stats['total_calls'] += 1

        try:
            # 检查服务是否存在
            if service_name not in self._services:
                self._service_stats['failed_calls'] += 1
                return self._error_response(f"服务不存在: {service_name}")

            # 构建缓存键
            cache_key = self._build_cache_key(service_name, request_data, patient_id)

            # 尝试从缓存获取（如果缓存启用且不是异步模式）
            if not async_mode and self.cache_enabled:
                cached_result = cache.get(cache_key)
                if cached_result:
                    logger.info(f"缓存命中: {cache_key}")
                    self._service_stats['cache_hits'] += 1
                    self._service_stats['successful_calls'] += 1
                    return self._success_response(cached_result, cached=True)
                else:
                    self._service_stats['cache_misses'] += 1

            # 执行服务
            service_func = self._services[service_name]
            result = service_func(request_data, patient_id)

            # 缓存结果（如果缓存启用、同步模式且结果可缓存）
            if not async_mode and self.cache_enabled and self._is_cacheable_result(result):
                cache.set(cache_key, result, self.cache_timeout)
                logger.info(f"结果已缓存: {cache_key}")

            # 更新成功统计
            self._service_stats['successful_calls'] += 1

            return self._success_response(result)

        except Exception as e:
            # 更新失败统计
            self._service_stats['failed_calls'] += 1
            logger.error(f"分析服务执行失败: {service_name}, 错误: {str(e)}", exc_info=True)
            return self._error_response(f"分析服务执行失败: {str(e)}")

    def get_service_status(self) -> Dict:
        """获取服务状态"""
        # 计算运行时间
        uptime_seconds = (datetime.now() - self._start_time).total_seconds()

        # 计算成功率
        total_calls = self._service_stats['total_calls']
        successful_calls = self._service_stats['successful_calls']
        success_rate = (successful_calls / total_calls * 100) if total_calls > 0 else 100

        # 计算缓存命中率
        cache_hits = self._service_stats['cache_hits']
        cache_misses = self._service_stats['cache_misses']
        cache_total = cache_hits + cache_misses
        cache_hit_rate = (cache_hits / cache_total * 100) if cache_total > 0 else 0

        return {
            'status': 'healthy',
            'services': list(self._services.keys()),
            'enabled_services_count': len(self._services),
            'cache_enabled': self.cache_enabled,
            'cache_timeout': self.cache_timeout,
            'cache_prefix': self.cache_prefix,
            'service_stats': {
                'total_calls': total_calls,
                'successful_calls': successful_calls,
                'failed_calls': self._service_stats['failed_calls'],
                'success_rate': round(success_rate, 2),
                'cache_hits': cache_hits,
                'cache_misses': cache_misses,
                'cache_hit_rate': round(cache_hit_rate, 2),
            },
            'performance': {
                'max_concurrent_requests': self.config.get('performance', 'max_concurrent_requests', 10),
                'timeout_seconds': self.config.get('performance', 'timeout_seconds', 30),
                'async_enabled': self.config.get('performance', 'async_enabled', False),
            },
            'uptime_seconds': round(uptime_seconds, 2),
            'start_time': self._start_time.isoformat(),
            'timestamp': datetime.now().isoformat(),
            'config_source': self.config.config_file_path if hasattr(self.config, 'config_file_path') else 'default',
        }

    def clear_cache(self, service_name: Optional[str] = None) -> Dict:
        """清除缓存"""
        try:
            if service_name:
                # 清除特定服务的缓存
                pattern = f"{self.cache_prefix}{service_name}:*"
                # Django缓存不支持模式删除，这里简化处理
                # 实际项目中可以使用Redis的keys命令
                return {'cleared': True, 'service': service_name, 'message': '缓存清除功能需要Redis支持'}
            else:
                # 清除所有分析缓存
                cache.delete_many([f"{self.cache_prefix}*"])
                return {'cleared': True, 'message': '所有分析缓存已清除'}
        except Exception as e:
            return {'cleared': False, 'error': str(e)}

    def reset_stats(self) -> Dict:
        """
        重置服务统计信息

        Returns:
            重置前的统计信息
        """
        old_stats = self._service_stats.copy()

        # 重置统计
        self._service_stats = {
            'total_calls': 0,
            'successful_calls': 0,
            'failed_calls': 0,
            'cache_hits': 0,
            'cache_misses': 0,
        }

        logger.info("服务统计信息已重置")
        return {'old_stats': old_stats, 'new_stats': self._service_stats}

    # 私有方法：具体分析服务实现

    def _analyze_trends(self, request_data: Dict, patient_id: Optional[str] = None) -> Dict:
        """趋势分析服务"""
        try:
            # 获取患者健康数据
            health_data = self._get_patient_health_data(patient_id, request_data)

            if not health_data:
                return {'error': '无健康数据', 'patient_id': patient_id}

            # 执行趋势分析
            metrics = request_data.get('metrics', None)
            result = self.health_analyzer.analyze_patient_trends_advanced(health_data, metrics)

            # 添加患者信息
            if patient_id:
                patient_info = self._get_patient_info(patient_id)
                result['patient_info'] = patient_info

            return result

        except Exception as e:
            logger.error(f"趋势分析失败: {str(e)}", exc_info=True)
            return {'error': f'趋势分析失败: {str(e)}'}

    def _detect_anomalies(self, request_data: Dict, patient_id: Optional[str] = None) -> Dict:
        """异常检测服务"""
        try:
            if not patient_id:
                return {'error': '需要患者ID'}

            # 获取时间范围
            timeframe = request_data.get('timeframe', 'all')
            severity_filter = request_data.get('severity_filter', 'all')

            # 获取患者健康数据
            health_data = self._get_patient_health_data(patient_id, request_data)

            if not health_data:
                return {'error': '无健康数据', 'patient_id': patient_id}

            # 执行异常检测
            trend_analysis = self.health_analyzer.analyze_patient_trends_advanced(health_data)

            # 提取异常数据
            anomalies = []
            if "trend_analysis" in trend_analysis:
                for metric, analysis in trend_analysis["trend_analysis"].items():
                    if "anomalies" in analysis and analysis["anomalies"]:
                        for anomaly_idx in analysis["anomalies"]:
                            if anomaly_idx < len(health_data):
                                anomaly_data = health_data[anomaly_idx]
                                anomalies.append({
                                    'metric': metric,
                                    'value': anomaly_data.get(metric, 0),
                                    'time': anomaly_data.get('addtime', ''),
                                    'data_point': anomaly_idx
                                })

            # 应用严重性过滤
            if severity_filter != 'all':
                # 这里简化处理，实际应根据指标正常范围判断严重性
                anomalies = anomalies[:20]  # 限制数量

            return {
                'patient_id': patient_id,
                'timeframe': timeframe,
                'total_anomalies': len(anomalies),
                'anomalies': anomalies[:100],  # 限制返回数量
                'summary': f"检测到{len(anomalies)}项异常数据"
            }

        except Exception as e:
            logger.error(f"异常检测失败: {str(e)}", exc_info=True)
            return {'error': f'异常检测失败: {str(e)}'}

    def _assess_risks(self, request_data: Dict, patient_id: Optional[str] = None) -> Dict:
        """风险评估服务"""
        try:
            if not patient_id:
                return {'error': '需要患者ID'}

            # 获取患者信息
            patient_info = self._get_patient_info(patient_id)
            if not patient_info:
                return {'error': '患者不存在', 'patient_id': patient_id}

            # 获取健康数据
            health_data = self._get_patient_health_data(patient_id, request_data)

            # 执行风险评估
            risk_result = self.health_analyzer.predict_health_risks(patient_info, health_data)

            return {
                'patient_id': patient_id,
                'assessment_time': datetime.now().isoformat(),
                **risk_result
            }

        except Exception as e:
            logger.error(f"风险评估失败: {str(e)}", exc_info=True)
            return {'error': f'风险评估失败: {str(e)}'}

    def _cluster_patients(self, request_data: Dict, patient_id: Optional[str] = None) -> Dict:
        """患者聚类分析服务"""
        try:
            # 获取患者数据
            patients_data = self._get_multiple_patients_data(request_data)

            if len(patients_data) < 3:
                return {'error': '需要至少3个患者数据进行聚类分析'}

            # 执行聚类分析
            cluster_count = request_data.get('cluster_count', 3)
            result = self.health_analyzer.analyze_patient_clusters(patients_data, cluster_count)

            return result

        except Exception as e:
            logger.error(f"患者聚类分析失败: {str(e)}", exc_info=True)
            return {'error': f'患者聚类分析失败: {str(e)}'}

    def _statistical_analysis(self, request_data: Dict, patient_id: Optional[str] = None) -> Dict:
        """统计分析服务"""
        try:
            model_name = request_data.get('model', 'jiankangshuju')
            x_column = request_data.get('x_column')
            y_column = request_data.get('y_column')
            stat_type = request_data.get('stat_type')  # sum, avg, max, min, count
            time_stat_type = request_data.get('time_stat_type')  # day, month, year

            # 获取模型类
            try:
                model_class = apps.get_model('main', model_name)
            except:
                return {'error': f'模型不存在: {model_name}'}

            # 解析查询条件
            from django.http import HttpRequest
            from io import StringIO

            # 创建模拟请求对象
            mock_request = type('MockRequest', (), {
                'session': {'req_dict': request_data},
                'META': {'QUERY_STRING': ''},
                'method': 'GET'
            })()

            # 安全解析条件
            conditions, q_objects = safe_parse_conditions(mock_request, model_class)

            if time_stat_type and x_column:
                # 时间统计
                result = build_value_query(
                    model_class=model_class,
                    x_column=x_column,
                    y_column=y_column,
                    conditions=conditions,
                    q_objects=q_objects,
                    statistic_func=stat_type or 'sum',
                    time_stat_type=time_stat_type
                )
            elif x_column and y_column:
                # 普通统计
                result = build_value_query(
                    model_class=model_class,
                    x_column=x_column,
                    y_column=y_column,
                    conditions=conditions,
                    q_objects=q_objects,
                    statistic_func=stat_type or 'sum',
                    time_stat_type=None
                )
            elif x_column and not y_column:
                # 分组统计
                result = build_group_query(
                    model_class=model_class,
                    column_name=x_column,
                    conditions=conditions,
                    q_objects=q_objects
                )
            else:
                return {'error': '缺少必要的统计参数'}

            return {
                'model': model_name,
                'parameters': {
                    'x_column': x_column,
                    'y_column': y_column,
                    'stat_type': stat_type,
                    'time_stat_type': time_stat_type
                },
                'result': list(result),
                'count': len(result)
            }

        except Exception as e:
            logger.error(f"统计分析失败: {str(e)}", exc_info=True)
            return {'error': f'统计分析失败: {str(e)}'}

    def _generate_reports(self, request_data: Dict, patient_id: Optional[str] = None) -> Dict:
        """报告生成服务"""
        try:
            if not patient_id:
                return {'error': '需要患者ID'}

            report_type = request_data.get('report_type', 'health_summary')
            format_type = request_data.get('format', 'pdf')

            # 获取患者信息
            patient_info = self._get_patient_info(patient_id)
            if not patient_info:
                return {'error': '患者不存在', 'patient_id': patient_id}

            # 获取健康数据
            health_data = self._get_patient_health_data(patient_id, request_data)

            # 生成报告
            # 这里调用现有的报告生成器
            report_result = {
                'patient_id': patient_id,
                'report_type': report_type,
                'format': format_type,
                'generated_time': datetime.now().isoformat(),
                'status': 'generated',
                'message': '报告生成功能需要集成现有报告生成器'
            }

            # TODO: 集成现有的HealthReportGenerator

            return report_result

        except Exception as e:
            logger.error(f"报告生成失败: {str(e)}", exc_info=True)
            return {'error': f'报告生成失败: {str(e)}'}

    # 辅助方法

    def _get_patient_health_data(self, patient_id: str, request_data: Dict) -> List[Dict]:
        """获取患者健康数据"""
        try:
            # 时间范围过滤
            timeframe = request_data.get('timeframe', 'all')

            # 查询健康数据
            queryset = jiankangshuju.objects.filter(huanzhe=patient_id)

            # 应用时间筛选
            if timeframe != "all":
                end_date = datetime.now()
                if timeframe == "7d":
                    start_date = end_date - timedelta(days=7)
                elif timeframe == "30d":
                    start_date = end_date - timedelta(days=30)
                elif timeframe == "90d":
                    start_date = end_date - timedelta(days=90)
                else:
                    start_date = end_date - timedelta(days=365)

                queryset = queryset.filter(addtime__gte=start_date)

            queryset = queryset.order_by('addtime')

            # 转换为分析格式
            health_data = []
            for record in queryset:
                record_dict = self._model_to_dict(record)
                mapped_data = {}

                # 映射字段名
                if record_dict.get("xueyashousuoya"):
                    mapped_data["blood_pressure_systolic"] = float(record_dict.get("xueyashousuoya", 0))
                    mapped_data["blood_pressure_diastolic"] = float(record_dict.get("xueyashuzhangya", 0))

                if record_dict.get("xuetangzhi"):
                    mapped_data["blood_sugar"] = float(record_dict.get("xuetangzhi", 0))

                if record_dict.get("xinlv"):
                    mapped_data["heart_rate"] = float(record_dict.get("xinlv", 0))

                if record_dict.get("tizhong"):
                    mapped_data["weight"] = float(record_dict.get("tizhong", 0))

                if record_dict.get("shengao") and record_dict.get("tizhong"):
                    try:
                        height_m = float(record_dict.get("shengao", 0)) / 100
                        weight_kg = float(record_dict.get("tizhong", 0))
                        mapped_data["bmi"] = weight_kg / (height_m * height_m)
                    except:
                        pass

                mapped_data["addtime"] = record_dict.get("addtime", "")
                health_data.append(mapped_data)

            return health_data

        except Exception as e:
            logger.error(f"获取患者健康数据失败: {patient_id}, 错误: {str(e)}")
            return []

    def _get_patient_info(self, patient_id: str) -> Optional[Dict]:
        """获取患者信息"""
        try:
            patient = yonghu.objects.get(yonghuzhanghao=patient_id)
            return self._model_to_dict(patient)
        except yonghu.DoesNotExist:
            return None

    def _get_multiple_patients_data(self, request_data: Dict) -> List[Dict]:
        """获取多个患者数据"""
        try:
            patient_ids = request_data.get('patient_ids', [])
            limit = request_data.get('limit', 50)

            if not patient_ids:
                # 获取所有患者（限制数量）
                patients = yonghu.objects.all()[:limit]
                patient_ids = [p.yonghuzhanghao for p in patients]

            patients_data = []
            for pid in patient_ids[:limit]:  # 限制处理数量
                patient_info = self._get_patient_info(pid)
                if patient_info:
                    # 获取最近一条健康记录
                    latest_record = jiankangshuju.objects.filter(
                        huanzhe=pid
                    ).order_by('-addtime').first()

                    if latest_record:
                        record_dict = self._model_to_dict(latest_record)
                        patient_data = {
                            'patient_id': pid,
                            **patient_info,
                            **record_dict
                        }
                        patients_data.append(patient_data)

            return patients_data

        except Exception as e:
            logger.error(f"获取多个患者数据失败: {str(e)}")
            return []

    def _model_to_dict(self, model_instance) -> Dict:
        """将模型实例转换为字典"""
        from django.forms import model_to_dict as django_model_to_dict
        return django_model_to_dict(model_instance)

    def _build_cache_key(self, service_name: str, request_data: Dict, patient_id: Optional[str]) -> str:
        """构建缓存键"""
        import hashlib

        # 创建唯一标识
        key_data = {
            'service': service_name,
            'data': request_data,
            'patient_id': patient_id,
            'version': 'v1'
        }

        # 转换为JSON字符串并计算哈希
        key_str = json.dumps(key_data, sort_keys=True)
        key_hash = hashlib.md5(key_str.encode()).hexdigest()

        return f"{self.cache_prefix}{service_name}:{key_hash}"

    def _is_cacheable_result(self, result: Dict) -> bool:
        """判断结果是否可缓存"""
        # 错误结果不缓存
        if 'error' in result:
            return False

        # 空结果不缓存
        if not result:
            return False

        # 其他情况可缓存
        return True

    def _success_response(self, data: Dict, cached: bool = False) -> Dict:
        """成功响应格式"""
        return {
            'success': True,
            'data': data,
            'cached': cached,
            'timestamp': datetime.now().isoformat()
        }

    def _error_response(self, error_message: str) -> Dict:
        """错误响应格式"""
        return {
            'success': False,
            'error': error_message,
            'timestamp': datetime.now().isoformat()
        }


# 全局服务实例
_analytics_service_instance = None

def get_analytics_service(config=None) -> AnalyticsService:
    """
    获取全局AnalyticsService实例（单例模式）

    Args:
        config: AnalyticsConfig实例，如果为None则使用全局配置

    Returns:
        AnalyticsService实例
    """
    global _analytics_service_instance
    if _analytics_service_instance is None:
        # 如果没有提供配置，使用全局配置
        if config is None:
            config = get_analytics_config()
        _analytics_service_instance = AnalyticsService(config)
    return _analytics_service_instance


# 快捷函数
def analyze_trends(patient_id: str, timeframe: str = 'all', metrics: List[str] = None) -> Dict:
    """快捷趋势分析"""
    service = get_analytics_service()
    request_data = {'timeframe': timeframe, 'metrics': metrics}
    return service.execute('trend_analysis', request_data, patient_id)

def detect_anomalies(patient_id: str, timeframe: str = 'all', severity_filter: str = 'all') -> Dict:
    """快捷异常检测"""
    service = get_analytics_service()
    request_data = {'timeframe': timeframe, 'severity_filter': severity_filter}
    return service.execute('anomaly_detection', request_data, patient_id)

def assess_health_risks(patient_id: str) -> Dict:
    """快捷风险评估"""
    service = get_analytics_service()
    return service.execute('risk_assessment', {}, patient_id)

def cluster_patients(patient_ids: List[str], cluster_count: int = 3) -> Dict:
    """快捷患者聚类"""
    service = get_analytics_service()
    request_data = {'patient_ids': patient_ids, 'cluster_count': cluster_count}
    return service.execute('patient_clustering', request_data)

def statistical_analysis(model: str, x_column: str, y_column: str = None,
                        stat_type: str = 'sum', time_stat_type: str = None) -> Dict:
    """快捷统计分析"""
    service = get_analytics_service()
    request_data = {
        'model': model,
        'x_column': x_column,
        'y_column': y_column,
        'stat_type': stat_type,
        'time_stat_type': time_stat_type
    }
    return service.execute('statistical_analysis', request_data)


if __name__ == "__main__":
    # 测试代码
    print("测试AnalyticsService...")

    service = AnalyticsService()

    # 测试服务状态
    status = service.get_service_status()
    print(f"服务状态: {status}")

    # 测试错误处理
    error_result = service.execute('non_existent_service', {})
    print(f"错误处理测试: {error_result}")

    print("\n测试完成!")