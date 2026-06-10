#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
数据库优化脚本
执行需求文档中的SQL优化：创建视图、索引、预计算表
"""

import os
import sys
import django

# 设置Django环境
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "dj2.settings")
django.setup()

from django.db import connection

def execute_sql(sql, params=None):
    """执行SQL语句"""
    with connection.cursor() as cursor:
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        return cursor

def create_analysis_view():
    """创建健康数据分析视图"""
    sql = """
    -- 统一处理数据类型转换，方便查询
    CREATE OR REPLACE VIEW v_jiankangfenxi AS
    SELECT
        id,
        huanzhe,
        xingming,
        -- 转换为数值类型
        CAST(xueyashousuoya AS DECIMAL(5,1)) AS xueyashousuoya_num,
        CAST(xueyashuzhangya AS DECIMAL(5,1)) AS xueyashuzhangya_num,
        CAST(xuetangzhi AS DECIMAL(4,2)) AS xuetangzhi_num,
        CAST(tizhong AS DECIMAL(5,2)) AS tizhong_num,
        CAST(shengao AS DECIMAL(5,2)) AS shengao_num,
        CAST(nianling AS DECIMAL(5,2)) AS nianling_num,
        -- 计算BMI
        ROUND(CAST(tizhong AS DECIMAL(5,2)) / POW(CAST(shengao AS DECIMAL(5,2))/100, 2), 1) AS bmi,
        -- 血压风险等级计算
        CASE
            WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) >= 180 OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 110 THEN '高危'
            WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140 OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 90 THEN '中危'
            ELSE '正常'
        END AS xueya_fengxian,
        -- 血糖风险等级计算
        CASE
            WHEN CAST(xuetangzhi AS DECIMAL(4,2)) >= 13.9 THEN '高危'
            WHEN CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0 THEN '中危'
            ELSE '正常'
        END AS xuetang_fengxian,
        -- 综合风险等级
        CASE
            WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) >= 180 OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 110 OR CAST(xuetangzhi AS DECIMAL(4,2)) >= 13.9 THEN '高危'
            WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140 OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 90 OR CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0 THEN '中危'
            ELSE '正常'
        END AS zonghe_fengxian,
        addtime
    FROM jiankangshuju;
    """
    try:
        execute_sql(sql)
        print("[OK] 创建分析视图 v_jiankangfenxi 成功")
    except Exception as e:
        print(f"[WARN] 创建分析视图失败: {e}")
        # 如果视图已存在，尝试替换
        try:
            execute_sql("DROP VIEW IF EXISTS v_jiankangfenxi")
            execute_sql(sql)
            print("[OK] 重建分析视图 v_jiankangfenxi 成功")
        except Exception as e2:
            print(f"[ERROR] 重建分析视图失败: {e2}")

def create_indexes():
    """创建索引"""
    indexes = [
        # (索引名, SQL语句)
        ("idx_huanzhe_shijian", "ALTER TABLE jiankangshuju ADD INDEX idx_huanzhe_shijian (huanzhe, addtime);"),
        ("idx_shijian", "ALTER TABLE jiankangshuju ADD INDEX idx_shijian (addtime);"),
        ("idx_xueya", "ALTER TABLE jiankangshuju ADD INDEX idx_xueya (xueyashousuoya, xueyashuzhangya);"),
        ("idx_xuetang", "ALTER TABLE jiankangshuju ADD INDEX idx_xuetang (xuetangzhi);"),
        ("idx_huanzhe", "ALTER TABLE jiankangshuju ADD INDEX idx_huanzhe (huanzhe);"),
    ]

    for index_name, sql in indexes:
        try:
            # 先检查索引是否已存在
            check_sql = f"""
            SELECT COUNT(*) FROM information_schema.statistics
            WHERE table_schema = DATABASE()
            AND table_name = 'jiankangshuju'
            AND index_name = '{index_name}'
            """
            with connection.cursor() as cursor:
                cursor.execute(check_sql)
                exists = cursor.fetchone()[0] > 0

            if not exists:
                execute_sql(sql)
                print(f"[OK] 创建索引 {index_name} 成功")
            else:
                print(f"[OK] 索引 {index_name} 已存在，跳过")
        except Exception as e:
            print(f"[WARN] 创建索引 {index_name} 失败: {e}")

def create_precomputed_table():
    """创建预计算表（患者风险评估表）"""
    # 先删除已存在的表（如果存在）
    drop_sql = "DROP TABLE IF EXISTS huanzhe_fengxian_pinggu;"
    execute_sql(drop_sql)

    create_sql = """
    -- 患者风险评估表（每天更新）
    CREATE TABLE huanzhe_fengxian_pinggu (
        id INT AUTO_INCREMENT PRIMARY KEY,
        huanzhe VARCHAR(50) NOT NULL,
        xingming VARCHAR(50),
        zonghe_fengxian ENUM('高危', '中危', '正常') DEFAULT '正常',
        fengxian_fen INT DEFAULT 0,
        zuixin_shousuoya DECIMAL(5,1),
        zuixin_xueyashuzhangya DECIMAL(5,1),
        zuixin_xuetang DECIMAL(4,2),
        zuixin_bmi DECIMAL(5,2),
        xueya_dabiaolv DECIMAL(5,2),  -- 血压达标率（最近10次）
        xuetang_dabiaolv DECIMAL(5,2), -- 血糖达标率（最近10次）
        jilu_shu INT,  -- 总记录数
        zuihou_gengxin DATE,  -- 最后记录日期
        gengxin_shijian TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        UNIQUE INDEX idx_unique_huanzhe (huanzhe),
        INDEX idx_fengxian (zonghe_fengxian),
        INDEX idx_fengxian_fen (fengxian_fen DESC)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='患者风险评估预计算表';
    """

    try:
        execute_sql(create_sql)
        print("[OK] 创建预计算表 huanzhe_fengxian_pinggu 成功")
    except Exception as e:
        print(f"[ERROR] 创建预计算表失败: {e}")

def create_blood_pressure_view():
    """创建血压分析专用视图"""
    sql = """
    CREATE OR REPLACE VIEW v_xueya_fenxi AS
    SELECT
        huanzhe,
        xingming,
        CAST(xueyashousuoya AS DECIMAL(5,1)) AS shousuoya,
        CAST(xueyashuzhangya AS DECIMAL(5,1)) AS shuzhangya,
        DATE(addtime) AS riqi,
        HOUR(addtime) AS shijian,
        addtime,
        CASE
            WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140 OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 90 THEN '异常'
            ELSE '正常'
        END AS zhuangtai
    FROM jiankangshuju
    WHERE xueyashousuoya IS NOT NULL AND xueyashousuoya != ''
    ORDER BY huanzhe, addtime;
    """
    try:
        execute_sql(sql)
        print("[OK] 创建血压分析视图 v_xueya_fenxi 成功")
    except Exception as e:
        print(f"[WARN] 创建血压分析视图失败: {e}")

def create_glucose_view():
    """创建血糖分析专用视图"""
    sql = """
    CREATE OR REPLACE VIEW v_xuetang_fenxi AS
    SELECT
        huanzhe,
        xingming,
        CAST(xuetangzhi AS DECIMAL(4,2)) AS xuetang,
        DATE(addtime) AS riqi,
        addtime,
        CASE
            WHEN CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0 THEN '异常'
            ELSE '正常'
        END AS zhuangtai
    FROM jiankangshuju
    WHERE xuetangzhi IS NOT NULL AND xuetangzhi != ''
    ORDER BY huanzhe, addtime;
    """
    try:
        execute_sql(sql)
        print("[OK] 创建血糖分析视图 v_xuetang_fenxi 成功")
    except Exception as e:
        print(f"[WARN] 创建血糖分析视图失败: {e}")

def main():
    """主函数"""
    print("开始数据库优化...")

    # 1. 创建索引
    print("\n1. 创建索引...")
    create_indexes()

    # 2. 创建分析视图
    print("\n2. 创建分析视图...")
    create_analysis_view()
    create_blood_pressure_view()
    create_glucose_view()

    # 3. 创建预计算表
    print("\n3. 创建预计算表...")
    create_precomputed_table()

    print("\n[OK] 数据库优化完成！")

if __name__ == "__main__":
    main()