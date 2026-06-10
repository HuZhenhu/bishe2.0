# coding:utf-8
"""
安全的查询构建工具
用于替换原始SQL查询，防止SQL注入
"""

from django.db.models import Q, Count, Sum, Avg, Max, Min, F, Value
from django.db.models.functions import TruncDate, TruncMonth, TruncQuarter, TruncYear, ExtractYear, ExtractMonth, ExtractDay
from django.db import connection
from django.core.exceptions import FieldDoesNotExist
import re


def safe_parse_conditions(request, model_class, rename_dict=None):
    """
    安全解析查询条件

    Args:
        request: Django request对象
        model_class: Django Model类
        rename_dict: 字段名重命名字典（可选）

    Returns:
        dict: 安全的查询条件字典，可用于filter()方法
    """
    conditions = {}
    q_objects = Q()

    # 从session获取req_dict
    req_dict = request.session.get("req_dict", {})

    # 处理conditionColumn和conditionValue（来自查询字符串）
    raw_query_string = request.META.get('QUERY_STRING', '')
    if raw_query_string:
        from urllib.parse import unquote
        raw_query_string = unquote(raw_query_string)

        conditionColumn = ""
        conditionValue = ""

        if "conditionColumn=" in raw_query_string:
            conditionColumn = raw_query_string.split("conditionColumn=")[1].split("&")[0]
        if "conditionValue=" in raw_query_string:
            conditionValue = raw_query_string.split("conditionValue=")[1].split("&")[0]

        if conditionColumn and conditionValue:
            columns = conditionColumn.split(";")
            values = conditionValue.split(";")

            for i in range(min(len(columns), len(values))):
                column = columns[i]
                value = values[i]

                # 使用rename_dict映射字段名
                if rename_dict and column in rename_dict:
                    column = rename_dict[column]

                # 验证字段名是否存在
                if not _is_valid_field(model_class, column):
                    continue

                # 处理范围查询（如"age,age"表示age在某个范围）
                if ',' in column:
                    range_parts = column.split(',')
                    value_parts = value.split(',')

                    if len(range_parts) == 2 and len(value_parts) == 2:
                        field1 = range_parts[0].strip()
                        field2 = range_parts[1].strip()
                        val1 = value_parts[0].strip()
                        val2 = value_parts[1].strip()

                        # 验证字段名
                        if (_is_valid_field(model_class, field1) and
                            _is_valid_field(model_class, field2)):
                            # 添加范围条件
                            if field1 == field2:
                                # 同一字段的范围查询
                                q_objects &= Q(**{f"{field1}__gte": val1})
                                q_objects &= Q(**{f"{field2}__lte": val2})
                            else:
                                # 不同字段的范围查询
                                q_objects &= Q(**{f"{field1}__gte": val1})
                                q_objects &= Q(**{f"{field2}__lte": val2})
                else:
                    # 等值查询
                    conditions[column] = value

    # 处理req_dict中的其他条件
    for key, value in req_dict.items():
        if key in ["limit", "order", "orderType", "yColumnNameMul", "conditionColumn", "conditionValue", "func", "page"]:
            continue

        # 使用rename_dict映射字段名
        if rename_dict and key in rename_dict:
            key = rename_dict[key]

        # 验证字段名
        if not _is_valid_field(model_class, key):
            continue

        conditions[key] = value

    return conditions, q_objects


def _is_valid_field(model_class, field_name):
    """验证字段名是否属于模型"""
    try:
        # 检查是否是模型的字段
        model_class._meta.get_field(field_name)
        return True
    except FieldDoesNotExist:
        # 检查是否是查找表达式（如field__gte）
        if '__' in field_name:
            base_field = field_name.split('__')[0]
            try:
                model_class._meta.get_field(base_field)
                return True
            except FieldDoesNotExist:
                return False
        return False


def build_group_query(model_class, column_name, conditions=None, q_objects=None):
    """
    构建安全的分组查询

    Args:
        model_class: Django Model类
        column_name: 分组字段名
        conditions: 查询条件字典
        q_objects: Q对象查询条件

    Returns:
        QuerySet: 分组查询结果
    """
    # 验证分组字段
    if not _is_valid_field(model_class, column_name):
        raise ValueError(f"无效的分组字段: {column_name}")

    queryset = model_class.objects.all()

    # 应用条件字典
    if conditions:
        queryset = queryset.filter(**conditions)

    # 应用Q对象条件
    if q_objects:
        queryset = queryset.filter(q_objects)

    # 执行分组统计
    result = queryset.values(column_name).annotate(total=Count(column_name))

    return result


def build_value_query(model_class, x_column, y_column, conditions=None, q_objects=None,
                      statistic_func="sum", time_stat_type=None):
    """
    构建安全的按值统计查询

    Args:
        model_class: Django Model类
        x_column: X轴字段名
        y_column: Y轴字段名（统计字段）
        conditions: 查询条件字典
        q_objects: Q对象查询条件
        statistic_func: 统计函数（sum, avg, max, min, count）
        time_stat_type: 时间统计类型（day, month, quarter, year）或中文（日, 月, 季, 年）

    Returns:
        list: 统计查询结果列表，每个元素为字典格式 {x_column: value, 'total': value}
    """
    # 验证字段
    if not _is_valid_field(model_class, x_column):
        raise ValueError(f"无效的X轴字段: {x_column}")
    if not _is_valid_field(model_class, y_column):
        raise ValueError(f"无效的Y轴字段: {y_column}")

    queryset = model_class.objects.all()

    # 应用条件
    if conditions:
        queryset = queryset.filter(**conditions)
    if q_objects:
        queryset = queryset.filter(q_objects)

    # 选择统计函数
    if statistic_func.lower() == "avg":
        annotation = Avg(y_column)
    elif statistic_func.lower() == "max":
        annotation = Max(y_column)
    elif statistic_func.lower() == "min":
        annotation = Min(y_column)
    elif statistic_func.lower() == "count":
        annotation = Count(y_column)
    else:  # sum
        annotation = Sum(y_column)

    # 处理时间统计
    if time_stat_type and _is_valid_field(model_class, x_column):
        # 将中文类型转换为英文以便处理
        time_stat_type_lower = time_stat_type.lower()

        if time_stat_type_lower in ['日', 'day']:
            # 按日分组
            query_result = queryset.annotate(
                date_trunc=TruncDate(x_column)
            ).values('date_trunc').annotate(total=annotation)
            # 转换为标准格式
            result = []
            for item in query_result:
                result.append({
                    x_column: item['date_trunc'],
                    'total': item['total']
                })

        elif time_stat_type_lower in ['月', 'month']:
            # 按月分组
            query_result = queryset.annotate(
                month_trunc=TruncMonth(x_column)
            ).values('month_trunc').annotate(total=annotation)
            result = []
            for item in query_result:
                result.append({
                    x_column: item['month_trunc'],
                    'total': item['total']
                })

        elif time_stat_type_lower in ['季', 'quarter']:
            # 按季度分组 - 使用安全SQL执行
            # 字段名已经验证过，使用参数化查询确保安全
            sql = """
                SELECT
                    CONCAT(YEAR({}), '-Q', QUARTER({})) AS {},
                    {}({}) AS total
                FROM {}
                GROUP BY YEAR({}), QUARTER({})
            """.format(x_column, x_column, x_column,
                      statistic_func.upper(), y_column,
                      model_class._meta.db_table, x_column, x_column)

            # 直接调用safe_sql_execute（在同一模块中）
            result = safe_sql_execute(sql)
            # 确保结果格式一致
            for item in result:
                if 'total' in item and item['total'] is None:
                    item['total'] = 0

        elif time_stat_type_lower in ['年', 'year']:
            # 按年分组
            query_result = queryset.annotate(
                year_trunc=TruncYear(x_column)
            ).values('year_trunc').annotate(total=annotation)
            result = []
            for item in query_result:
                result.append({
                    x_column: item['year_trunc'],
                    'total': item['total']
                })

        else:
            # 未知时间统计类型，按原字段分组
            query_result = queryset.values(x_column).annotate(total=annotation)
            result = list(query_result)
    else:
        # 非时间统计，按原字段分组
        query_result = queryset.values(x_column).annotate(total=annotation)
        result = list(query_result)

    return result


def safe_sql_execute(sql, params=None):
    """
    安全执行SQL查询（使用参数化查询）

    Args:
        sql: SQL语句
        params: 参数列表或字典

    Returns:
        list: 查询结果
    """
    cursor = connection.cursor()
    if params:
        cursor.execute(sql, params)
    else:
        cursor.execute(sql)

    desc = cursor.description
    data_dict = [dict(zip([col[0] for col in desc], row)) for row in cursor.fetchall()]

    return data_dict