-- 医疗健康数据分析系统 - SQL优化脚本
-- 创建时间: 2026-04-17
-- 目的: 创建分析视图、索引、预计算表以提高查询性能

-- ============================================
-- 1. 创建分析视图 v_jiankangfenxi
-- ============================================
DROP VIEW IF EXISTS v_jiankangfenxi;

CREATE VIEW v_jiankangfenxi AS
SELECT
    id,
    huanzhe,
    xingming,
    xingbie,
    nianling,
    shengao,
    tizhong,
    -- 转换血压为数值类型
    CASE
        WHEN xueyashousuoya REGEXP '^[0-9]+(\.[0-9]+)?$' THEN CAST(xueyashousuoya AS DECIMAL(5,1))
        ELSE NULL
    END AS xueyashousuoya_num,
    CASE
        WHEN xueyashuzhangya REGEXP '^[0-9]+(\.[0-9]+)?$' THEN CAST(xueyashuzhangya AS DECIMAL(5,1))
        ELSE NULL
    END AS xueyashuzhangya_num,
    -- 转换血糖为数值类型
    CASE
        WHEN xuetangzhi REGEXP '^[0-9]+(\.[0-9]+)?$' THEN CAST(xuetangzhi AS DECIMAL(4,2))
        ELSE NULL
    END AS xuetangzhi_num,
    -- 计算BMI (体重kg / (身高m)^2)
    CASE
        WHEN tizhong REGEXP '^[0-9]+(\.[0-9]+)?$' AND shengao REGEXP '^[0-9]+(\.[0-9]+)?$'
             AND CAST(shengao AS DECIMAL(5,2)) > 0
        THEN ROUND(CAST(tizhong AS DECIMAL(5,2)) / POW(CAST(shengao AS DECIMAL(5,2))/100, 2), 1)
        ELSE NULL
    END AS bmi,
    -- 血压风险等级计算
    CASE
        WHEN xueyashousuoya REGEXP '^[0-9]+(\.[0-9]+)?$' AND CAST(xueyashousuoya AS DECIMAL(5,1)) >= 180 THEN '高危'
        WHEN xueyashousuoya REGEXP '^[0-9]+(\.[0-9]+)?$' AND CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140 THEN '中危'
        WHEN xueyashousuoya REGEXP '^[0-9]+(\.[0-9]+)?$' AND CAST(xueyashousuoya AS DECIMAL(5,1)) >= 0 THEN '正常'
        ELSE '未知'
    END AS xueya_fengxian,
    -- 血糖风险等级计算
    CASE
        WHEN xuetangzhi REGEXP '^[0-9]+(\.[0-9]+)?$' AND CAST(xuetangzhi AS DECIMAL(4,2)) >= 11.1 THEN '高危'
        WHEN xuetangzhi REGEXP '^[0-9]+(\.[0-9]+)?$' AND CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0 THEN '中危'
        WHEN xuetangzhi REGEXP '^[0-9]+(\.[0-9]+)?$' AND CAST(xuetangzhi AS DECIMAL(4,2)) >= 0 THEN '正常'
        ELSE '未知'
    END AS xuetang_fengxian,
    -- 综合风险评估
    CASE
        WHEN (xueyashousuoya REGEXP '^[0-9]+(\.[0-9]+)?$' AND CAST(xueyashousuoya AS DECIMAL(5,1)) >= 180)
             OR (xuetangzhi REGEXP '^[0-9]+(\.[0-9]+)?$' AND CAST(xuetangzhi AS DECIMAL(4,2)) >= 11.1) THEN '高危'
        WHEN (xueyashousuoya REGEXP '^[0-9]+(\.[0-9]+)?$' AND CAST(xueyashousuoya AS DECIMAL(5,1)) >= 140)
             OR (xuetangzhi REGEXP '^[0-9]+(\.[0-9]+)?$' AND CAST(xuetangzhi AS DECIMAL(4,2)) >= 7.0) THEN '中危'
        ELSE '正常'
    END AS zonghe_fengxian,
    xinlv,
    danguchun,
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

-- ============================================
-- 2. 添加索引（如果不存在）
-- ============================================

-- 患者+时间索引（最常用的查询）
-- 先检查索引是否存在
SET @index_name = (SELECT INDEX_NAME FROM INFORMATION_SCHEMA.STATISTICS
                   WHERE TABLE_SCHEMA = DATABASE()
                   AND TABLE_NAME = 'jiankangshuju'
                   AND INDEX_NAME = 'idx_huanzhe_shijian'
                   LIMIT 1);

SET @sql = IF(@index_name IS NULL,
    'ALTER TABLE jiankangshuju ADD INDEX idx_huanzhe_shijian (huanzhe, addtime)',
    'SELECT ''索引 idx_huanzhe_shijian 已存在''');
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 时间索引（趋势分析）
SET @index_name = (SELECT INDEX_NAME FROM INFORMATION_SCHEMA.STATISTICS
                   WHERE TABLE_SCHEMA = DATABASE()
                   AND TABLE_NAME = 'jiankangshuju'
                   AND INDEX_NAME = 'idx_shijian'
                   LIMIT 1);

SET @sql = IF(@index_name IS NULL,
    'ALTER TABLE jiankangshuju ADD INDEX idx_shijian (addtime)',
    'SELECT ''索引 idx_shijian 已存在''');
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 血压索引（异常筛查）
SET @index_name = (SELECT INDEX_NAME FROM INFORMATION_SCHEMA.STATISTICS
                   WHERE TABLE_SCHEMA = DATABASE()
                   AND TABLE_NAME = 'jiankangshuju'
                   AND INDEX_NAME = 'idx_xueya'
                   LIMIT 1);

SET @sql = IF(@index_name IS NULL,
    'ALTER TABLE jiankangshuju ADD INDEX idx_xueya (xueyashousuoya, xueyashuzhangya)',
    'SELECT ''索引 idx_xueya 已存在''');
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- 血糖索引
SET @index_name = (SELECT INDEX_NAME FROM INFORMATION_SCHEMA.STATISTICS
                   WHERE TABLE_SCHEMA = DATABASE()
                   AND TABLE_NAME = 'jiankangshuju'
                   AND INDEX_NAME = 'idx_xuetang'
                   LIMIT 1);

SET @sql = IF(@index_name IS NULL,
    'ALTER TABLE jiankangshuju ADD INDEX idx_xuetang (xuetangzhi)',
    'SELECT ''索引 idx_xuetang 已存在''');
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- ============================================
-- 3. 创建预计算表（患者风险评估表）
-- ============================================
DROP TABLE IF EXISTS huanzhe_fengxian_pinggu;

CREATE TABLE huanzhe_fengxian_pinggu (
    huanzhe VARCHAR(50) PRIMARY KEY,
    xingming VARCHAR(50),
    zonghe_fengxian ENUM('高危', '中危', '正常'),
    fengxian_fen INT,
    zuixin_shousuoya DECIMAL(5,1),
    zuixin_xuetang DECIMAL(4,2),
    xueya_dabiaolv DECIMAL(5,2),  -- 血压达标率
    xuetang_dabiaolv DECIMAL(5,2), -- 血糖达标率
    gengxin_shijian TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_fengxian (zonghe_fengxian),
    INDEX idx_fengxian_fen (fengxian_fen)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='患者风险评估预计算表';

-- ============================================
-- 4. 创建存储过程：更新风险评估表
-- ============================================
DROP PROCEDURE IF EXISTS update_huanzhe_fengxian;

DELIMITER $$

CREATE PROCEDURE update_huanzhe_fengxian()
BEGIN
    DECLARE done INT DEFAULT FALSE;
    DECLARE v_huanzhe VARCHAR(50);
    DECLARE v_xingming VARCHAR(50);
    DECLARE cur CURSOR FOR
        SELECT DISTINCT huanzhe, xingming
        FROM jiankangshuju
        WHERE huanzhe IS NOT NULL AND huanzhe != '';
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

    -- 临时表存储计算结果
    DROP TEMPORARY TABLE IF EXISTS temp_fengxian;
    CREATE TEMPORARY TABLE temp_fengxian (
        huanzhe VARCHAR(50) PRIMARY KEY,
        xingming VARCHAR(50),
        zonghe_fengxian ENUM('高危', '中危', '正常'),
        fengxian_fen INT,
        zuixin_shousuoya DECIMAL(5,1),
        zuixin_xuetang DECIMAL(4,2),
        xueya_dabiaolv DECIMAL(5,2),
        xuetang_dabiaolv DECIMAL(5,2)
    );

    OPEN cur;

    read_loop: LOOP
        FETCH cur INTO v_huanzhe, v_xingming;
        IF done THEN
            LEAVE read_loop;
        END IF;

        -- 计算最新血压和血糖
        SET @shousuoya = (
            SELECT CASE
                WHEN xueyashousuoya REGEXP '^[0-9]+(\.[0-9]+)?$'
                THEN CAST(xueyashousuoya AS DECIMAL(5,1))
                ELSE NULL
            END
            FROM jiankangshuju
            WHERE huanzhe = v_huanzhe
            AND xueyashousuoya IS NOT NULL
            AND xueyashousuoya != ''
            ORDER BY addtime DESC
            LIMIT 1
        );

        SET @xuetang = (
            SELECT CASE
                WHEN xuetangzhi REGEXP '^[0-9]+(\.[0-9]+)?$'
                THEN CAST(xuetangzhi AS DECIMAL(4,2))
                ELSE NULL
            END
            FROM jiankangshuju
            WHERE huanzhe = v_huanzhe
            AND xuetangzhi IS NOT NULL
            AND xuetangzhi != ''
            ORDER BY addtime DESC
            LIMIT 1
        );

        -- 计算血压达标率（收缩压 < 140）
        SET @xueya_dabiao = (
            SELECT COUNT(*)
            FROM jiankangshuju
            WHERE huanzhe = v_huanzhe
            AND xueyashousuoya REGEXP '^[0-9]+(\.[0-9]+)?$'
            AND CAST(xueyashousuoya AS DECIMAL(5,1)) < 140
        );

        SET @xueya_total = (
            SELECT COUNT(*)
            FROM jiankangshuju
            WHERE huanzhe = v_huanzhe
            AND xueyashousuoya REGEXP '^[0-9]+(\.[0-9]+)?$'
        );

        SET @xueya_dabiaolv = IF(@xueya_total > 0, ROUND(@xueya_dabiao * 100.0 / @xueya_total, 2), 0);

        -- 计算血糖达标率（空腹血糖 < 7.0）
        SET @xuetang_dabiao = (
            SELECT COUNT(*)
            FROM jiankangshuju
            WHERE huanzhe = v_huanzhe
            AND xuetangzhi REGEXP '^[0-9]+(\.[0-9]+)?$'
            AND CAST(xuetangzhi AS DECIMAL(4,2)) < 7.0
        );

        SET @xuetang_total = (
            SELECT COUNT(*)
            FROM jiankangshuju
            WHERE huanzhe = v_huanzhe
            AND xuetangzhi REGEXP '^[0-9]+(\.[0-9]+)?$'
        );

        SET @xuetang_dabiaolv = IF(@xuetang_total > 0, ROUND(@xuetang_dabiao * 100.0 / @xuetang_total, 2), 0);

        -- 计算风险等级
        SET @fengxian = '正常';
        SET @fengxian_fen = 0;

        IF @shousuoya IS NOT NULL AND @shousuoya >= 180 THEN
            SET @fengxian = '高危';
            SET @fengxian_fen = 80;
        ELSEIF @shousuoya IS NOT NULL AND @shousuoya >= 140 THEN
            SET @fengxian = '中危';
            SET @fengxian_fen = 50;
        END IF;

        IF @xuetang IS NOT NULL AND @xuetang >= 11.1 THEN
            SET @fengxian = '高危';
            SET @fengxian_fen = GREATEST(@fengxian_fen, 80);
        ELSEIF @xuetang IS NOT NULL AND @xuetang >= 7.0 THEN
            SET @fengxian = IF(@fengxian = '高危', '高危', '中危');
            SET @fengxian_fen = GREATEST(@fengxian_fen, 50);
        END IF;

        -- 插入临时表
        INSERT INTO temp_fengxian (huanzhe, xingming, zonghe_fengxian, fengxian_fen,
                                  zuixin_shousuoya, zuixin_xuetang,
                                  xueya_dabiaolv, xuetang_dabiaolv)
        VALUES (v_huanzhe, v_xingming, @fengxian, @fengxian_fen,
                @shousuoya, @xuetang, @xueya_dabiaolv, @xuetang_dabiaolv)
        ON DUPLICATE KEY UPDATE
            xingming = VALUES(xingming),
            zonghe_fengxian = VALUES(zonghe_fengxian),
            fengxian_fen = VALUES(fengxian_fen),
            zuixin_shousuoya = VALUES(zuixin_shousuoya),
            zuixin_xuetang = VALUES(zuixin_xuetang),
            xueya_dabiaolv = VALUES(xueya_dabiaolv),
            xuetang_dabiaolv = VALUES(xuetang_dabiaolv);

    END LOOP;

    CLOSE cur;

    -- 更新到正式表
    INSERT INTO huanzhe_fengxian_pinggu
        (huanzhe, xingming, zonghe_fengxian, fengxian_fen,
         zuixin_shousuoya, zuixin_xuetang, xueya_dabiaolv, xuetang_dabiaolv)
    SELECT huanzhe, xingming, zonghe_fengxian, fengxian_fen,
           zuixin_shousuoya, zuixin_xuetang, xueya_dabiaolv, xuetang_dabiaolv
    FROM temp_fengxian
    ON DUPLICATE KEY UPDATE
        xingming = VALUES(xingming),
        zonghe_fengxian = VALUES(zonghe_fengxian),
        fengxian_fen = VALUES(fengxian_fen),
        zuixin_shousuoya = VALUES(zuixin_shousuoya),
        zuixin_xuetang = VALUES(zuixin_xuetang),
        xueya_dabiaolv = VALUES(xueya_dabiaolv),
        xuetang_dabiaolv = VALUES(xuetang_dabiaolv),
        gengxin_shijian = CURRENT_TIMESTAMP;

    DROP TEMPORARY TABLE temp_fengxian;

END$$

DELIMITER ;

-- ============================================
-- 5. 创建事件：每天自动更新风险评估
-- ============================================
DROP EVENT IF EXISTS daily_update_fengxian;

CREATE EVENT daily_update_fengxian
ON SCHEDULE EVERY 1 DAY
STARTS (CURRENT_DATE + INTERVAL 1 DAY + INTERVAL 2 HOUR)  -- 每天凌晨2点执行
DO
    CALL update_huanzhe_fengxian();

-- ============================================
-- 6. 立即执行一次风险评估更新
-- ============================================
CALL update_huanzhe_fengxian();

-- ============================================
-- 7. 输出完成信息
-- ============================================
SELECT 'SQL优化完成：视图、索引、预计算表已创建' AS message;