# coding:utf-8
"""
统一分析服务配置管理 (AnalyticsConfig)

设计原则：
1. 多配置源支持：INI文件、环境变量、默认值
2. 配置验证：确保配置值的有效性
3. 热重载支持：运行时配置更新
4. 向后兼容：与现有config.ini文件兼容

配置优先级（从高到低）：
1. 环境变量
2. config.ini配置文件
3. 数据库配置（未来扩展）
4. 默认值
"""

__author__ = "ila"

import os
import logging
import json
from typing import Dict, List, Any, Optional, Union
from configparser import ConfigParser, NoSectionError, NoOptionError
from datetime import timedelta

logger = logging.getLogger(__name__)


class AnalyticsConfig:
    """统一分析服务配置管理类"""

    # 默认配置值
    DEFAULT_CONFIG = {
        # 缓存配置
        'cache': {
            'timeout': 3600,  # 缓存超时时间（秒）
            'enabled': True,  # 是否启用缓存
            'prefix': 'analytics:',  # 缓存键前缀
            'max_size': 1000,  # 最大缓存条目数
        },

        # 算法参数配置
        'algorithms': {
            'anomaly_detection_threshold': 0.05,  # 异常检测阈值
            'risk_assessment_weights': {  # 风险评估权重
                'blood_pressure': 0.3,
                'blood_sugar': 0.25,
                'heart_rate': 0.2,
                'weight': 0.15,
                'other': 0.1,
            },
            'clustering_max_clusters': 5,  # 聚类分析最大簇数
            'trend_analysis_window': 7,  # 趋势分析时间窗口（天）
        },

        # 机器学习算法配置
        'ml_algorithms': {
            # 聚类算法配置
            'kmeans': {
                'n_clusters': 3,
                'random_state': 42,
                'max_iter': 300
            },
            'dbscan': {
                'eps': 0.5,
                'min_samples': 5
            },
            'hierarchical': {
                'n_clusters': 3,
                'linkage': 'ward'
            },
            # 异常检测算法配置
            'isolation_forest': {
                'contamination': 0.1,
                'random_state': 42
            },
            'local_outlier_factor': {
                'n_neighbors': 20,
                'contamination': 0.1
            },
            # 时间序列算法配置
            'arima': {
                'order': (1, 0, 1),
                'seasonal_order': (0, 0, 0, 0),
                'forecast_steps': 10
            },
            'auto_arima': {
                'seasonal': True,
                'm': 12,
                'forecast_steps': 10
            },
            'exponential_smoothing': {
                'trend': 'add',
                'seasonal': 'add',
                'seasonal_periods': 12,
                'forecast_steps': 10
            },
            # 分类算法配置
            'random_forest_classifier': {
                'n_estimators': 100,
                'max_depth': None,
                'random_state': 42
            },
            # 回归算法配置
            'random_forest_regressor': {
                'n_estimators': 100,
                'max_depth': None,
                'random_state': 42
            },
            'linear_regression': {
                # 线性回归无特殊参数
            },
            # 降维算法配置
            'pca': {
                'n_components': 2
            }
        },

        # 性能配置
        'performance': {
            'max_concurrent_requests': 10,  # 最大并发请求数
            'timeout_seconds': 30,  # 请求超时时间（秒）
            'batch_size': 50,  # 批量处理大小
            'async_enabled': False,  # 是否启用异步处理
        },

        # 服务配置
        'services': {
            'enabled_services': [  # 启用的服务列表
                'trend_analysis',
                'anomaly_detection',
                'risk_assessment',
                'patient_clustering',
                'statistical_analysis',
                'report_generation',
            ],
            'auto_start': True,  # 是否自动启动服务
            'health_check_interval': 300,  # 健康检查间隔（秒）
        },

        # 日志配置
        'logging': {
            'level': 'INFO',  # 日志级别
            'file_path': 'logs/analytics.log',  # 日志文件路径
            'max_size_mb': 10,  # 日志文件最大大小（MB）
            'backup_count': 5,  # 日志备份数量
        },
    }

    # 环境变量映射（环境变量名 -> 配置路径）
    ENV_VAR_MAPPING = {
        'ANALYTICS_CACHE_TIMEOUT': ('cache', 'timeout'),
        'ANALYTICS_CACHE_ENABLED': ('cache', 'enabled'),
        'ANALYTICS_MAX_CONCURRENT_REQUESTS': ('performance', 'max_concurrent_requests'),
        'ANALYTICS_TIMEOUT_SECONDS': ('performance', 'timeout_seconds'),
        'ANALYTICS_ASYNC_ENABLED': ('performance', 'async_enabled'),
        'ANALYTICS_LOG_LEVEL': ('logging', 'level'),
    }

    def __init__(self, config_file_path: str = None):
        """
        初始化配置管理器

        Args:
            config_file_path: 配置文件路径，默认为项目根目录的config.ini
        """
        self.config_file_path = config_file_path or os.path.join(
            os.path.dirname(os.path.dirname(__file__)), 'config.ini'
        )

        # 配置存储
        self._config = {}

        # 配置解析器
        self._parser = ConfigParser()

        # 加载配置
        self.reload()

        logger.info(f"AnalyticsConfig初始化完成，配置文件: {self.config_file_path}")

    def reload(self) -> bool:
        """
        重新加载所有配置

        Returns:
            bool: 是否成功加载
        """
        try:
            # 重置为默认配置
            self._config = self._deep_copy_dict(self.DEFAULT_CONFIG)

            # 加载INI配置文件
            self._load_ini_config()

            # 加载环境变量配置
            self._load_env_config()

            # 验证配置
            self._validate_config()

            logger.info("配置重新加载成功")
            return True

        except Exception as e:
            logger.error(f"配置加载失败: {str(e)}", exc_info=True)
            # 回退到默认配置
            self._config = self._deep_copy_dict(self.DEFAULT_CONFIG)
            return False

    def _load_ini_config(self):
        """从INI文件加载配置"""
        if not os.path.exists(self.config_file_path):
            logger.warning(f"配置文件不存在: {self.config_file_path}，使用默认配置")
            return

        try:
            self._parser.read(self.config_file_path, encoding='utf-8')

            # 读取缓存配置
            if self._parser.has_section('analytics_cache'):
                self._config['cache']['timeout'] = self._parser.getint(
                    'analytics_cache', 'timeout', fallback=self._config['cache']['timeout']
                )
                self._config['cache']['enabled'] = self._parser.getboolean(
                    'analytics_cache', 'enabled', fallback=self._config['cache']['enabled']
                )
                self._config['cache']['prefix'] = self._parser.get(
                    'analytics_cache', 'prefix', fallback=self._config['cache']['prefix']
                )

            # 读取算法配置
            if self._parser.has_section('analytics_algorithms'):
                self._config['algorithms']['anomaly_detection_threshold'] = self._parser.getfloat(
                    'analytics_algorithms', 'anomaly_detection_threshold',
                    fallback=self._config['algorithms']['anomaly_detection_threshold']
                )
                self._config['algorithms']['clustering_max_clusters'] = self._parser.getint(
                    'analytics_algorithms', 'clustering_max_clusters',
                    fallback=self._config['algorithms']['clustering_max_clusters']
                )
                self._config['algorithms']['trend_analysis_window'] = self._parser.getint(
                    'analytics_algorithms', 'trend_analysis_window',
                    fallback=self._config['algorithms']['trend_analysis_window']
                )

            # 读取性能配置
            if self._parser.has_section('analytics_performance'):
                self._config['performance']['max_concurrent_requests'] = self._parser.getint(
                    'analytics_performance', 'max_concurrent_requests',
                    fallback=self._config['performance']['max_concurrent_requests']
                )
                self._config['performance']['timeout_seconds'] = self._parser.getint(
                    'analytics_performance', 'timeout_seconds',
                    fallback=self._config['performance']['timeout_seconds']
                )
                self._config['performance']['async_enabled'] = self._parser.getboolean(
                    'analytics_performance', 'async_enabled',
                    fallback=self._config['performance']['async_enabled']
                )

            # 读取服务配置
            if self._parser.has_section('analytics_services'):
                enabled_services_str = self._parser.get(
                    'analytics_services', 'enabled_services', fallback=''
                )
                if enabled_services_str:
                    self._config['services']['enabled_services'] = [
                        s.strip() for s in enabled_services_str.split(',') if s.strip()
                    ]

                self._config['services']['auto_start'] = self._parser.getboolean(
                    'analytics_services', 'auto_start',
                    fallback=self._config['services']['auto_start']
                )

            # 读取机器学习算法配置
            if self._parser.has_section('analytics_ml_algorithms'):
                # 读取通用ML配置
                ml_sections = ['kmeans', 'dbscan', 'hierarchical',
                              'isolation_forest', 'local_outlier_factor',
                              'arima', 'auto_arima', 'exponential_smoothing',
                              'random_forest_classifier', 'random_forest_regressor',
                              'linear_regression', 'pca']

                for algo in ml_sections:
                    if self._parser.has_section(f'analytics_ml_{algo}'):
                        # 为每个算法创建配置字典
                        algo_config = {}
                        if self._parser.has_option(f'analytics_ml_{algo}', 'enabled'):
                            algo_config['enabled'] = self._parser.getboolean(
                                f'analytics_ml_{algo}', 'enabled', fallback=True)

                        # 读取算法特定参数
                        for key in self._parser.options(f'analytics_ml_{algo}'):
                            if key != 'enabled':
                                try:
                                    # 尝试解析为JSON（对于复杂参数如元组、列表）
                                    value_str = self._parser.get(f'analytics_ml_{algo}', key)
                                    try:
                                        algo_config[key] = json.loads(value_str)
                                    except:
                                        # 如果不是JSON，尝试其他类型
                                        if value_str.lower() in ('true', 'false'):
                                            algo_config[key] = value_str.lower() == 'true'
                                        elif value_str.isdigit():
                                            algo_config[key] = int(value_str)
                                        elif self._is_float(value_str):
                                            algo_config[key] = float(value_str)
                                        else:
                                            algo_config[key] = value_str
                                except:
                                    pass

                        if algo_config:
                            self._config['ml_algorithms'][algo] = algo_config

            logger.debug(f"INI配置加载完成: {self.config_file_path}")

        except Exception as e:
            logger.error(f"加载INI配置失败: {str(e)}", exc_info=True)
            raise

    def _is_float(self, value: str) -> bool:
        """检查字符串是否可以转换为浮点数"""
        try:
            float(value)
            return True
        except ValueError:
            return False

    def _load_env_config(self):
        """从环境变量加载配置"""
        for env_var, config_path in self.ENV_VAR_MAPPING.items():
            env_value = os.environ.get(env_var)
            if env_value is not None:
                try:
                    self._set_config_value(config_path, env_value)
                    logger.debug(f"从环境变量加载配置: {env_var}={env_value}")
                except Exception as e:
                    logger.warning(f"环境变量配置解析失败: {env_var}={env_value}, 错误: {str(e)}")

    def _set_config_value(self, config_path: tuple, value: str):
        """
        设置配置值

        Args:
            config_path: 配置路径元组，如('cache', 'timeout')
            value: 配置值字符串
        """
        if len(config_path) != 2:
            raise ValueError(f"无效的配置路径: {config_path}")

        section, key = config_path

        if section not in self._config:
            raise KeyError(f"配置节不存在: {section}")

        if key not in self._config[section]:
            raise KeyError(f"配置键不存在: {section}.{key}")

        # 根据目标类型转换值
        target_type = type(self._config[section][key])

        if target_type == bool:
            # 布尔值转换
            if value.lower() in ('true', '1', 'yes', 'on'):
                self._config[section][key] = True
            elif value.lower() in ('false', '0', 'no', 'off'):
                self._config[section][key] = False
            else:
                raise ValueError(f"无效的布尔值: {value}")

        elif target_type == int:
            self._config[section][key] = int(value)

        elif target_type == float:
            self._config[section][key] = float(value)

        elif target_type == str:
            self._config[section][key] = str(value)

        elif target_type == list:
            # 列表类型（如启用的服务列表）
            self._config[section][key] = [s.strip() for s in value.split(',') if s.strip()]

        else:
            # 其他类型保持原样（如字典）
            self._config[section][key] = value

    def _validate_config(self):
        """验证配置值的有效性"""
        # 验证缓存配置
        if self._config['cache']['timeout'] < 0:
            logger.warning("缓存超时时间不能为负数，使用默认值")
            self._config['cache']['timeout'] = self.DEFAULT_CONFIG['cache']['timeout']

        # 验证算法配置
        if not 0 <= self._config['algorithms']['anomaly_detection_threshold'] <= 1:
            logger.warning("异常检测阈值应在0-1之间，使用默认值")
            self._config['algorithms']['anomaly_detection_threshold'] = \
                self.DEFAULT_CONFIG['algorithms']['anomaly_detection_threshold']

        if self._config['algorithms']['clustering_max_clusters'] < 1:
            logger.warning("聚类最大簇数应大于0，使用默认值")
            self._config['algorithms']['clustering_max_clusters'] = \
                self.DEFAULT_CONFIG['algorithms']['clustering_max_clusters']

        # 验证性能配置
        if self._config['performance']['max_concurrent_requests'] < 1:
            logger.warning("最大并发请求数应大于0，使用默认值")
            self._config['performance']['max_concurrent_requests'] = \
                self.DEFAULT_CONFIG['performance']['max_concurrent_requests']

        if self._config['performance']['timeout_seconds'] < 1:
            logger.warning("超时时间应大于0，使用默认值")
            self._config['performance']['timeout_seconds'] = \
                self.DEFAULT_CONFIG['performance']['timeout_seconds']

        # 验证机器学习算法配置
        ml_config = self._config['ml_algorithms']
        for algo_name, algo_params in ml_config.items():
            if not isinstance(algo_params, dict):
                logger.warning(f"机器学习算法{algo_name}参数不是字典格式，使用默认值")
                self._config['ml_algorithms'][algo_name] = \
                    self.DEFAULT_CONFIG['ml_algorithms'].get(algo_name, {}).copy()
                continue

            # 验证特定算法参数
            if algo_name == 'kmeans':
                if algo_params.get('n_clusters', 1) < 1:
                    logger.warning(f"K-means聚类数应大于0，使用默认值")
                    self._config['ml_algorithms'][algo_name]['n_clusters'] = \
                        self.DEFAULT_CONFIG['ml_algorithms']['kmeans']['n_clusters']
            elif algo_name == 'dbscan':
                if algo_params.get('eps', 0) <= 0:
                    logger.warning(f"DBSCAN eps参数应大于0，使用默认值")
                    self._config['ml_algorithms'][algo_name]['eps'] = \
                        self.DEFAULT_CONFIG['ml_algorithms']['dbscan']['eps']
                if algo_params.get('min_samples', 0) < 1:
                    logger.warning(f"DBSCAN min_samples参数应大于0，使用默认值")
                    self._config['ml_algorithms'][algo_name]['min_samples'] = \
                        self.DEFAULT_CONFIG['ml_algorithms']['dbscan']['min_samples']
            elif algo_name == 'isolation_forest':
                contamination = algo_params.get('contamination', 0)
                if not 0 <= contamination <= 0.5:
                    logger.warning(f"Isolation Forest contamination参数应在0-0.5之间，使用默认值")
                    self._config['ml_algorithms'][algo_name]['contamination'] = \
                        self.DEFAULT_CONFIG['ml_algorithms']['isolation_forest']['contamination']

        logger.debug("配置验证完成")

    def get(self, section: str, key: str, default: Any = None) -> Any:
        """
        获取配置值

        Args:
            section: 配置节名称
            key: 配置键名称
            default: 默认值（如果配置不存在）

        Returns:
            配置值
        """
        try:
            return self._config.get(section, {}).get(key, default)
        except (KeyError, AttributeError):
            return default

    def get_cache_config(self) -> Dict[str, Any]:
        """获取缓存配置"""
        return self._config['cache'].copy()

    def get_algorithms_config(self) -> Dict[str, Any]:
        """获取算法配置"""
        return self._config['algorithms'].copy()

    def get_ml_algorithms_config(self) -> Dict[str, Any]:
        """获取机器学习算法配置"""
        return self._config['ml_algorithms'].copy()

    def get_performance_config(self) -> Dict[str, Any]:
        """获取性能配置"""
        return self._config['performance'].copy()

    def get_services_config(self) -> Dict[str, Any]:
        """获取服务配置"""
        return self._config['services'].copy()

    def get_logging_config(self) -> Dict[str, Any]:
        """获取日志配置"""
        return self._config['logging'].copy()

    def is_service_enabled(self, service_name: str) -> bool:
        """
        检查服务是否启用

        Args:
            service_name: 服务名称

        Returns:
            bool: 是否启用
        """
        enabled_services = self._config['services']['enabled_services']
        return service_name in enabled_services

    def update_config(self, section: str, key: str, value: Any) -> bool:
        """
        更新配置值（运行时更新）

        Args:
            section: 配置节名称
            key: 配置键名称
            value: 新的配置值

        Returns:
            bool: 是否成功更新
        """
        try:
            if section not in self._config:
                raise KeyError(f"配置节不存在: {section}")

            if key not in self._config[section]:
                raise KeyError(f"配置键不存在: {section}.{key}")

            # 验证新值类型
            old_value = self._config[section][key]
            if type(value) != type(old_value) and not (
                isinstance(old_value, (int, float)) and isinstance(value, (int, float))
            ):
                raise TypeError(f"配置值类型不匹配: 期望 {type(old_value)}, 实际 {type(value)}")

            self._config[section][key] = value
            logger.info(f"配置已更新: {section}.{key} = {value}")

            # 触发配置更新事件（未来扩展）
            self._on_config_updated(section, key, value)

            return True

        except Exception as e:
            logger.error(f"更新配置失败: {section}.{key}={value}, 错误: {str(e)}")
            return False

    def _on_config_updated(self, section: str, key: str, value: Any):
        """配置更新事件处理（占位符，用于未来扩展）"""
        # 这里可以添加配置更新时的回调处理
        # 例如：通知相关服务重新初始化
        pass

    def to_dict(self) -> Dict[str, Any]:
        """将配置转换为字典"""
        return self._deep_copy_dict(self._config)

    def _deep_copy_dict(self, d: Dict) -> Dict:
        """深拷贝字典"""
        if not isinstance(d, dict):
            return d

        result = {}
        for k, v in d.items():
            if isinstance(v, dict):
                result[k] = self._deep_copy_dict(v)
            elif isinstance(v, list):
                result[k] = v.copy()
            else:
                result[k] = v

        return result

    def __str__(self) -> str:
        """字符串表示"""
        import json
        return json.dumps(self._config, indent=2, ensure_ascii=False)


# 全局配置实例
_analytics_config_instance = None

def get_analytics_config(config_file_path: str = None) -> AnalyticsConfig:
    """
    获取全局AnalyticsConfig实例（单例模式）

    Args:
        config_file_path: 配置文件路径

    Returns:
        AnalyticsConfig实例
    """
    global _analytics_config_instance
    if _analytics_config_instance is None:
        _analytics_config_instance = AnalyticsConfig(config_file_path)
    return _analytics_config_instance


# 配置验证装饰器
def validate_config(service_name: str):
    """
    配置验证装饰器：检查服务是否启用

    Args:
        service_name: 服务名称

    Returns:
        装饰器函数
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            config = get_analytics_config()
            if not config.is_service_enabled(service_name):
                logger.warning(f"服务未启用: {service_name}")
                return {
                    'success': False,
                    'error': f'服务未启用: {service_name}',
                    'timestamp': datetime.now().isoformat()
                }
            return func(*args, **kwargs)
        return wrapper
    return decorator


if __name__ == "__main__":
    # 测试代码
    import sys
    from datetime import datetime

    print("测试AnalyticsConfig...")

    # 创建配置实例
    config = AnalyticsConfig()

    # 测试配置获取
    print(f"缓存配置: {config.get_cache_config()}")
    print(f"算法配置: {config.get_algorithms_config()}")
    print(f"性能配置: {config.get_performance_config()}")
    print(f"服务配置: {config.get_services_config()}")

    # 测试服务启用检查
    print(f"趋势分析服务启用: {config.is_service_enabled('trend_analysis')}")
    print(f"不存在的服务启用: {config.is_service_enabled('non_existent')}")

    # 测试配置更新
    success = config.update_config('cache', 'timeout', 7200)
    print(f"更新缓存超时: {'成功' if success else '失败'}")
    print(f"更新后的缓存超时: {config.get('cache', 'timeout')}")

    # 测试配置字典
    config_dict = config.to_dict()
    print(f"配置字典大小: {len(str(config_dict))} 字符")

    print("\n测试完成!")