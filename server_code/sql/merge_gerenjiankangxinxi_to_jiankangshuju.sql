-- 融合个人健康信息表到健康数据表
-- 1. 将 huanzhe 设为主键（必须是唯一且非空）
-- 2. 添加 gerenjiankangxinxi 独有的字段：xuezhi, maibo, bushu

-- 先删除旧的外键约束（如果存在的话需要先删除）
-- 由于更改主键比较复杂，这里提供两种方案：

-- ========== 方案1：完全重建表（推荐，数据量大时需谨慎）==========
-- 备份原表数据
-- DROP TABLE IF EXISTS jiankangshuju_backup;
-- CREATE TABLE jiankangshuju_backup AS SELECT * FROM jiankangshuju;

-- 删除原表并用新结构重建
-- DROP TABLE IF EXISTS jiankangshuju;
-- CREATE TABLE jiankangshuju (
--     addtime DATETIME,
--     huanzhe VARCHAR(255) PRIMARY KEY,
--     xingming VARCHAR(255),
--     xingbie VARCHAR(255),
--     nianling VARCHAR(255),
--     shengao VARCHAR(255),
--     tizhong VARCHAR(255),
--     xueyashousuoya VARCHAR(255),
--     xueyashuzhangya VARCHAR(255),
--     xinlv INT,
--     xuetangzhi INT,
--     danguchun INT,
--     jiuzhenkeshi VARCHAR(255),
--     jiuzhenleixing VARCHAR(255),
--     jibingleixing VARCHAR(255),
--     xiyanshi VARCHAR(255),
--     yinjiushi VARCHAR(255),
--     yundongpinlv VARCHAR(255),
--     shuimianshizhang VARCHAR(255),
--     guominshi VARCHAR(255),
--     jiazubingshi VARCHAR(255),
--     yiliaofeiyong VARCHAR(255),
--     kangfupingfen FLOAT,
--     zhuanjia_id VARCHAR(255),
--     zhuanjia_name VARCHAR(255),
--     xuezhi VARCHAR(255),
--     maibo VARCHAR(255),
--     bushu VARCHAR(255)
-- );

-- 从备份恢复数据（注意：需要确保huanzhe唯一）
-- INSERT INTO jiankangshuju (addtime, huanzhe, xingming, xingbie, nianling, shengao, tizhong, xueyashousuoya, xueyashuzhangya, xinlv, xuetangzhi, danguchun, jiuzhenkeshi, jiuzhenleixing, jibingleixing, xiyanshi, yinjiushi, yundongpinlv, shuimianshizhang, guominshi, jiazubingshi, yiliaofeiyong, kangfupingfen, zhuanjia_id, zhuanjia_name)
-- SELECT addtime, huanzhe, xingming, xingbie, nianling, shengao, tizhong, xueyashousuoya, xueyashuzhangya, xinlv, xuetangzhi, danguchun, jiuzhenkeshi, jiuzhenleixing, jibingleixing, xiyanshi, yinjiushi, yundongpinlv, shuimianshizhang, guominshi, jiazubingshi, yiliaofeiyong, kangfupingfen, zhuanjia_id, zhuanjia_name FROM jiankangshuju_backup;

-- ========== 方案2：直接添加字段并修改主键（较简单）==========

-- 1. 添加新字段
ALTER TABLE jiankangshuju ADD COLUMN IF NOT EXISTS xuezhi VARCHAR(255) COMMENT '血脂';
ALTER TABLE jiankangshuju ADD COLUMN IF NOT EXISTS maibo VARCHAR(255) COMMENT '脉搏';
ALTER TABLE jiankangshuju ADD COLUMN IF NOT EXISTS bushu VARCHAR(255) COMMENT '步数';

-- 2. 将 huanzhe 设置为唯一非空（为变主键做准备）
-- 先清理数据，确保 huanzhe 唯一
-- 如果有重复的 huanzhe，需要先处理（比如删除或合并）
-- DELETE FROM jiankangshuju WHERE id NOT IN (SELECT MAX(id) FROM jiankangshuju GROUP BY huanzhe);

-- 3. 设置 huanzhe 为 NOT NULL 和 UNIQUE
ALTER TABLE jiankangshuju MODIFY COLUMN huanzhe VARCHAR(255) NOT NULL UNIQUE;

-- 4. 更改主键（如果有自增id的话，需要先删除自增属性）
ALTER TABLE jiankangshuju DROP PRIMARY KEY;
ALTER TABLE jiankangshuju ADD PRIMARY KEY (huanzhe);

-- ========== 数据迁移：从 gerenjiankangxinxi 合并到 jiankangshuju ==========
-- 如果 gerenjiankangxinxi 表中有数据需要迁移
-- INSERT INTO jiankangshuju (huanzhe, xingming, xingbie, nianling, xuezhi, xuetang, xueya, maibo, tizhong, xinlv, bushu, shuimianshizhang, addtime)
-- SELECT yonghuzhanghao, yonghuxingming, xingbie, nianling, xuezhi, xuetang, xueya, maibo, tizhong, xinlv, bushu, shuimianshizhang, jilushijian
-- FROM gerenjiankangxinxi
-- WHERE yonghuzhanghao IS NOT NULL
-- ON DUPLICATE KEY UPDATE
--     xingming = VALUES(xingming),
--     xingbie = VALUES(xingbie),
--     nianling = VALUES(nianling),
--     xuezhi = VALUES(xuezhi),
--     maibo = VALUES(maibo),
--     tizhong = VALUES(tizhong),
--     xinlv = VALUES(xinlv),
--     bushu = VALUES(bushu),
--     shuimianshizhang = VALUES(shuimianshizhang);

-- ========== 可选：删除 gerenjiankangxinxi 表 ==========
-- DROP TABLE IF EXISTS gerenjiankangxinxi;
