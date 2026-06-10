# coding:utf-8
"""
健康分析缓存工具
为健康数据分析、报告生成等提供缓存功能，提高系统性能
"""

__author__ = "ila"

import hashlib
import json
import logging
from functools import wraps
from typing import Any, Dict, List, Optional, Union, Callable

from django.core.cache import cache, caches

# 配置日志
logger = logging.getLogger(__name__)


def generate_cache_key(prefix: str, *args, **kwargs) -> str:
    """
    生成缓存键

    Args:
        prefix: 缓存键前缀
        *args: 位置参数
        **kwargs: 关键字参数

    Returns:
        缓存键字符串
    """
    # 将参数序列化为字符串
    args_str = str(args) if args else ''
    kwargs_str = str(sorted(kwargs.items())) if kwargs else ''

    # 生成参数哈希
    param_str = f"{args_str}{kwargs_str}".encode('utf-8')
    param_hash = hashlib.md5(param_str).hexdigest()[:8]

    # 构建缓存键
    cache_key = f"{prefix}:{param_hash}"

    logger.debug(f"生成缓存键: {cache_key}")
    return cache_key


def cache_result(timeout: int = 300, cache_name: str = 'default', key_prefix: str = None):
    """
    缓存函数结果的装饰器

    Args:
        timeout: 缓存超时时间（秒）
        cache_name: 缓存配置名称
        key_prefix: 缓存键前缀，如果为None则使用函数名

    Returns:
        装饰器函数
    """
    def decorator(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 确定缓存键前缀
            prefix = key_prefix or func.__name__

            # 生成缓存键
            cache_key = generate_cache_key(prefix, *args, **kwargs)

            # 尝试从缓存获取结果
            cache_instance = caches[cache_name]
            cached_result = cache_instance.get(cache_key)

            if cached_result is not None:
                logger.info(f"缓存命中: {cache_key}")
                return cached_result

            # 缓存未命中，执行函数
            logger.info(f"缓存未命中: {cache_key}，执行函数 {func.__name__}")
            result = func(*args, **kwargs)

            # 将结果存入缓存
            try:
                cache_instance.set(cache_key, result, timeout=timeout)
                logger.info(f"缓存设置成功: {cache_key}，超时: {timeout}秒")
            except Exception as e:
                logger.error(f"缓存设置失败: {cache_key}，错误: {e}")

            return result

        return wrapper
    return decorator


class HealthAnalysisCache:
    """健康分析缓存管理器"""

    def __init__(self, cache_name: str = 'health_analysis'):
        """
        初始化缓存管理器

        Args:
            cache_name: 缓存配置名称
        """
        self.cache = caches[cache_name]
        self.cache_name = cache_name

    def get_patient_analysis(self, patient_id: str, analysis_type: str, **kwargs) -> Optional[Any]:
        """
        获取患者分析结果

        Args:
            patient_id: 患者ID
            analysis_type: 分析类型（trends, anomalies, risks, summary等）
            **kwargs: 其他参数（如时间范围、指标等）

        Returns:
            缓存的分析结果，如果不存在则返回None
        """
        cache_key = self._generate_patient_key(patient_id, analysis_type, **kwargs)
        result = self.cache.get(cache_key)

        if result:
            logger.info(f"患者分析缓存命中: {cache_key}")
        else:
            logger.debug(f"患者分析缓存未命中: {cache_key}")

        return result

    def set_patient_analysis(self, patient_id: str, analysis_type: str, data: Any,
                           timeout: int = 600, **kwargs) -> bool:
        """
        设置患者分析结果缓存

        Args:
            patient_id: 患者ID
            analysis_type: 分析类型
            data: 分析数据
            timeout: 缓存超时时间（秒）
            **kwargs: 其他参数

        Returns:
            是否成功设置缓存
        """
        cache_key = self._generate_patient_key(patient_id, analysis_type, **kwargs)

        try:
            self.cache.set(cache_key, data, timeout=timeout)
            logger.info(f"患者分析缓存设置: {cache_key}，超时: {timeout}秒")
            return True
        except Exception as e:
            logger.error(f"患者分析缓存设置失败: {cache_key}，错误: {e}")
            return False

    def delete_patient_analysis(self, patient_id: str, analysis_type: str = None, **kwargs) -> int:
        """
        删除患者分析缓存

        Args:
            patient_id: 患者ID
            analysis_type: 分析类型，如果为None则删除该患者所有分析缓存
            **kwargs: 其他参数

        Returns:
            删除的缓存数量
        """
        if analysis_type:
            # 删除特定分析类型缓存
            cache_key = self._generate_patient_key(patient_id, analysis_type, **kwargs)
            deleted = self.cache.delete(cache_key)
            logger.info(f"删除患者分析缓存: {cache_key}，结果: {deleted}")
            return 1 if deleted else 0
        else:
            # 删除该患者所有分析缓存（需要知道所有可能的键）
            # 这里简化处理，实际项目中可以使用通配符删除或维护键列表
            logger.warning(f"尝试删除患者 {patient_id} 所有分析缓存，但未指定分析类型")
            return 0

    def _generate_patient_key(self, patient_id: str, analysis_type: str, **kwargs) -> str:
        """生成患者分析缓存键"""
        # 构建参数字符串
        param_str = ''
        if kwargs:
            sorted_items = sorted(kwargs.items())
            param_str = ':' + ':'.join(f"{k}={v}" for k, v in sorted_items)

        return f"patient:{patient_id}:{analysis_type}{param_str}"

    def clear_expired(self) -> None:
        """清理过期缓存（本地内存缓存会自动清理，此方法供其他缓存后端使用）"""
        # LocMemCache 会自动清理，对于其他缓存后端可能需要实现
        logger.info("清理过期缓存（本地内存缓存自动清理）")


class ReportCache:
    """报告生成缓存管理器"""

    def __init__(self, cache_name: str = 'report_generation'):
        """
        初始化报告缓存管理器

        Args:
            cache_name: 缓存配置名称
        """
        self.cache = caches[cache_name]
        self.cache_name = cache_name

    def get_report_data(self, report_type: str, patient_ids: Union[str, List[str]],
                       report_format: str = 'json', **kwargs) -> Optional[Any]:
        """
        获取报告数据缓存

        Args:
            report_type: 报告类型（health_summary, risk_assessment, trend_analysis等）
            patient_ids: 患者ID或ID列表
            report_format: 报告格式（json, pdf, word等）
            **kwargs: 其他参数

        Returns:
            缓存的报告数据，如果不存在则返回None
        """
        cache_key = self._generate_report_key(report_type, patient_ids, report_format, **kwargs)
        result = self.cache.get(cache_key)

        if result:
            logger.info(f"报告数据缓存命中: {cache_key}")
        else:
            logger.debug(f"报告数据缓存未命中: {cache_key}")

        return result

    def set_report_data(self, report_type: str, patient_ids: Union[str, List[str]],
                       data: Any, report_format: str = 'json', timeout: int = 900, **kwargs) -> bool:
        """
        设置报告数据缓存

        Args:
            report_type: 报告类型
            patient_ids: 患者ID或ID列表
            data: 报告数据
            report_format: 报告格式
            timeout: 缓存超时时间（秒）
            **kwargs: 其他参数

        Returns:
            是否成功设置缓存
        """
        cache_key = self._generate_report_key(report_type, patient_ids, report_format, **kwargs)

        try:
            self.cache.set(cache_key, data, timeout=timeout)
            logger.info(f"报告数据缓存设置: {cache_key}，超时: {timeout}秒")
            return True
        except Exception as e:
            logger.error(f"报告数据缓存设置失败: {cache_key}，错误: {e}")
            return False

    def _generate_report_key(self, report_type: str, patient_ids: Union[str, List[str]],
                           report_format: str, **kwargs) -> str:
        """生成报告缓存键"""
        # 处理患者ID列表
        if isinstance(patient_ids, list):
            patient_str = ','.join(sorted(patient_ids))
        else:
            patient_str = patient_ids

        # 构建参数字符串
        param_str = ''
        if kwargs:
            sorted_items = sorted(kwargs.items())
            param_str = ':' + ':'.join(f"{k}={v}" for k, v in sorted_items)

        return f"report:{report_type}:patients:{patient_str}:format:{report_format}{param_str}"


# 全局缓存实例
health_cache = HealthAnalysisCache()
report_cache = ReportCache()


# 常用缓存函数的快捷方式
def cache_health_analysis(timeout: int = 600):
    """健康分析缓存装饰器快捷方式"""
    return cache_result(timeout=timeout, cache_name='health_analysis', key_prefix='health_analysis')


def cache_report_generation(timeout: int = 900):
    """报告生成缓存装饰器快捷方式"""
    return cache_result(timeout=timeout, cache_name='report_generation', key_prefix='report_generation')


# 测试函数
if __name__ == "__main__":
    print("缓存工具模块测试...")

    # 测试缓存键生成
    test_key = generate_cache_key('test', 'arg1', 'arg2', param1='value1', param2='value2')
    print(f"生成的缓存键: {test_key}")

    # 测试缓存装饰器
    @cache_result(timeout=60, key_prefix='test_func')
    def test_function(x, y):
        print(f"执行函数: test_function({x}, {y})")
        return x + y

    result1 = test_function(1, 2)
    print(f"第一次调用结果: {result1}")

    result2 = test_function(1, 2)
    print(f"第二次调用结果（应来自缓存）: {result2}")

    print("缓存工具模块测试完成!")