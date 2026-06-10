# coding:utf-8
"""
性能优化工具模块

提供：
1. 缓存装饰器
2. 查询优化工具
3. 分页辅助
"""

import logging
import time
from functools import wraps
from django.core.cache import cache
from django.db import connection
from django.http import JsonResponse

logger = logging.getLogger(__name__)


def cache_response(timeout=300, key_prefix=''):
    """
    API响应缓存装饰器

    Args:
        timeout: 缓存过期时间（秒），默认5分钟
        key_prefix: 缓存键前缀

    Usage:
        @cache_response(timeout=60, key_prefix='dashboard')
        def get_summary(request):
            ...
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 从request对象获取缓存键
            request = args[0] if args else None
            if not request:
                return func(*args, **kwargs)

            # 构建缓存键
            user_id = getattr(request, 'session', {}).get('user_id', 'anonymous')
            query_params = getattr(request, 'GET', {}) or getattr(request, 'POST', {})
            query_str = '&'.join(f"{k}={v}" for k, v in sorted(query_params.items()))
            cache_key = f"{key_prefix}:{func.__name__}:{user_id}:{hash(query_str)}"

            # 尝试从缓存获取
            cached = cache.get(cache_key)
            if cached is not None:
                logger.debug(f"Cache hit: {cache_key}")
                return cached

            # 执行原函数
            result = func(*args, **kwargs)

            # 缓存结果
            cache.set(cache_key, result, timeout)
            logger.debug(f"Cache set: {cache_key}")

            return result
        return wrapper
    return decorator


def measure_time(func):
    """
    函数执行时间测量装饰器
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        logger.info(f"[性能] {func.__name__} 执行耗时: {elapsed:.3f}秒")
        return result
    return wrapper


class QueryOptimizer:
    """
    查询优化工具类
    """

    @staticmethod
    def get_latest_records_optimized(model, patient_field='huanzhe', order_field='addtime'):
        """
        优化获取每个患者的最新记录

        使用子查询代替遍历所有记录

        Args:
            model: Django模型类
            patient_field: 患者ID字段名
            order_field: 排序字段名

        Returns:
            QuerySet: 每个患者最新记录的QuerySet
        """
        from django.db.models import Subquery, OuterRef

        # 子查询获取每个患者的最新记录ID
        latest_ids = model.objects.filter(
            **{patient_field: OuterRef(patient_field)}
        ).order_by(f'-{order_field}').values('id')[:1]

        # 使用子查询过滤
        return model.objects.filter(id__in=Subquery(latest_ids))

    @staticmethod
    def get_latest_records_sql(model, patient_field='huanzhe', order_field='addtime', fields=None):
        """
        使用原生SQL获取每个患者的最新记录（更高性能）

        Args:
            model: Django模型类
            patient_field: 患者ID字段名
            order_field: 排序字段名
            fields: 需要查询的字段列表，None表示所有字段

        Returns:
            list: 字典列表
        """
        table_name = model._meta.db_table

        if fields:
            fields_str = ', '.join(fields)
        else:
            fields_str = '*'

        sql = f"""
            SELECT {fields_str}
            FROM {table_name} t1
            INNER JOIN (
                SELECT {patient_field}, MAX(id) as max_id
                FROM {table_name}
                GROUP BY {patient_field}
            ) t2 ON t1.id = t2.max_id
            ORDER BY t1.{order_field} DESC
        """

        with connection.cursor() as cursor:
            cursor.execute(sql)
            columns = [col[0] for col in cursor.description]
            results = [dict(zip(columns, row)) for row in cursor.fetchall()]

        return results

    @staticmethod
    def get_patient_risk_summary():
        """
        获取患者风险统计摘要（高性能版本）

        使用单次SQL查询获取所有统计数据

        Returns:
            dict: 风险统计数据
        """
        sql = """
            SELECT
                COUNT(DISTINCT huanzhe) as total_patients,
                SUM(CASE WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) >= 180
                         OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 110
                         OR CAST(xuetangzhi AS DECIMAL(4,2)) >= 11.1
                         OR CAST(xuetangzhi AS DECIMAL(4,2)) < 3.9
                    THEN 1 ELSE 0 END) as high_risk_count,
                SUM(CASE WHEN (CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140
                              AND CAST(xueyashousuoya AS DECIMAL(5,1)) < 180)
                         OR (CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 90
                             AND CAST(xueyashuzhangya AS DECIMAL(5,1)) < 110)
                         OR (CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0
                             AND CAST(xuetangzhi AS DECIMAL(4,2)) < 11.1)
                    THEN 1 ELSE 0 END) as medium_risk_count,
                SUM(CASE WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140
                         OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 90
                    THEN 1 ELSE 0 END) as bp_abnormal_count,
                SUM(CASE WHEN CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0
                         OR CAST(xuetangzhi AS DECIMAL(4,2)) < 3.9
                    THEN 1 ELSE 0 END) as bs_abnormal_count
            FROM (
                SELECT huanzhe, xueyashousuoya, xueyashuzhangya, xuetangzhi,
                       ROW_NUMBER() OVER (PARTITION BY huanzhe ORDER BY addtime DESC) as rn
                FROM jiankangshuju
                WHERE huanzhe IS NOT NULL AND huanzhe != ''
            ) ranked
            WHERE rn = 1
        """

        with connection.cursor() as cursor:
            cursor.execute(sql)
            row = cursor.fetchone()

            return {
                'total_patients': row[0] or 0,
                'high_risk_count': row[1] or 0,
                'medium_risk_count': row[2] or 0,
                'bp_abnormal_count': row[3] or 0,
                'bs_abnormal_count': row[4] or 0,
            }


class PaginationHelper:
    """
    分页辅助类
    """

    @staticmethod
    def paginate(queryset, page=1, page_size=20):
        """
        对QuerySet进行分页

        Args:
            queryset: Django QuerySet
            page: 页码（从1开始）
            page_size: 每页数量

        Returns:
            dict: {
                'list': 当前页数据,
                'total': 总数,
                'page': 当前页,
                'page_size': 每页数量,
                'total_pages': 总页数
            }
        """
        from django.core.paginator import Paginator

        paginator = Paginator(queryset, page_size)
        page_obj = paginator.get_page(page)

        return {
            'list': list(page_obj.object_list),
            'total': paginator.count,
            'page': page_obj.number,
            'page_size': page_size,
            'total_pages': paginator.num_pages,
            'has_next': page_obj.has_next(),
            'has_previous': page_obj.has_previous(),
        }

    @staticmethod
    def get_pagination_params(request):
        """
        从请求中获取分页参数

        Returns:
            tuple: (page, page_size)
        """
        try:
            page = int(request.GET.get('page', 1))
            page_size = int(request.GET.get('page_size', 20))
            # 限制最大每页数量
            page_size = min(page_size, 100)
        except (ValueError, TypeError):
            page = 1
            page_size = 20

        return page, page_size


def invalidate_cache(key_pattern):
    """
    使缓存失效

    Args:
        key_pattern: 缓存键模式（支持通配符）
    """
    # Django cache不直接支持模式删除，这里简化处理
    # 实际生产环境可能需要使用Redis的KEYS命令
    try:
        cache.delete(key_pattern)
        logger.debug(f"Cache invalidated: {key_pattern}")
    except Exception as e:
        logger.error(f"Cache invalidation failed: {e}")
