-- =====================================================
-- 医疗健康数据分析系统 - SQL优化脚本
-- 第一阶段：创建视图、索引、预计算表
-- 执行方式：在MySQL中运行此脚本
-- =====================================================

-- 使用数据库（请根据实际情况修改数据库名）
-- USE your_database_name;

-- =====================================================
-- 1. 创建分析视图
-- =====================================================

-- 删除已存在的视图（如果有）
DROP VIEW IF EXISTS v_jiankangfenxi;

-- 创建健康数据分析视图
-- 统一处理数据类型转换，方便查询和分析
CREATE VIEW v_jiankangfenxi AS
SELECT
    id,
    huanzhe,
    xingming,
    xingbie,
    nianling,
    shengao,
    tizhong,
    -- 血压数据转换
    CAST(xueyashousuoya AS DECIMAL(5,1)) AS shousuoya,
    CAST(xueyashuzhangya AS DECIMAL(5,1)) AS shuzhangya,
    -- 心率数据转换
    CAST(xinlv AS DECIMAL(5,0)) AS xinlv_value,
    -- 血糖数据转换
    CAST(xuetangzhi AS DECIMAL(4,2)) AS xuetang_value,
    -- 胆固醇数据转换
    CAST(danguchun AS DECIMAL(5,1)) AS danguchun_value,
    -- 计算BMI（体重kg / 身高m²）
    CASE
        WHEN shengao IS NOT NULL AND tizhong IS NOT NULL
             AND CAST(shengao AS DECIMAL(5,2)) > 0
        THEN ROUND(CAST(tizhong AS DECIMAL(5,2)) / POW(CAST(shengao AS DECIMAL(5,2))/100, 2), 1)
        ELSE NULL
    END AS bmi,
    -- 血压风险等级计算
    CASE
        WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) >= 180
             OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 110 THEN '高危'
        WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140
             OR CAST(xueyashuzhangya AS DECIMAL(5,1)) >= 90 THEN '中危'
        WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) > 0 THEN '正常'
        ELSE '未知'
    END AS xueya_fengxian,
    -- 血糖风险等级计算
    CASE
        WHEN CAST(xuetangzhi AS DECIMAL(4,2)) >= 11.1 THEN '高危'
        WHEN CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0 THEN '中危'
        WHEN CAST(xuetangzhi AS DECIMAL(4,2)) >= 6.1 THEN '注意'
        WHEN CAST(xuetangzhi AS DECIMAL(4,2)) > 0 THEN '正常'
        ELSE '未知'
    END AS xuetang_fengxian,
    -- BMI评估
    CASE
        WHEN CAST(tizhong AS DECIMAL(5,2)) IS NOT NULL
             AND CAST(shengao AS DECIMAL(5,2)) > 0 THEN
            CASE
                WHEN CAST(tizhong AS DECIMAL(5,2)) / POW(CAST(shengao AS DECIMAL(5,2))/100, 2) >= 28 THEN '肥胖'
                WHEN CAST(tizhong AS DECIMAL(5,2)) / POW(CAST(shengao AS DECIMAL(5,2))/100, 2) >= 24 THEN '超重'
                WHEN CAST(tizhong AS DECIMAL(5,2)) / POW(CAST(shengao AS DECIMAL(5,2))/100, 2) >= 18.5 THEN '正常'
                ELSE '偏瘦'
            END
        ELSE '未知'
    END AS bmi_pinggu,
    -- 其他字段
    jiuzhenkeshi,
    jiuzhenleixing,
    jibingleixing,
    xiyanshi,
    yinjiushi,
    yundongpinlv,
    shuimianshizhang,
    guominshi,
    jiazubingshi,
    yiliaofeiyong,
    kangfupingfen,
    addtime
FROM jiankangshuju;


-- =====================================================
-- 2. 创建索引（提高查询性能）
-- =====================================================

-- 检查并创建索引：患者ID + 时间（最常用的查询组合）
-- 用于查询某患者的所有记录，按时间排序
SET @exist_idx := (SELECT COUNT(1) FROM information_schema.statistics
                   WHERE table_schema = DATABASE()
                   AND table_name = 'jiankangshuju'
                   AND index_name = 'idx_huanzhe_shijian');
SET @sql := IF(@exist_idx = 0,
    'ALTER TABLE jiankangshuju ADD INDEX idx_huanzhe_shijian (huanzhe, addtime)',
    'SELECT ''索引 idx_huanzhe_shijian 已存在''');
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 检查并创建索引：时间索引（用于趋势分析）
SET @exist_idx := (SELECT COUNT(1) FROM information_schema.statistics
                   WHERE table_schema = DATABASE()
                   AND table_name = 'jiankangshuju'
                   AND index_name = 'idx_shijian');
SET @sql := IF(@exist_idx = 0,
    'ALTER TABLE jiankangshuju ADD INDEX idx_shijian (addtime)',
    'SELECT ''索引 idx_shijian 已存在''');
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 检查并创建索引：血压索引（用于异常筛查）
SET @exist_idx := (SELECT COUNT(1) FROM information_schema.statistics
                   WHERE table_schema = DATABASE()
                   AND table_name = 'jiankangshuju'
                   AND index_name = 'idx_xueya');
SET @sql := IF(@exist_idx = 0,
    'ALTER TABLE jiankangshuju ADD INDEX idx_xueya (xueyashousuoya, xueyashuzhangya)',
    'SELECT ''索引 idx_xueya 已存在''');
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 检查并创建索引：血糖索引（用于血糖异常筛查）
SET @exist_idx := (SELECT COUNT(1) FROM information_schema.statistics
                   WHERE table_schema = DATABASE()
                   AND table_name = 'jiankangshuju'
                   AND index_name = 'idx_xuetang');
SET @sql := IF(@exist_idx = 0,
    'ALTER TABLE jiankangshuju ADD INDEX idx_xuetang (xuetangzhi)',
    'SELECT ''索引 idx_xuetang 已存在''');
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 检查并创建索引：姓名索引（用于姓名搜索）
SET @exist_idx := (SELECT COUNT(1) FROM information_schema.statistics
                   WHERE table_schema = DATABASE()
                   AND table_name = 'jiankangshuju'
                   AND index_name = 'idx_xingming');
SET @sql := IF(@exist_idx = 0,
    'ALTER TABLE jiankangshuju ADD INDEX idx_xingming (xingming)',
    'SELECT ''索引 idx_xingming 已存在''');
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;


-- =====================================================
-- 3. 创建患者风险评估预计算表（每天更新）
-- =====================================================

-- 删除已存在的表
DROP TABLE IF EXISTS huanzhe_fengxian_pinggu;

-- 创建患者风险评估表
CREATE TABLE huanzhe_fengxian_pinggu (
    id INT AUTO_INCREMENT PRIMARY KEY,
    huanzhe VARCHAR(50) NOT NULL COMMENT '患者ID',
    xingming VARCHAR(50) COMMENT '姓名',
    xingbie VARCHAR(10) COMMENT '性别',
    nianling INT COMMENT '年龄',

    -- 最新测量值
    zuixin_shousuoya DECIMAL(5,1) COMMENT '最新收缩压',
    zuixin_shuzhangya DECIMAL(5,1) COMMENT '最新舒张压',
    zuixin_xuetang DECIMAL(4,2) COMMENT '最新血糖',
    zuixin_xinlv INT COMMENT '最新心率',
    zuixin_bmi DECIMAL(4,1) COMMENT '最新BMI',

    -- 平均值（近30天）
    avg_shousuoya_30d DECIMAL(5,1) COMMENT '30天平均收缩压',
    avg_shuzhangya_30d DECIMAL(5,1) COMMENT '30天平均舒张压',
    avg_xuetang_30d DECIMAL(4,2) COMMENT '30天平均血糖',

    -- 达标率
    xueya_dabiaolv DECIMAL(5,2) COMMENT '血压达标率(%)',
    xuetang_dabiaolv DECIMAL(5,2) COMMENT '血糖达标率(%)',

    -- 风险评估
    zonghe_fengxian ENUM('高危', '中危', '正常') COMMENT '综合风险等级',
    fengxian_fen INT COMMENT '风险评分(0-100)',

    -- 记录统计
    jilu_zongshu INT DEFAULT 0 COMMENT '总记录数',
    zuixin_jilu_shijian DATETIME COMMENT '最新记录时间',

    -- 元数据
    gengxin_shijian TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',

    UNIQUE KEY uk_huanzhe (huanzhe),
    KEY idx_zonghe_fengxian (zonghe_fengxian),
    KEY idx_fengxian_fen (fengxian_fen)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='患者风险评估预计算表';


-- =====================================================
-- 4. 创建存储过程：更新患者风险评估表
-- =====================================================

DROP PROCEDURE IF EXISTS sp_update_huanzhe_fengxian;

DELIMITER //

CREATE PROCEDURE sp_update_huanzhe_fengxian()
BEGIN
    -- 清空并重新计算所有患者的风险评估
    TRUNCATE TABLE huanzhe_fengxian_pinggu;

    INSERT INTO huanzhe_fengxian_pinggu (
        huanzhe,
        xingming,
        xingbie,
        nianling,
        zuixin_shousuoya,
        zuixin_shuzhangya,
        zuixin_xuetang,
        zuixin_xinlv,
        zuixin_bmi,
        avg_shousuoya_30d,
        avg_shuzhangya_30d,
        avg_xuetang_30d,
        xueya_dabiaolv,
        xuetang_dabiaolv,
        zonghe_fengxian,
        fengxian_fen,
        jilu_zongshu,
        zuixin_jilu_shijian
    )
    SELECT
        j.huanzhe,
        j.xingming,
        j.xingbie,
        j.nianling,
        -- 最新值
        CAST(j.xueyashousuoya AS DECIMAL(5,1)) AS zuixin_shousuoya,
        CAST(j.xueyashuzhangya AS DECIMAL(5,1)) AS zuixin_shuzhangya,
        CAST(j.xuetangzhi AS DECIMAL(4,2)) AS zuixin_xuetang,
        CAST(j.xinlv AS SIGNED) AS zuixin_xinlv,
        CASE
            WHEN j.shengao IS NOT NULL AND j.tizhong IS NOT NULL
                 AND CAST(j.shengao AS DECIMAL(5,2)) > 0
            THEN ROUND(CAST(j.tizhong AS DECIMAL(5,2)) / POW(CAST(j.shengao AS DECIMAL(5,2))/100, 2), 1)
            ELSE NULL
        END AS zuixin_bmi,
        -- 30天平均值
        (SELECT ROUND(AVG(CAST(xueyashousuoya AS DECIMAL(5,1))), 1)
         FROM jiankangshuju j2
         WHERE j2.huanzhe = j.huanzhe
         AND j2.addtime >= DATE_SUB(NOW(), INTERVAL 30 DAY)) AS avg_shousuoya_30d,
        (SELECT ROUND(AVG(CAST(xueyashuzhangya AS DECIMAL(5,1))), 1)
         FROM jiankangshuju j2
         WHERE j2.huanzhe = j.huanzhe
         AND j2.addtime >= DATE_SUB(NOW(), INTERVAL 30 DAY)) AS avg_shuzhangya_30d,
        (SELECT ROUND(AVG(CAST(xuetangzhi AS DECIMAL(4,2))), 2)
         FROM jiankangshuju j2
         WHERE j2.huanzhe = j.huanzhe
         AND j2.addtime >= DATE_SUB(NOW(), INTERVAL 30 DAY)) AS avg_xuetang_30d,
        -- 血压达标率
        (SELECT ROUND(
            SUM(CASE WHEN CAST(xueyashousuoya AS DECIMAL(5,1)) BETWEEN 90 AND 140
                      AND CAST(xueyashuzhangya AS DECIMAL(5,1)) BETWEEN 60 AND 90
                 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
         FROM jiankangshuju j2
         WHERE j2.huanzhe = j.huanzhe
         AND j2.xueyashousuoya IS NOT NULL) AS xueya_dabiaolv,
        -- 血糖达标率
        (SELECT ROUND(
            SUM(CASE WHEN CAST(xuetangzhi AS DECIMAL(4,2)) BETWEEN 3.9 AND 6.1
                 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
         FROM jiankangshuju j2
         WHERE j2.huanzhe = j.huanzhe
         AND j2.xuetangzhi IS NOT NULL) AS xuetang_dabiaolv,
        -- 综合风险等级
        CASE
            WHEN CAST(j.xueyashousuoya AS DECIMAL(5,1)) >= 180
                 OR CAST(j.xueyashuzhangya AS DECIMAL(5,1)) >= 110
                 OR CAST(j.xuetangzhi AS DECIMAL(4,2)) >= 11.1 THEN '高危'
            WHEN CAST(j.xueyashousuoya AS DECIMAL(5,1)) >= 140
                 OR CAST(j.xueyashuzhangya AS DECIMAL(5,1)) >= 90
                 OR CAST(j.xuetangzhi AS DECIMAL(4,2)) >= 7.0 THEN '中危'
            ELSE '正常'
        END AS zonghe_fengxian,
        -- 风险评分（简化版）
        LEAST(100,
            CASE WHEN CAST(j.xueyashousuoya AS DECIMAL(5,1)) >= 180 THEN 40
                 WHEN CAST(j.xueyashousuoya AS DECIMAL(5,1)) >= 140 THEN 25
                 ELSE 0 END +
            CASE WHEN CAST(j.xuetangzhi AS DECIMAL(4,2)) >= 11.1 THEN 35
                 WHEN CAST(j.xuetangzhi AS DECIMAL(4,2)) >= 7.0 THEN 25
                 ELSE 0 END +
            CASE WHEN CAST(j.xinlv AS SIGNED) > 100 OR CAST(j.xinlv AS SIGNED) < 60 THEN 15 ELSE 0 END +
            CASE WHEN j.shengao IS NOT NULL AND j.tizhong IS NOT NULL
                 AND CAST(j.tizhong AS DECIMAL(5,2)) / POW(CAST(j.shengao AS DECIMAL(5,2))/100, 2) >= 28 THEN 15
                 WHEN j.shengao IS NOT NULL AND j.tizhong IS NOT NULL
                 AND CAST(j.tizhong AS DECIMAL(5,2)) / POW(CAST(j.shengao AS DECIMAL(5,2))/100, 2) >= 24 THEN 8
                 ELSE 0 END
        ) AS fengxian_fen,
        -- 记录统计
        (SELECT COUNT(*) FROM jiankangshuju j2 WHERE j2.huanzhe = j.huanzhe) AS jilu_zongshu,
        j.addtime AS zuixin_jilu_shijian
    FROM jiankangshuju j
    WHERE j.id IN (
        SELECT MAX(id) FROM jiankangshuju GROUP BY huanzhe
    );

    SELECT CONCAT('已更新 ', ROW_COUNT(), ' 个患者的风险评估数据') AS result;
END //

DELIMITER ;


-- =====================================================
-- 5. 创建事件：每日自动更新风险评估表
-- =====================================================

-- 确保事件调度器已开启
SET GLOBAL event_scheduler = ON;

-- 删除已存在的事件
DROP EVENT IF EXISTS evt_daily_fengxian_update;

-- 创建每日更新事件（每天凌晨2点执行）
CREATE EVENT evt_daily_fengxian_update
ON SCHEDULE EVERY 1 DAY
STARTS CONCAT(CURDATE() + INTERVAL 1 DAY, ' 02:00:00')
DO
    CALL sp_update_huanzhe_fengxian();


-- =====================================================
-- 6. 初始执行一次，填充数据
-- =====================================================

CALL sp_update_huanzhe_fengxian();


-- =====================================================
-- 7. 验证脚本
-- =====================================================

-- 验证视图创建
SELECT '视图 v_jiankangfenxi 创建验证' AS check_type;
SELECT COUNT(*) AS view_records FROM v_jiankangfenxi LIMIT 1;

-- 验证索引创建
SELECT '索引创建验证' AS check_type;
SELECT index_name, column_name
FROM information_schema.statistics
WHERE table_schema = DATABASE()
AND table_name = 'jiankangshuju'
AND index_name LIKE 'idx_%';

-- 验证预计算表
SELECT '预计算表验证' AS check_type;
SELECT COUNT(*) AS patient_count,
       SUM(CASE WHEN zonghe_fengxian = '高危' THEN 1 ELSE 0 END) AS high_risk,
       SUM(CASE WHEN zonghe_fengxian = '中危' THEN 1 ELSE 0 END) AS medium_risk,
       SUM(CASE WHEN zonghe_fengxian = '正常' THEN 1 ELSE 0 END) AS normal
FROM huanzhe_fengxian_pinggu;

SELECT 'SQL优化脚本执行完成！' AS result;
