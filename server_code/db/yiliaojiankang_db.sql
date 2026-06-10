/*
 Navicat Premium Data Transfer

 Source Server         : localhost_3306
 Source Server Type    : MySQL
 Source Server Version : 50726
 Source Host           : localhost:3306
 Source Schema         : cl378510265

 Target Server Type    : MySQL
 Target Server Version : 50726
 File Encoding         : 65001

 Date: 24/04/2026 12:01:12
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for auth_group
-- ----------------------------
DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE `auth_group`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `name`(`name`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 1 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for auth_group_permissions
-- ----------------------------
DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE `auth_group_permissions`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_group_permissions_group_id_permission_id_0cd325b0_uniq`(`group_id`, `permission_id`) USING BTREE,
  INDEX `auth_group_permissions_group_id_b120cbf9`(`group_id`) USING BTREE,
  INDEX `auth_group_permissions_permission_id_84c5c92e`(`permission_id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 1 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Fixed;

-- ----------------------------
-- Table structure for auth_permission
-- ----------------------------
DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE `auth_permission`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_permission_content_type_id_codename_01ab375a_uniq`(`content_type_id`, `codename`) USING BTREE,
  INDEX `auth_permission_content_type_id_2f476e4b`(`content_type_id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 109 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_permission
-- ----------------------------
INSERT INTO `auth_permission` VALUES (1, 'Can add log entry', 1, 'add_logentry');
INSERT INTO `auth_permission` VALUES (2, 'Can change log entry', 1, 'change_logentry');
INSERT INTO `auth_permission` VALUES (3, 'Can delete log entry', 1, 'delete_logentry');
INSERT INTO `auth_permission` VALUES (4, 'Can view log entry', 1, 'view_logentry');
INSERT INTO `auth_permission` VALUES (5, 'Can add permission', 2, 'add_permission');
INSERT INTO `auth_permission` VALUES (6, 'Can change permission', 2, 'change_permission');
INSERT INTO `auth_permission` VALUES (7, 'Can delete permission', 2, 'delete_permission');
INSERT INTO `auth_permission` VALUES (8, 'Can view permission', 2, 'view_permission');
INSERT INTO `auth_permission` VALUES (9, 'Can add group', 3, 'add_group');
INSERT INTO `auth_permission` VALUES (10, 'Can change group', 3, 'change_group');
INSERT INTO `auth_permission` VALUES (11, 'Can delete group', 3, 'delete_group');
INSERT INTO `auth_permission` VALUES (12, 'Can view group', 3, 'view_group');
INSERT INTO `auth_permission` VALUES (13, 'Can add user', 4, 'add_user');
INSERT INTO `auth_permission` VALUES (14, 'Can change user', 4, 'change_user');
INSERT INTO `auth_permission` VALUES (15, 'Can delete user', 4, 'delete_user');
INSERT INTO `auth_permission` VALUES (16, 'Can view user', 4, 'view_user');
INSERT INTO `auth_permission` VALUES (17, 'Can add content type', 5, 'add_contenttype');
INSERT INTO `auth_permission` VALUES (18, 'Can change content type', 5, 'change_contenttype');
INSERT INTO `auth_permission` VALUES (19, 'Can delete content type', 5, 'delete_contenttype');
INSERT INTO `auth_permission` VALUES (20, 'Can view content type', 5, 'view_contenttype');
INSERT INTO `auth_permission` VALUES (21, 'Can add session', 6, 'add_session');
INSERT INTO `auth_permission` VALUES (22, 'Can change session', 6, 'change_session');
INSERT INTO `auth_permission` VALUES (23, 'Can delete session', 6, 'delete_session');
INSERT INTO `auth_permission` VALUES (24, 'Can view session', 6, 'view_session');
INSERT INTO `auth_permission` VALUES (25, 'Can add 轮播图', 7, 'add_config');
INSERT INTO `auth_permission` VALUES (26, 'Can change 轮播图', 7, 'change_config');
INSERT INTO `auth_permission` VALUES (27, 'Can delete 轮播图', 7, 'delete_config');
INSERT INTO `auth_permission` VALUES (28, 'Can view 轮播图', 7, 'view_config');
INSERT INTO `auth_permission` VALUES (29, 'Can add 菜单', 8, 'add_menu');
INSERT INTO `auth_permission` VALUES (30, 'Can change 菜单', 8, 'change_menu');
INSERT INTO `auth_permission` VALUES (31, 'Can delete 菜单', 8, 'delete_menu');
INSERT INTO `auth_permission` VALUES (32, 'Can view 菜单', 8, 'view_menu');
INSERT INTO `auth_permission` VALUES (33, 'Can add 管理员', 9, 'add_users');
INSERT INTO `auth_permission` VALUES (34, 'Can change 管理员', 9, 'change_users');
INSERT INTO `auth_permission` VALUES (35, 'Can delete 管理员', 9, 'delete_users');
INSERT INTO `auth_permission` VALUES (36, 'Can view 管理员', 9, 'view_users');
INSERT INTO `auth_permission` VALUES (37, 'Can add 公告', 10, 'add_news');
INSERT INTO `auth_permission` VALUES (38, 'Can change 公告', 10, 'change_news');
INSERT INTO `auth_permission` VALUES (39, 'Can delete 公告', 10, 'delete_news');
INSERT INTO `auth_permission` VALUES (40, 'Can view 公告', 10, 'view_news');
INSERT INTO `auth_permission` VALUES (41, 'Can add 社区互动', 11, 'add_forum');
INSERT INTO `auth_permission` VALUES (42, 'Can change 社区互动', 11, 'change_forum');
INSERT INTO `auth_permission` VALUES (43, 'Can delete 社区互动', 11, 'delete_forum');
INSERT INTO `auth_permission` VALUES (44, 'Can view 社区互动', 11, 'view_forum');
INSERT INTO `auth_permission` VALUES (45, 'Can add 论坛类型', 12, 'add_forum_type');
INSERT INTO `auth_permission` VALUES (46, 'Can change 论坛类型', 12, 'change_forum_type');
INSERT INTO `auth_permission` VALUES (47, 'Can delete 论坛类型', 12, 'delete_forum_type');
INSERT INTO `auth_permission` VALUES (48, 'Can view 论坛类型', 12, 'view_forum_type');
INSERT INTO `auth_permission` VALUES (49, 'Can add 论坛举报', 13, 'add_forum_report');
INSERT INTO `auth_permission` VALUES (50, 'Can change 论坛举报', 13, 'change_forum_report');
INSERT INTO `auth_permission` VALUES (51, 'Can delete 论坛举报', 13, 'delete_forum_report');
INSERT INTO `auth_permission` VALUES (52, 'Can view 论坛举报', 13, 'view_forum_report');
INSERT INTO `auth_permission` VALUES (53, 'Can add AI客服', 14, 'add_chat');
INSERT INTO `auth_permission` VALUES (54, 'Can change AI客服', 14, 'change_chat');
INSERT INTO `auth_permission` VALUES (55, 'Can delete AI客服', 14, 'delete_chat');
INSERT INTO `auth_permission` VALUES (56, 'Can view AI客服', 14, 'view_chat');
INSERT INTO `auth_permission` VALUES (57, 'Can add 聊天助手', 15, 'add_chathelper');
INSERT INTO `auth_permission` VALUES (58, 'Can change 聊天助手', 15, 'change_chathelper');
INSERT INTO `auth_permission` VALUES (59, 'Can delete 聊天助手', 15, 'delete_chathelper');
INSERT INTO `auth_permission` VALUES (60, 'Can view 聊天助手', 15, 'view_chathelper');
INSERT INTO `auth_permission` VALUES (61, 'Can add 操作日志', 16, 'add_syslog');
INSERT INTO `auth_permission` VALUES (62, 'Can change 操作日志', 16, 'change_syslog');
INSERT INTO `auth_permission` VALUES (63, 'Can delete 操作日志', 16, 'delete_syslog');
INSERT INTO `auth_permission` VALUES (64, 'Can view 操作日志', 16, 'view_syslog');
INSERT INTO `auth_permission` VALUES (65, 'Can add 弹窗提醒', 17, 'add_popup_remind');
INSERT INTO `auth_permission` VALUES (66, 'Can change 弹窗提醒', 17, 'change_popup_remind');
INSERT INTO `auth_permission` VALUES (67, 'Can delete 弹窗提醒', 17, 'delete_popup_remind');
INSERT INTO `auth_permission` VALUES (68, 'Can view 弹窗提醒', 17, 'view_popup_remind');
INSERT INTO `auth_permission` VALUES (69, 'Can add 敏感词', 18, 'add_sensitive_word');
INSERT INTO `auth_permission` VALUES (70, 'Can change 敏感词', 18, 'change_sensitive_word');
INSERT INTO `auth_permission` VALUES (71, 'Can delete 敏感词', 18, 'delete_sensitive_word');
INSERT INTO `auth_permission` VALUES (72, 'Can view 敏感词', 18, 'view_sensitive_word');
INSERT INTO `auth_permission` VALUES (73, 'Can add 用户', 19, 'add_yonghu');
INSERT INTO `auth_permission` VALUES (74, 'Can change 用户', 19, 'change_yonghu');
INSERT INTO `auth_permission` VALUES (75, 'Can delete 用户', 19, 'delete_yonghu');
INSERT INTO `auth_permission` VALUES (76, 'Can view 用户', 19, 'view_yonghu');
INSERT INTO `auth_permission` VALUES (77, 'Can add 医生', 20, 'add_yisheng');
INSERT INTO `auth_permission` VALUES (78, 'Can change 医生', 20, 'change_yisheng');
INSERT INTO `auth_permission` VALUES (79, 'Can delete 医生', 20, 'delete_yisheng');
INSERT INTO `auth_permission` VALUES (80, 'Can view 医生', 20, 'view_yisheng');
INSERT INTO `auth_permission` VALUES (81, 'Can add 个人健康信息', 21, 'add_gerenjiankangxinxi');
INSERT INTO `auth_permission` VALUES (82, 'Can change 个人健康信息', 21, 'change_gerenjiankangxinxi');
INSERT INTO `auth_permission` VALUES (83, 'Can delete 个人健康信息', 21, 'delete_gerenjiankangxinxi');
INSERT INTO `auth_permission` VALUES (84, 'Can view 个人健康信息', 21, 'view_gerenjiankangxinxi');
INSERT INTO `auth_permission` VALUES (85, 'Can add 健康数据', 22, 'add_jiankangshuju');
INSERT INTO `auth_permission` VALUES (86, 'Can change 健康数据', 22, 'change_jiankangshuju');
INSERT INTO `auth_permission` VALUES (87, 'Can delete 健康数据', 22, 'delete_jiankangshuju');
INSERT INTO `auth_permission` VALUES (88, 'Can view 健康数据', 22, 'view_jiankangshuju');
INSERT INTO `auth_permission` VALUES (89, 'Can add 健康报告', 23, 'add_jiankangbaogao');
INSERT INTO `auth_permission` VALUES (90, 'Can change 健康报告', 23, 'change_jiankangbaogao');
INSERT INTO `auth_permission` VALUES (91, 'Can delete 健康报告', 23, 'delete_jiankangbaogao');
INSERT INTO `auth_permission` VALUES (92, 'Can view 健康报告', 23, 'view_jiankangbaogao');
INSERT INTO `auth_permission` VALUES (93, 'Can add 随访计划', 24, 'add_suifangjihua');
INSERT INTO `auth_permission` VALUES (94, 'Can change 随访计划', 24, 'change_suifangjihua');
INSERT INTO `auth_permission` VALUES (95, 'Can delete 随访计划', 24, 'delete_suifangjihua');
INSERT INTO `auth_permission` VALUES (96, 'Can view 随访计划', 24, 'view_suifangjihua');
INSERT INTO `auth_permission` VALUES (97, 'Can add 体检报告上传', 25, 'add_tijianbaogaoshangchuan');
INSERT INTO `auth_permission` VALUES (98, 'Can change 体检报告上传', 25, 'change_tijianbaogaoshangchuan');
INSERT INTO `auth_permission` VALUES (99, 'Can delete 体检报告上传', 25, 'delete_tijianbaogaoshangchuan');
INSERT INTO `auth_permission` VALUES (100, 'Can view 体检报告上传', 25, 'view_tijianbaogaoshangchuan');
INSERT INTO `auth_permission` VALUES (101, 'Can add 医生分析配置', 26, 'add_doctor_analysis_config');
INSERT INTO `auth_permission` VALUES (102, 'Can change 医生分析配置', 26, 'change_doctor_analysis_config');
INSERT INTO `auth_permission` VALUES (103, 'Can delete 医生分析配置', 26, 'delete_doctor_analysis_config');
INSERT INTO `auth_permission` VALUES (104, 'Can view 医生分析配置', 26, 'view_doctor_analysis_config');
INSERT INTO `auth_permission` VALUES (105, 'Can add 系统提醒', 27, 'add_system_remind');
INSERT INTO `auth_permission` VALUES (106, 'Can change 系统提醒', 27, 'change_system_remind');
INSERT INTO `auth_permission` VALUES (107, 'Can delete 系统提醒', 27, 'delete_system_remind');
INSERT INTO `auth_permission` VALUES (108, 'Can view 系统提醒', 27, 'view_system_remind');

-- ----------------------------
-- Table structure for auth_user
-- ----------------------------
DROP TABLE IF EXISTS `auth_user`;
CREATE TABLE `auth_user`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `password` varchar(128) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `first_name` varchar(150) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `last_name` varchar(150) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `email` varchar(254) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `username`(`username`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 2 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_user
-- ----------------------------
INSERT INTO `auth_user` VALUES (1, 'pbkdf2_sha256$600000$Rjca6a7BSYuSmPwJBqmnpw$NRC2SacJs+cpDDZkYnCf6yyqu/riNPtWjIFZ6Eaf5Hs=', '2026-04-18 14:46:46.232721', 1, 'admin', '', '', 'admin@example.com', 1, 1, '2026-04-18 14:46:31.402892');

-- ----------------------------
-- Table structure for auth_user_groups
-- ----------------------------
DROP TABLE IF EXISTS `auth_user_groups`;
CREATE TABLE `auth_user_groups`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_user_groups_user_id_group_id_94350c0c_uniq`(`user_id`, `group_id`) USING BTREE,
  INDEX `auth_user_groups_user_id_6a12ed8b`(`user_id`) USING BTREE,
  INDEX `auth_user_groups_group_id_97559544`(`group_id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 1 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Fixed;

-- ----------------------------
-- Table structure for auth_user_user_permissions
-- ----------------------------
DROP TABLE IF EXISTS `auth_user_user_permissions`;
CREATE TABLE `auth_user_user_permissions`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq`(`user_id`, `permission_id`) USING BTREE,
  INDEX `auth_user_user_permissions_user_id_a95ead1b`(`user_id`) USING BTREE,
  INDEX `auth_user_user_permissions_permission_id_1fbb5f2c`(`permission_id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 1 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Fixed;

-- ----------------------------
-- Table structure for chat
-- ----------------------------
DROP TABLE IF EXISTS `chat`;
CREATE TABLE `chat`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `adminid` bigint(20) DEFAULT NULL,
  `ask` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `reply` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `isreply` int(11) DEFAULT NULL,
  `admin_table_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `user_table_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `is_read` int(11) DEFAULT NULL,
  `user_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `user_image` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `type` int(11) DEFAULT NULL,
  `userid` bigint(20) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 3 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of chat
-- ----------------------------
INSERT INTO `chat` VALUES (1, '2026-04-18 22:26:47.842540', NULL, '你好\n', NULL, 0, NULL, 'yonghu', 0, 'user001', 'file/touxiang1.jpg', 1, 1);
INSERT INTO `chat` VALUES (2, '2026-04-18 22:26:51.066056', NULL, NULL, '你好！很高兴见到你，有什么我可以帮忙的吗？无论是解答问题、提供建议还是陪你聊天，我都在这里为你服务。', 0, NULL, NULL, 1, '智能助手', NULL, 1, 1);

-- ----------------------------
-- Table structure for chathelper
-- ----------------------------
DROP TABLE IF EXISTS `chathelper`;
CREATE TABLE `chathelper`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `ask` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `reply` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 1 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for config
-- ----------------------------
DROP TABLE IF EXISTS `config`;
CREATE TABLE `config`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `value` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `url` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 4 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of config
-- ----------------------------
INSERT INTO `config` VALUES (1, 'swiper1', 'file/swiperPicture1.jpg', NULL);
INSERT INTO `config` VALUES (2, 'swiper2', 'file/swiperPicture2.jpg', NULL);
INSERT INTO `config` VALUES (3, 'swiper3', 'file/swiperPicture3.jpg', NULL);

-- ----------------------------
-- Table structure for django_admin_log
-- ----------------------------
DROP TABLE IF EXISTS `django_admin_log`;
CREATE TABLE `django_admin_log`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `object_repr` varchar(200) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL,
  `change_message` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `django_admin_log_content_type_id_c4bce8eb`(`content_type_id`) USING BTREE,
  INDEX `django_admin_log_user_id_c564eba6`(`user_id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 1 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for django_content_type
-- ----------------------------
DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE `django_content_type`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `model` varchar(100) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `django_content_type_app_label_model_76bd3d3b_uniq`(`app_label`, `model`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 28 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_content_type
-- ----------------------------
INSERT INTO `django_content_type` VALUES (1, 'admin', 'logentry');
INSERT INTO `django_content_type` VALUES (2, 'auth', 'permission');
INSERT INTO `django_content_type` VALUES (3, 'auth', 'group');
INSERT INTO `django_content_type` VALUES (4, 'auth', 'user');
INSERT INTO `django_content_type` VALUES (5, 'contenttypes', 'contenttype');
INSERT INTO `django_content_type` VALUES (6, 'sessions', 'session');
INSERT INTO `django_content_type` VALUES (7, 'main', 'config');
INSERT INTO `django_content_type` VALUES (8, 'main', 'menu');
INSERT INTO `django_content_type` VALUES (9, 'main', 'users');
INSERT INTO `django_content_type` VALUES (10, 'main', 'news');
INSERT INTO `django_content_type` VALUES (11, 'main', 'forum');
INSERT INTO `django_content_type` VALUES (12, 'main', 'forum_type');
INSERT INTO `django_content_type` VALUES (13, 'main', 'forum_report');
INSERT INTO `django_content_type` VALUES (14, 'main', 'chat');
INSERT INTO `django_content_type` VALUES (15, 'main', 'chathelper');
INSERT INTO `django_content_type` VALUES (16, 'main', 'syslog');
INSERT INTO `django_content_type` VALUES (17, 'main', 'popup_remind');
INSERT INTO `django_content_type` VALUES (18, 'main', 'sensitive_word');
INSERT INTO `django_content_type` VALUES (19, 'main', 'yonghu');
INSERT INTO `django_content_type` VALUES (20, 'main', 'yisheng');
INSERT INTO `django_content_type` VALUES (21, 'main', 'gerenjiankangxinxi');
INSERT INTO `django_content_type` VALUES (22, 'main', 'jiankangshuju');
INSERT INTO `django_content_type` VALUES (23, 'main', 'jiankangbaogao');
INSERT INTO `django_content_type` VALUES (24, 'main', 'suifangjihua');
INSERT INTO `django_content_type` VALUES (25, 'main', 'tijianbaogaoshangchuan');
INSERT INTO `django_content_type` VALUES (26, 'main', 'doctor_analysis_config');
INSERT INTO `django_content_type` VALUES (27, 'main', 'system_remind');

-- ----------------------------
-- Table structure for django_migrations
-- ----------------------------
DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE `django_migrations`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `name` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 20 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_migrations
-- ----------------------------
INSERT INTO `django_migrations` VALUES (1, 'contenttypes', '0001_initial', '2026-04-18 14:42:46.480543');
INSERT INTO `django_migrations` VALUES (2, 'auth', '0001_initial', '2026-04-18 14:42:46.767001');
INSERT INTO `django_migrations` VALUES (3, 'admin', '0001_initial', '2026-04-18 14:42:46.858381');
INSERT INTO `django_migrations` VALUES (4, 'admin', '0002_logentry_remove_auto_add', '2026-04-18 14:42:46.872821');
INSERT INTO `django_migrations` VALUES (5, 'admin', '0003_logentry_add_action_flag_choices', '2026-04-18 14:42:46.885322');
INSERT INTO `django_migrations` VALUES (6, 'contenttypes', '0002_remove_content_type_name', '2026-04-18 14:42:46.961482');
INSERT INTO `django_migrations` VALUES (7, 'auth', '0002_alter_permission_name_max_length', '2026-04-18 14:42:46.984986');
INSERT INTO `django_migrations` VALUES (8, 'auth', '0003_alter_user_email_max_length', '2026-04-18 14:42:47.008793');
INSERT INTO `django_migrations` VALUES (9, 'auth', '0004_alter_user_username_opts', '2026-04-18 14:42:47.021786');
INSERT INTO `django_migrations` VALUES (10, 'auth', '0005_alter_user_last_login_null', '2026-04-18 14:42:47.046049');
INSERT INTO `django_migrations` VALUES (11, 'auth', '0006_require_contenttypes_0002', '2026-04-18 14:42:47.048198');
INSERT INTO `django_migrations` VALUES (12, 'auth', '0007_alter_validators_add_error_messages', '2026-04-18 14:42:47.056444');
INSERT INTO `django_migrations` VALUES (13, 'auth', '0008_alter_user_username_max_length', '2026-04-18 14:42:47.079874');
INSERT INTO `django_migrations` VALUES (14, 'auth', '0009_alter_user_last_name_max_length', '2026-04-18 14:42:47.099111');
INSERT INTO `django_migrations` VALUES (15, 'auth', '0010_alter_group_name_max_length', '2026-04-18 14:42:47.121777');
INSERT INTO `django_migrations` VALUES (16, 'auth', '0011_update_proxy_permissions', '2026-04-18 14:42:47.151712');
INSERT INTO `django_migrations` VALUES (17, 'auth', '0012_alter_user_first_name_max_length', '2026-04-18 14:42:47.173257');
INSERT INTO `django_migrations` VALUES (18, 'sessions', '0001_initial', '2026-04-18 14:42:47.193685');
INSERT INTO `django_migrations` VALUES (19, 'main', '0001_initial', '2026-04-18 14:54:18.311215');

-- ----------------------------
-- Table structure for django_session
-- ----------------------------
DROP TABLE IF EXISTS `django_session`;
CREATE TABLE `django_session`  (
  `session_key` varchar(40) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `session_data` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`) USING BTREE,
  INDEX `django_session_expire_date_a5c62663`(`expire_date`) USING BTREE
) ENGINE = MyISAM CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for doctor_analysis_config
-- ----------------------------
DROP TABLE IF EXISTS `doctor_analysis_config`;
CREATE TABLE `doctor_analysis_config`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `doctor_id` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `config_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `config_type` varchar(50) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `is_default` varchar(10) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `blood_pressure_systolic_min` double DEFAULT NULL,
  `blood_pressure_systolic_max` double DEFAULT NULL,
  `blood_pressure_diastolic_min` double DEFAULT NULL,
  `blood_pressure_diastolic_max` double DEFAULT NULL,
  `blood_sugar_fasting_min` double DEFAULT NULL,
  `blood_sugar_fasting_max` double DEFAULT NULL,
  `bmi_min` double DEFAULT NULL,
  `bmi_max` double DEFAULT NULL,
  `heart_rate_min` double DEFAULT NULL,
  `heart_rate_max` double DEFAULT NULL,
  `cholesterol_max` double DEFAULT NULL,
  `risk_weight_age` double DEFAULT NULL,
  `risk_weight_bmi` double DEFAULT NULL,
  `risk_weight_blood_pressure` double DEFAULT NULL,
  `risk_weight_blood_sugar` double DEFAULT NULL,
  `risk_weight_cholesterol` double DEFAULT NULL,
  `risk_weight_family_history` double DEFAULT NULL,
  `risk_weight_smoking` double DEFAULT NULL,
  `trend_period_short` int(11) DEFAULT NULL,
  `trend_period_medium` int(11) DEFAULT NULL,
  `trend_period_long` int(11) DEFAULT NULL,
  `anomaly_threshold_mild` double DEFAULT NULL,
  `anomaly_threshold_moderate` double DEFAULT NULL,
  `anomaly_threshold_severe` double DEFAULT NULL,
  `other_config` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `description` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 1 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for forum
-- ----------------------------
DROP TABLE IF EXISTS `forum`;
CREATE TABLE `forum`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `title` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `content` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `parentid` bigint(20) DEFAULT NULL,
  `userid` bigint(20) NOT NULL,
  `username` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `avatarurl` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `isdone` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `is_top` int(11) DEFAULT NULL,
  `top_time` datetime(6) DEFAULT NULL,
  `type_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `cover` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `is_anonymous` int(11) DEFAULT NULL,
  `is_del` int(11) DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 5 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of forum
-- ----------------------------
INSERT INTO `forum` VALUES (1, '2026-04-19 16:55:28.000000', 'Health Tip 1', 'Content for health tip 1', 0, 1, 'user001', NULL, 'open', 0, NULL, 'Health', NULL, 0, 0);
INSERT INTO `forum` VALUES (2, '2026-04-19 16:55:34.000000', 'Diet Tip 2', 'Content for diet tip 2', 0, 1, 'user001', NULL, 'open', 0, NULL, 'Disease', NULL, 0, 0);
INSERT INTO `forum` VALUES (3, '2026-04-19 16:55:34.000000', 'Exercise Tip 3', 'Content for exercise tip 3', 0, 1, 'user001', NULL, 'open', 0, NULL, 'Fitness', NULL, 0, 0);
INSERT INTO `forum` VALUES (4, '2026-04-19 17:04:08.982563', '啊啊啊', '<p>啊倒萨大大啊</p>', 0, 1, 'user001', 'file/touxiang1.jpg', '开放', 0, NULL, 'Fitness', 'file/1776589445655.png', 0, 0);

-- ----------------------------
-- Table structure for forum_report
-- ----------------------------
DROP TABLE IF EXISTS `forum_report`;
CREATE TABLE `forum_report`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `forum_id` bigint(20) DEFAULT NULL,
  `title` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `report_userid` bigint(20) NOT NULL,
  `report_username` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `reported_userid` bigint(20) NOT NULL,
  `reported_username` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `reason` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `images` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `suggestion` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `status` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `report_type` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `userid` bigint(20) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 5 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of forum_report
-- ----------------------------
INSERT INTO `forum_report` VALUES (1, '2026-04-19 16:55:34.000000', 1, 'Health Tip 1', 1, 'user001', 2, 'user002', 'Wrong info', NULL, 'Please remove', 'pending', 'Post Report', 1);
INSERT INTO `forum_report` VALUES (2, '2026-04-19 16:55:34.000000', 2, 'Diet Tip 2', 1, 'user001', 3, 'user003', 'Spam content', NULL, 'Please handle', 'pending', 'Post Report', 1);
INSERT INTO `forum_report` VALUES (3, '2026-04-19 17:12:23.223075', 0, '', 0, '', 123, '', '阿萨大大大', '', '', '待处理', '主题帖举报', 1);
INSERT INTO `forum_report` VALUES (4, '2026-04-19 17:13:33.599079', 0, '钱钱钱', 0, '', 0, '', '啊大大大撒', '', '阿萨大大', '待处理', '主题帖举报', 1);

-- ----------------------------
-- Table structure for forum_type
-- ----------------------------
DROP TABLE IF EXISTS `forum_type`;
CREATE TABLE `forum_type`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `type_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 4 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of forum_type
-- ----------------------------
INSERT INTO `forum_type` VALUES (1, '2026-04-19 17:03:23.000000', 'Health');
INSERT INTO `forum_type` VALUES (2, '2026-04-19 17:03:23.000000', 'Disease');
INSERT INTO `forum_type` VALUES (3, '2026-04-19 17:03:23.000000', 'Fitness');

-- ----------------------------
-- Table structure for gerenjiankangxinxi
-- ----------------------------
DROP TABLE IF EXISTS `gerenjiankangxinxi`;
CREATE TABLE `gerenjiankangxinxi`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `yonghuzhanghao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `yonghuxingming` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xingbie` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `nianling` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xuezhi` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xuetang` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `xueya` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `maibo` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `tizhong` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xinlv` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `bushu` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `shuimianshizhang` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `zhanghao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xingming` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `jilushijian` datetime(6) DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 31 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of gerenjiankangxinxi
-- ----------------------------
INSERT INTO `gerenjiankangxinxi` VALUES (1, '2026-04-18 15:02:52.304001', 'user001', '张三', '男', '35', '偏高', '5.8', '120/80', '72', '70', '72', '8000', '7', 'user001', '张三', '2026-04-18 15:02:52.304001');
INSERT INTO `gerenjiankangxinxi` VALUES (2, '2026-04-18 15:02:52.304001', 'user002', '李娜', '女', '28', '正常', '4.5', '110/70', '68', '55', '68', '6000', '8', 'user002', '李娜', '2026-04-18 15:02:52.304001');
INSERT INTO `gerenjiankangxinxi` VALUES (3, '2026-04-18 15:02:52.304001', 'user003', '王明', '男', '45', '偏高', '7.2', '140/90', '85', '85', '85', '10000', '6', 'user003', '王明', '2026-04-18 15:02:52.304001');
INSERT INTO `gerenjiankangxinxi` VALUES (4, '2026-04-24 10:37:34.000000', 'P853', '周艳', '男', '52', '163', '4.3', '123/74', '72', '80', '63', '4003', '5', 'P853', '周艳', '2026-04-24 10:37:34.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (5, '2026-04-24 10:37:35.000000', 'P043', '张强', '男', '29', '165', '4.1', '104/78', '66', '69', '66', '11282', '7', 'P043', '张强', '2026-04-24 10:37:35.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (6, '2026-04-24 10:37:36.000000', 'P772', '杨勇', '男', '67', '159', '4.7', '121/69', '72', '82', '79', '11638', '6', 'P772', '杨勇', '2026-04-24 10:37:36.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (7, '2026-04-24 10:37:37.000000', 'P322', '徐静', '男', '23', '166', '8.9', '154/91', '69', '71', '88', '6414', '5', 'P322', '徐静', '2026-04-24 10:37:37.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (8, '2026-04-24 10:37:39.000000', 'P024', '李秀英', '男', '65', '162', '6.2', '132/88', '74', '70', '60', '12611', '7', 'P024', '李秀英', '2026-04-24 10:37:39.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (9, '2026-04-24 10:37:42.000000', 'P967', '周军', '女', '39', '203', '6.8', '131/89', '61', '63', '87', '10785', '6', 'P967', '周军', '2026-04-24 10:37:42.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (10, '2026-04-24 10:37:43.000000', 'P747', '李强', '女', '56', '188', '4.5', '104/78', '76', '56', '70', '9528', '9', 'P747', '李强', '2026-04-24 10:37:43.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (11, '2026-04-24 10:37:45.000000', 'P569', '陈杰', '女', '58', '164', '6.5', '134/87', '64', '65', '81', '10031', '9', 'P569', '陈杰', '2026-04-24 10:37:45.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (12, '2026-04-24 10:37:46.000000', 'P397', '杨秀兰', '男', '67', '175', '12.7', '160/102', '85', '66', '69', '3811', '9', 'P397', '杨秀兰', '2026-04-24 10:37:46.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (13, '2026-04-24 10:53:47.000000', 'P869', '罗军', '男', '73', '153', '6.3', '139/87', '61', '79', '71', '12766', '7', 'P869', '罗军', '2026-04-24 10:53:47.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (14, '2026-04-24 10:53:47.000000', 'P730', '陈静', '女', '62', '168', '6.0', '101/75', '90', '49', '77', '7929', '9', 'P730', '陈静', '2026-04-24 10:53:47.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (15, '2026-04-24 10:53:50.000000', 'P674', '何秀兰', '男', '50', '180', '6.5', '133/87', '82', '79', '84', '13686', '8', 'P674', '何秀兰', '2026-04-24 10:53:50.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (16, '2026-04-24 10:53:50.000000', 'P064', '陈秀英', '男', '53', '187', '11.0', '170/108', '84', '70', '60', '7338', '6', 'P064', '陈秀英', '2026-04-24 10:53:50.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (17, '2026-04-24 10:53:53.000000', 'P787', '周艳', '男', '25', '165', '6.4', '138/85', '82', '74', '85', '5967', '5', 'P787', '周艳', '2026-04-24 10:53:53.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (18, '2026-04-24 10:53:53.000000', 'P295', '陈伟', '男', '24', '170', '5.8', '102/74', '89', '75', '87', '8768', '5', 'P295', '陈伟', '2026-04-24 10:53:53.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (19, '2026-04-24 10:53:56.000000', 'P465', '孙海', '女', '56', '211', '6.6', '138/88', '66', '51', '69', '14752', '9', 'P465', '孙海', '2026-04-24 10:53:56.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (20, '2026-04-24 10:53:56.000000', 'P836', '杨海', '女', '77', '197', '5.4', '105/65', '65', '48', '74', '13030', '7', 'P836', '杨海', '2026-04-24 10:53:56.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (21, '2026-04-24 10:53:59.000000', 'P648', '张超', '女', '47', '205', '6.7', '133/85', '62', '68', '66', '11948', '7', 'P648', '张超', '2026-04-24 10:53:59.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (22, '2026-04-24 10:54:00.000000', 'P918', '徐磊', '女', '27', '190', '4.7', '102/68', '80', '57', '80', '3779', '8', 'P918', '徐磊', '2026-04-24 10:54:00.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (23, '2026-04-24 10:54:02.000000', 'P754', '罗秀兰', '男', '66', '172', '6.3', '138/86', '82', '75', '77', '7445', '6', 'P754', '罗秀兰', '2026-04-24 10:54:02.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (24, '2026-04-24 10:54:03.000000', 'P540', '陈秀英', '男', '35', '159', '4.6', '126/76', '75', '88', '76', '10018', '8', 'P540', '陈秀英', '2026-04-24 10:54:03.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (25, '2026-04-24 10:54:05.000000', 'P792', '王勇', '女', '32', '162', '6.5', '133/87', '63', '60', '61', '8708', '6', 'P792', '王勇', '2026-04-24 10:54:05.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (26, '2026-04-24 10:54:06.000000', 'P514', '高艳', '男', '37', '175', '10.1', '180/101', '90', '61', '71', '11043', '7', 'P514', '高艳', '2026-04-24 10:54:06.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (27, '2026-04-24 10:54:08.000000', 'P930', '刘洋', '男', '76', '174', '6.1', '137/88', '60', '63', '77', '9070', '8', 'P930', '刘洋', '2026-04-24 10:54:08.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (28, '2026-04-24 10:54:09.000000', 'P006', '周秀兰', '男', '20', '185', '4.1', '121/74', '68', '59', '81', '3164', '8', 'P006', '周秀兰', '2026-04-24 10:54:09.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (29, '2026-04-24 10:54:11.000000', 'P562', '郭洋', '女', '36', '173', '7.0', '136/87', '60', '52', '80', '5853', '5', 'P562', '郭洋', '2026-04-24 10:54:11.000000');
INSERT INTO `gerenjiankangxinxi` VALUES (30, '2026-04-24 10:54:12.000000', 'P772', '黄敏', '男', '77', '210', '4.8', '122/74', '90', '61', '60', '9648', '9', 'P772', '黄敏', '2026-04-24 10:54:12.000000');

-- ----------------------------
-- Table structure for jiankangbaogao
-- ----------------------------
DROP TABLE IF EXISTS `jiankangbaogao`;
CREATE TABLE `jiankangbaogao`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `baogaobianhao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `yonghuzhanghao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `yonghuxingming` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `nianling` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `baogaofujian` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `zhanghao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `fengxiandengji` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `jiankangjianyi` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `fabushijian` datetime(6) DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `baogaobianhao`(`baogaobianhao`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 121 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of jiankangbaogao
-- ----------------------------
INSERT INTO `jiankangbaogao` VALUES (4, '2026-03-20 09:31:42.830014', 'BG20260320001', '1', '张三', '35', NULL, '1', '高风险', '继续保持当前用药方案，定期复查', '2026-03-20 09:31:42.830017');
INSERT INTO `jiankangbaogao` VALUES (5, '2026-03-21 09:31:42.830628', 'BG20260321002', '1', '张三', '35', NULL, '1', '中风险', '注意控制餐后血糖，少食多餐', '2026-03-21 09:31:42.830631');
INSERT INTO `jiankangbaogao` VALUES (6, '2026-03-22 09:31:42.830893', 'BG20260322003', '1', '张三', '35', NULL, '1', '高风险', '建议复查血脂指标', '2026-03-22 09:31:42.830894');
INSERT INTO `jiankangbaogao` VALUES (7, '2026-03-24 09:31:42.831128', 'BG20260324004', '1', '张三', '35', NULL, '1', '低风险', '继续保持当前用药方案，定期复查', '2026-03-24 09:31:42.831129');
INSERT INTO `jiankangbaogao` VALUES (8, '2026-03-26 09:31:42.831457', 'BG20260326005', '1', '张三', '35', NULL, '1', '高风险', '适当放松心情，减少压力', '2026-03-26 09:31:42.831458');
INSERT INTO `jiankangbaogao` VALUES (9, '2026-04-01 09:31:42.831653', 'BG20260401006', '1', '张三', '35', NULL, '1', '低风险', '注意控制餐后血糖，少食多餐', '2026-04-01 09:31:42.831654');
INSERT INTO `jiankangbaogao` VALUES (10, '2026-04-02 09:31:42.832040', 'BG20260402007', '1', '张三', '35', NULL, '1', '高风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-02 09:31:42.832042');
INSERT INTO `jiankangbaogao` VALUES (11, '2026-04-04 09:31:42.832826', 'BG20260404008', '1', '张三', '35', NULL, '1', '低风险', '适当放松心情，减少压力', '2026-04-04 09:31:42.832829');
INSERT INTO `jiankangbaogao` VALUES (12, '2026-04-05 09:31:42.833169', 'BG20260405009', '1', '张三', '35', NULL, '1', '高风险', '建议复查血脂指标', '2026-04-05 09:31:42.833171');
INSERT INTO `jiankangbaogao` VALUES (13, '2026-04-06 09:31:42.833426', 'BG20260406010', '1', '张三', '35', NULL, '1', '高风险', '适当放松心情，减少压力', '2026-04-06 09:31:42.833428');
INSERT INTO `jiankangbaogao` VALUES (14, '2026-04-08 09:31:42.833651', 'BG20260408011', '1', '张三', '35', NULL, '1', '高风险', '多喝水，保持充足睡眠', '2026-04-08 09:31:42.833653');
INSERT INTO `jiankangbaogao` VALUES (15, '2026-04-10 09:31:42.833961', 'BG20260410012', '1', '张三', '35', NULL, '1', '低风险', '建议复查血脂指标', '2026-04-10 09:31:42.833963');
INSERT INTO `jiankangbaogao` VALUES (16, '2026-04-11 09:31:42.834140', 'BG20260411013', '1', '张三', '35', NULL, '1', '高风险', '多喝水，保持充足睡眠', '2026-04-11 09:31:42.834141');
INSERT INTO `jiankangbaogao` VALUES (17, '2026-04-14 09:31:42.834312', 'BG20260414014', '1', '张三', '35', NULL, '1', '中风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-14 09:31:42.834313');
INSERT INTO `jiankangbaogao` VALUES (18, '2026-04-15 09:31:42.834457', 'BG20260415015', '1', '张三', '35', NULL, '1', '高风险', '多喝水，保持充足睡眠', '2026-04-15 09:31:42.834459');
INSERT INTO `jiankangbaogao` VALUES (19, '2026-04-16 09:31:42.834675', 'BG20260416016', '1', '张三', '35', NULL, '1', '低风险', '建议复查血脂指标', '2026-04-16 09:31:42.834677');
INSERT INTO `jiankangbaogao` VALUES (20, '2026-04-17 09:31:42.834810', 'BG20260417017', '1', '张三', '35', NULL, '1', '高风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-17 09:31:42.834811');
INSERT INTO `jiankangbaogao` VALUES (21, '2026-04-19 09:31:42.834969', 'BG20260419018', '1', '张三', '35', NULL, '1', '中风险', '多喝水，保持充足睡眠', '2026-04-19 09:31:42.834970');
INSERT INTO `jiankangbaogao` VALUES (22, '2026-03-21 09:31:42.836736', 'BG20260321001', '2', '李四', '28', NULL, '2', '低风险', '适当放松心情，减少压力', '2026-03-21 09:31:42.836739');
INSERT INTO `jiankangbaogao` VALUES (23, '2026-03-22 09:31:42.837060', 'BG20260322002', '2', '李四', '28', NULL, '2', '低风险', '建议减少高盐高脂饮食，增加运动量', '2026-03-22 09:31:42.837062');
INSERT INTO `jiankangbaogao` VALUES (24, '2026-03-23 09:31:42.837289', 'BG20260323003', '2', '李四', '28', NULL, '2', '高风险', '继续保持当前用药方案，定期复查', '2026-03-23 09:31:42.837291');
INSERT INTO `jiankangbaogao` VALUES (25, '2026-03-26 09:31:42.837585', 'BG20260326004', '2', '李四', '28', NULL, '2', '低风险', '注意控制餐后血糖，少食多餐', '2026-03-26 09:31:42.837587');
INSERT INTO `jiankangbaogao` VALUES (26, '2026-03-28 09:31:42.837798', 'BG20260328005', '2', '李四', '28', NULL, '2', '低风险', '注意控制餐后血糖，少食多餐', '2026-03-28 09:31:42.837800');
INSERT INTO `jiankangbaogao` VALUES (27, '2026-03-29 09:31:42.837994', 'BG20260329006', '2', '李四', '28', NULL, '2', '低风险', '注意控制餐后血糖，少食多餐', '2026-03-29 09:31:42.837996');
INSERT INTO `jiankangbaogao` VALUES (28, '2026-04-01 09:31:42.838150', 'BG20260401007', '2', '李四', '28', NULL, '2', '高风险', '注意控制餐后血糖，少食多餐', '2026-04-01 09:31:42.838151');
INSERT INTO `jiankangbaogao` VALUES (29, '2026-04-02 09:31:42.838358', 'BG20260402008', '2', '李四', '28', NULL, '2', '低风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-02 09:31:42.838360');
INSERT INTO `jiankangbaogao` VALUES (30, '2026-04-03 09:31:42.838578', 'BG20260403009', '2', '李四', '28', NULL, '2', '低风险', '多喝水，保持充足睡眠', '2026-04-03 09:31:42.838579');
INSERT INTO `jiankangbaogao` VALUES (31, '2026-04-04 09:31:42.838799', 'BG20260404010', '2', '李四', '28', NULL, '2', '中风险', '建议增加有氧运动，每周至少3次', '2026-04-04 09:31:42.838801');
INSERT INTO `jiankangbaogao` VALUES (32, '2026-04-05 09:31:42.838967', 'BG20260405011', '2', '李四', '28', NULL, '2', '低风险', '多喝水，保持充足睡眠', '2026-04-05 09:31:42.838969');
INSERT INTO `jiankangbaogao` VALUES (33, '2026-04-06 09:31:42.839172', 'BG20260406012', '2', '李四', '28', NULL, '2', '中风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-06 09:31:42.839175');
INSERT INTO `jiankangbaogao` VALUES (34, '2026-04-08 09:31:42.839415', 'BG20260408013', '2', '李四', '28', NULL, '2', '中风险', '继续保持当前用药方案，定期复查', '2026-04-08 09:31:42.839416');
INSERT INTO `jiankangbaogao` VALUES (35, '2026-04-09 09:31:42.839605', 'BG20260409014', '2', '李四', '28', NULL, '2', '低风险', '保持规律作息，避免熬夜', '2026-04-09 09:31:42.839606');
INSERT INTO `jiankangbaogao` VALUES (36, '2026-04-10 09:31:42.839827', 'BG20260410015', '2', '李四', '28', NULL, '2', '中风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-10 09:31:42.839828');
INSERT INTO `jiankangbaogao` VALUES (37, '2026-04-12 09:31:42.840095', 'BG20260412016', '2', '李四', '28', NULL, '2', '低风险', '继续保持当前用药方案，定期复查', '2026-04-12 09:31:42.840096');
INSERT INTO `jiankangbaogao` VALUES (38, '2026-04-13 09:31:42.840321', 'BG20260413017', '2', '李四', '28', NULL, '2', '中风险', '继续保持当前用药方案，定期复查', '2026-04-13 09:31:42.840323');
INSERT INTO `jiankangbaogao` VALUES (39, '2026-04-14 09:31:42.840505', 'BG20260414018', '2', '李四', '28', NULL, '2', '高风险', '保持规律作息，避免熬夜', '2026-04-14 09:31:42.840506');
INSERT INTO `jiankangbaogao` VALUES (40, '2026-04-16 09:31:42.840730', 'BG20260416019', '2', '李四', '28', NULL, '2', '高风险', '保持规律作息，避免熬夜', '2026-04-16 09:31:42.840731');
INSERT INTO `jiankangbaogao` VALUES (41, '2026-04-17 09:31:42.840888', 'BG20260417020', '2', '李四', '28', NULL, '2', '高风险', '适当放松心情，减少压力', '2026-04-17 09:31:42.840889');
INSERT INTO `jiankangbaogao` VALUES (42, '2026-04-18 09:31:42.841026', 'BG20260418021', '2', '李四', '28', NULL, '2', '高风险', '注意控制餐后血糖，少食多餐', '2026-04-18 09:31:42.841027');
INSERT INTO `jiankangbaogao` VALUES (43, '2026-04-19 09:31:42.841206', 'BG20260419022', '2', '李四', '28', NULL, '2', '中风险', '保持规律作息，避免熬夜', '2026-04-19 09:31:42.841207');
INSERT INTO `jiankangbaogao` VALUES (44, '2026-03-23 09:31:42.841393', 'BG20260323001', '3', '王五', '45', NULL, '3', '低风险', '建议复查血脂指标', '2026-03-23 09:31:42.841395');
INSERT INTO `jiankangbaogao` VALUES (45, '2026-03-24 09:31:42.841572', 'BG20260324002', '3', '王五', '45', NULL, '3', '高风险', '适当放松心情，减少压力', '2026-03-24 09:31:42.841573');
INSERT INTO `jiankangbaogao` VALUES (46, '2026-03-26 09:31:42.841714', 'BG20260326003', '3', '王五', '45', NULL, '3', '低风险', '保持规律作息，避免熬夜', '2026-03-26 09:31:42.841715');
INSERT INTO `jiankangbaogao` VALUES (47, '2026-03-27 09:31:42.841873', 'BG20260327004', '3', '王五', '45', NULL, '3', '低风险', '适当放松心情，减少压力', '2026-03-27 09:31:42.841875');
INSERT INTO `jiankangbaogao` VALUES (48, '2026-03-29 09:31:42.842357', 'BG20260329005', '3', '王五', '45', NULL, '3', '高风险', '建议增加有氧运动，每周至少3次', '2026-03-29 09:31:42.842360');
INSERT INTO `jiankangbaogao` VALUES (49, '2026-03-30 09:31:42.842836', 'BG20260330006', '3', '王五', '45', NULL, '3', '高风险', '继续保持当前用药方案，定期复查', '2026-03-30 09:31:42.842839');
INSERT INTO `jiankangbaogao` VALUES (50, '2026-04-05 09:31:42.843851', 'BG20260405007', '3', '王五', '45', NULL, '3', '低风险', '继续保持当前用药方案，定期复查', '2026-04-05 09:31:42.843853');
INSERT INTO `jiankangbaogao` VALUES (51, '2026-04-06 09:31:42.844152', 'BG20260406008', '3', '王五', '45', NULL, '3', '高风险', '注意控制餐后血糖，少食多餐', '2026-04-06 09:31:42.844155');
INSERT INTO `jiankangbaogao` VALUES (52, '2026-04-08 09:31:42.844358', 'BG20260408009', '3', '王五', '45', NULL, '3', '中风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-08 09:31:42.844359');
INSERT INTO `jiankangbaogao` VALUES (53, '2026-04-09 09:31:42.844506', 'BG20260409010', '3', '王五', '45', NULL, '3', '中风险', '适当放松心情，减少压力', '2026-04-09 09:31:42.844508');
INSERT INTO `jiankangbaogao` VALUES (54, '2026-04-10 09:31:42.844704', 'BG20260410011', '3', '王五', '45', NULL, '3', '中风险', '继续保持当前用药方案，定期复查', '2026-04-10 09:31:42.844707');
INSERT INTO `jiankangbaogao` VALUES (55, '2026-04-11 09:31:42.844989', 'BG20260411012', '3', '王五', '45', NULL, '3', '高风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-11 09:31:42.844991');
INSERT INTO `jiankangbaogao` VALUES (56, '2026-04-12 09:31:42.845322', 'BG20260412013', '3', '王五', '45', NULL, '3', '低风险', '保持规律作息，避免熬夜', '2026-04-12 09:31:42.845324');
INSERT INTO `jiankangbaogao` VALUES (57, '2026-04-13 09:31:42.845525', 'BG20260413014', '3', '王五', '45', NULL, '3', '高风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-13 09:31:42.845527');
INSERT INTO `jiankangbaogao` VALUES (58, '2026-04-14 09:31:42.845779', 'BG20260414015', '3', '王五', '45', NULL, '3', '高风险', '多喝水，保持充足睡眠', '2026-04-14 09:31:42.845781');
INSERT INTO `jiankangbaogao` VALUES (59, '2026-04-15 09:31:42.845938', 'BG20260415016', '3', '王五', '45', NULL, '3', '中风险', '保持规律作息，避免熬夜', '2026-04-15 09:31:42.845939');
INSERT INTO `jiankangbaogao` VALUES (60, '2026-04-19 09:31:42.846393', 'BG20260419017', '3', '王五', '45', NULL, '3', '低风险', '多喝水，保持充足睡眠', '2026-04-19 09:31:42.846395');
INSERT INTO `jiankangbaogao` VALUES (61, '2026-03-22 09:31:42.846772', 'BG20260322001', '4', '刘芳', '32', NULL, '4', '高风险', '多喝水，保持充足睡眠', '2026-03-22 09:31:42.846773');
INSERT INTO `jiankangbaogao` VALUES (62, '2026-03-25 09:31:42.847026', 'BG20260325002', '4', '刘芳', '32', NULL, '4', '低风险', '建议增加有氧运动，每周至少3次', '2026-03-25 09:31:42.847028');
INSERT INTO `jiankangbaogao` VALUES (63, '2026-03-28 09:31:42.847151', 'BG20260328003', '4', '刘芳', '32', NULL, '4', '高风险', '适当放松心情，减少压力', '2026-03-28 09:31:42.847152');
INSERT INTO `jiankangbaogao` VALUES (64, '2026-03-29 09:31:42.847289', 'BG20260329004', '4', '刘芳', '32', NULL, '4', '中风险', '适当放松心情，减少压力', '2026-03-29 09:31:42.847290');
INSERT INTO `jiankangbaogao` VALUES (65, '2026-03-30 09:31:42.847422', 'BG20260330005', '4', '刘芳', '32', NULL, '4', '低风险', '建议减少高盐高脂饮食，增加运动量', '2026-03-30 09:31:42.847423');
INSERT INTO `jiankangbaogao` VALUES (66, '2026-03-31 09:31:42.847644', 'BG20260331006', '4', '刘芳', '32', NULL, '4', '中风险', '适当放松心情，减少压力', '2026-03-31 09:31:42.847646');
INSERT INTO `jiankangbaogao` VALUES (67, '2026-04-03 09:31:42.848187', 'BG20260403007', '4', '刘芳', '32', NULL, '4', '低风险', '注意控制餐后血糖，少食多餐', '2026-04-03 09:31:42.848189');
INSERT INTO `jiankangbaogao` VALUES (68, '2026-04-07 09:31:42.848851', 'BG20260407008', '4', '刘芳', '32', NULL, '4', '高风险', '适当放松心情，减少压力', '2026-04-07 09:31:42.848852');
INSERT INTO `jiankangbaogao` VALUES (69, '2026-04-10 09:31:42.849054', 'BG20260410009', '4', '刘芳', '32', NULL, '4', '中风险', '继续保持当前用药方案，定期复查', '2026-04-10 09:31:42.849056');
INSERT INTO `jiankangbaogao` VALUES (70, '2026-04-11 09:31:42.849203', 'BG20260411010', '4', '刘芳', '32', NULL, '4', '低风险', '多喝水，保持充足睡眠', '2026-04-11 09:31:42.849204');
INSERT INTO `jiankangbaogao` VALUES (71, '2026-04-13 09:31:42.849423', 'BG20260413011', '4', '刘芳', '32', NULL, '4', '低风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-13 09:31:42.849425');
INSERT INTO `jiankangbaogao` VALUES (72, '2026-04-15 09:31:42.849624', 'BG20260415012', '4', '刘芳', '32', NULL, '4', '中风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-15 09:31:42.849626');
INSERT INTO `jiankangbaogao` VALUES (73, '2026-04-16 09:31:42.849810', 'BG20260416013', '4', '刘芳', '32', NULL, '4', '高风险', '建议增加有氧运动，每周至少3次', '2026-04-16 09:31:42.849813');
INSERT INTO `jiankangbaogao` VALUES (74, '2026-03-24 09:31:42.850621', 'BG20260324001', '5', '陈伟', '55', NULL, '5', '高风险', '适当放松心情，减少压力', '2026-03-24 09:31:42.850623');
INSERT INTO `jiankangbaogao` VALUES (75, '2026-03-26 09:31:42.851018', 'BG20260326002', '5', '陈伟', '55', NULL, '5', '低风险', '适当放松心情，减少压力', '2026-03-26 09:31:42.851020');
INSERT INTO `jiankangbaogao` VALUES (76, '2026-03-27 09:31:42.851346', 'BG20260327003', '5', '陈伟', '55', NULL, '5', '低风险', '注意控制餐后血糖，少食多餐', '2026-03-27 09:31:42.851347');
INSERT INTO `jiankangbaogao` VALUES (77, '2026-03-28 09:31:42.851511', 'BG20260328004', '5', '陈伟', '55', NULL, '5', '低风险', '继续保持当前用药方案，定期复查', '2026-03-28 09:31:42.851512');
INSERT INTO `jiankangbaogao` VALUES (78, '2026-04-03 09:31:42.851876', 'BG20260403005', '5', '陈伟', '55', NULL, '5', '高风险', '继续保持当前用药方案，定期复查', '2026-04-03 09:31:42.851878');
INSERT INTO `jiankangbaogao` VALUES (79, '2026-04-04 09:31:42.852040', 'BG20260404006', '5', '陈伟', '55', NULL, '5', '高风险', '建议增加有氧运动，每周至少3次', '2026-04-04 09:31:42.852041');
INSERT INTO `jiankangbaogao` VALUES (80, '2026-04-06 09:31:42.852402', 'BG20260406007', '5', '陈伟', '55', NULL, '5', '中风险', '继续保持当前用药方案，定期复查', '2026-04-06 09:31:42.852405');
INSERT INTO `jiankangbaogao` VALUES (81, '2026-04-08 09:31:42.852668', 'BG20260408008', '5', '陈伟', '55', NULL, '5', '低风险', '继续保持当前用药方案，定期复查', '2026-04-08 09:31:42.852669');
INSERT INTO `jiankangbaogao` VALUES (82, '2026-04-11 09:31:42.853110', 'BG20260411009', '5', '陈伟', '55', NULL, '5', '低风险', '建议减少高盐高脂饮食，增加运动量', '2026-04-11 09:31:42.853111');
INSERT INTO `jiankangbaogao` VALUES (83, '2026-04-13 09:31:42.853383', 'BG20260413010', '5', '陈伟', '55', NULL, '5', '高风险', '注意控制餐后血糖，少食多餐', '2026-04-13 09:31:42.853385');
INSERT INTO `jiankangbaogao` VALUES (84, '2026-04-15 09:31:42.853609', 'BG20260415011', '5', '陈伟', '55', NULL, '5', '高风险', '注意控制餐后血糖，少食多餐', '2026-04-15 09:31:42.853610');
INSERT INTO `jiankangbaogao` VALUES (85, '2026-04-17 09:31:42.853836', 'BG20260417012', '5', '陈伟', '55', NULL, '5', '低风险', '继续保持当前用药方案，定期复查', '2026-04-17 09:31:42.853837');
INSERT INTO `jiankangbaogao` VALUES (86, '2026-04-18 09:31:42.854006', 'BG20260418013', '5', '陈伟', '55', NULL, '5', '高风险', '注意控制餐后血糖，少食多餐', '2026-04-18 09:31:42.854007');
INSERT INTO `jiankangbaogao` VALUES (92, '2026-04-05 11:51:50.000000', 'BG202604051151502', 'user001', '张三', '35', NULL, 'admin', '低风险', '健康状况稳定，各项指标良好，建议定期体检，保持适量运动。', '2026-04-05 11:51:50.000000');
INSERT INTO `jiankangbaogao` VALUES (91, '2026-04-12 11:51:50.000000', 'BG202604121151501', 'user001', '张三', '35', NULL, 'admin', '低风险', '体检指标基本正常，偶有血压波动，建议注意休息，减少熬夜。', '2026-04-12 11:51:50.000000');
INSERT INTO `jiankangbaogao` VALUES (90, '2026-04-19 11:51:50.000000', 'BG202604191151500', 'user001', '张三', '35', NULL, 'admin', '低风险', '整体健康状况良好，血压、血糖均在正常范围内。建议继续保持健康生活方式。', '2026-04-19 11:51:50.000000');
INSERT INTO `jiankangbaogao` VALUES (93, '2026-03-29 11:51:50.000000', 'BG202603291151503', 'user001', '张三', '35', NULL, 'admin', '中风险', '血糖略偏高，建议减少甜食摄入，增加蔬菜水果比例，适度运动。', '2026-03-29 11:51:50.000000');
INSERT INTO `jiankangbaogao` VALUES (94, '2026-03-22 11:51:50.000000', 'BG202603221151504', 'user001', '张三', '35', NULL, 'admin', '低风险', '心血管功能良好，继续保持。建议每周进行3-5次有氧运动，如快走、游泳等。', '2026-03-22 11:51:50.000000');
INSERT INTO `jiankangbaogao` VALUES (95, '2026-04-24 10:37:35.000000', 'REP20260424103735C42C66EC', 'P731', '陈强', '35', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:37:35.000000');
INSERT INTO `jiankangbaogao` VALUES (96, '2026-04-24 10:37:36.000000', 'REP202604241037360EC8C572', 'P027', '黄海', '58', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:37:36.000000');
INSERT INTO `jiankangbaogao` VALUES (97, '2026-04-24 10:37:37.000000', 'REP202604241037379E32DA74', 'P992', '徐丽', '58', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:37:37.000000');
INSERT INTO `jiankangbaogao` VALUES (98, '2026-04-24 10:37:38.000000', 'REP2026042410373851B5924A', 'P596', '周秀兰', '20', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:37:38.000000');
INSERT INTO `jiankangbaogao` VALUES (99, '2026-04-24 10:37:43.000000', 'REP20260424103743C4B77E89', 'P783', '陈洋', '60', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:37:43.000000');
INSERT INTO `jiankangbaogao` VALUES (100, '2026-04-24 10:37:44.000000', 'REP20260424103744EA480048', 'P968', '何磊', '40', '', '', '中危', '存在一定健康风险，建议改善生活方式，加强锻炼，定期复查。', '2026-04-24 10:37:44.000000');
INSERT INTO `jiankangbaogao` VALUES (101, '2026-04-24 10:37:46.000000', 'REP202604241037463372FEB5', 'P470', '马霞', '53', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:37:46.000000');
INSERT INTO `jiankangbaogao` VALUES (102, '2026-04-24 10:37:47.000000', 'REP20260424103747AF124BC2', 'P047', '徐娜', '37', '', '', '中危', '存在一定健康风险，建议改善生活方式，加强锻炼，定期复查。', '2026-04-24 10:37:47.000000');
INSERT INTO `jiankangbaogao` VALUES (103, '2026-04-24 10:53:48.000000', 'REP2026042410534805F357E9', 'P466', '林静', '35', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:53:48.000000');
INSERT INTO `jiankangbaogao` VALUES (104, '2026-04-24 10:53:48.000000', 'REP20260424105348C1A49135', 'P005', '黄杰', '22', '', '', '中危', '存在一定健康风险，建议改善生活方式，加强锻炼，定期复查。', '2026-04-24 10:53:48.000000');
INSERT INTO `jiankangbaogao` VALUES (105, '2026-04-24 10:53:51.000000', 'REP20260424105351014E08AD', 'P967', '刘强', '64', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:53:51.000000');
INSERT INTO `jiankangbaogao` VALUES (106, '2026-04-24 10:53:51.000000', 'REP2026042410535116100C8A', 'P542', '徐军', '45', '', '', '中危', '存在一定健康风险，建议改善生活方式，加强锻炼，定期复查。', '2026-04-24 10:53:51.000000');
INSERT INTO `jiankangbaogao` VALUES (107, '2026-04-24 10:53:54.000000', 'REP20260424105354E1F41B29', 'P745', '高丽', '80', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:53:54.000000');
INSERT INTO `jiankangbaogao` VALUES (108, '2026-04-24 10:53:54.000000', 'REP20260424105354F0F4C02E', 'P122', '马勇', '80', '', '', '中危', '存在一定健康风险，建议改善生活方式，加强锻炼，定期复查。', '2026-04-24 10:53:54.000000');
INSERT INTO `jiankangbaogao` VALUES (109, '2026-04-24 10:53:57.000000', 'REP202604241053573658F892', 'P985', '赵超', '26', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:53:57.000000');
INSERT INTO `jiankangbaogao` VALUES (110, '2026-04-24 10:53:57.000000', 'REP202604241053579E7DB687', 'P306', '李涛', '35', '', '', '中危', '存在一定健康风险，建议改善生活方式，加强锻炼，定期复查。', '2026-04-24 10:53:57.000000');
INSERT INTO `jiankangbaogao` VALUES (111, '2026-04-24 10:54:00.000000', 'REP202604241054008B0A1C6B', 'P638', '朱涛', '24', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:54:00.000000');
INSERT INTO `jiankangbaogao` VALUES (112, '2026-04-24 10:54:01.000000', 'REP20260424105401179CF76A', 'P535', '王涛', '45', '', '', '高危', '健康风险较高，建议尽快就医，按时服药，定期监测指标。', '2026-04-24 10:54:01.000000');
INSERT INTO `jiankangbaogao` VALUES (113, '2026-04-24 10:54:03.000000', 'REP202604241054034F83F560', 'P388', '何磊', '65', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:54:03.000000');
INSERT INTO `jiankangbaogao` VALUES (114, '2026-04-24 10:54:04.000000', 'REP2026042410540404778CD1', 'P405', '胡丽', '78', '', '', '中危', '存在一定健康风险，建议改善生活方式，加强锻炼，定期复查。', '2026-04-24 10:54:04.000000');
INSERT INTO `jiankangbaogao` VALUES (115, '2026-04-24 10:54:06.000000', 'REP20260424105406877C936E', 'P064', '孙敏', '37', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:54:06.000000');
INSERT INTO `jiankangbaogao` VALUES (116, '2026-04-24 10:54:07.000000', 'REP2026042410540738035C4E', 'P767', '何勇', '40', '', '', '中危', '存在一定健康风险，建议改善生活方式，加强锻炼，定期复查。', '2026-04-24 10:54:07.000000');
INSERT INTO `jiankangbaogao` VALUES (117, '2026-04-24 10:54:09.000000', 'REP20260424105409EBFEEDB9', 'P298', '陈丽', '68', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:54:09.000000');
INSERT INTO `jiankangbaogao` VALUES (118, '2026-04-24 10:54:10.000000', 'REP2026042410541099408888', 'P578', '孙静', '63', '', '', '中危', '存在一定健康风险，建议改善生活方式，加强锻炼，定期复查。', '2026-04-24 10:54:10.000000');
INSERT INTO `jiankangbaogao` VALUES (119, '2026-04-24 10:54:12.000000', 'REP202604241054122173F262', 'P281', '徐静', '22', '', '', '低危', '当前健康状况良好，建议保持健康生活方式，定期体检。', '2026-04-24 10:54:12.000000');
INSERT INTO `jiankangbaogao` VALUES (120, '2026-04-24 10:54:13.000000', 'REP202604241054136260D298', 'P608', '胡伟', '49', '', '', '中危', '存在一定健康风险，建议改善生活方式，加强锻炼，定期复查。', '2026-04-24 10:54:13.000000');

-- ----------------------------
-- Table structure for jiankangshuju
-- ----------------------------
DROP TABLE IF EXISTS `jiankangshuju`;
CREATE TABLE `jiankangshuju`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `huanzhe` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xingming` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xingbie` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `nianling` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `shengao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `tizhong` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xueyashousuoya` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xueyashuzhangya` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xinlv` decimal(10, 2) DEFAULT NULL,
  `xuetangzhi` decimal(10, 2) DEFAULT NULL,
  `danguchun` decimal(10, 2) DEFAULT NULL,
  `jiuzhenkeshi` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `jiuzhenleixing` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `jibingleixing` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xiyanshi` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `yinjiushi` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `yundongpinlv` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `shuimianshizhang` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `guominshi` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `jiazubingshi` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `yiliaofeiyong` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `kangfupingfen` double DEFAULT NULL,
  `zhuanjia_id` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL COMMENT '主治医生账号',
  `zhuanjia_name` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL COMMENT '主治医生姓名',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 3139 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of jiankangshuju
-- ----------------------------
INSERT INTO `jiankangshuju` VALUES (2338, '2026-04-19 10:40:20.585703', 'test_0', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2339, '2026-04-17 22:40:20.585703', 'test_1', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2340, '2026-04-17 10:40:20.585703', 'test_2', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2341, '2026-04-15 19:40:20.585703', 'test_3', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2342, '2026-04-15 09:40:20.585703', 'test_4', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2343, '2026-04-13 17:40:20.585703', 'test_5', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2344, '2026-04-13 10:40:20.585703', 'test_6', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2345, '2026-04-11 15:40:20.585703', 'test_7', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2346, '2026-04-11 03:40:20.585703', 'test_8', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2347, '2026-04-09 18:40:20.585703', 'test_9', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2348, '2026-04-19 02:40:20.585703', 'test_10', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2349, '2026-04-17 20:40:20.585703', 'test_11', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2350, '2026-04-16 13:40:20.585703', 'test_12', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2351, '2026-04-16 10:40:20.585703', 'test_13', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2352, '2026-04-15 10:40:20.585703', 'test_14', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2353, '2026-04-14 00:40:20.585703', 'test_15', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2354, '2026-04-12 14:40:20.585703', 'test_16', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2355, '2026-04-11 19:40:20.585703', 'test_17', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2356, '2026-04-10 20:40:20.585703', 'test_18', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2357, '2026-04-09 18:40:20.585703', 'test_19', '测试用户', '男', '40', '170', '70', '120', '80', 75.00, 5.00, 4.00, '心内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2358, '2026-03-19 22:31:30.609407', 'patient_090', '孙丽', '女', '63', '155', '59', '108', '85', 60.00, 5.00, 6.00, '神经内科', NULL, '冠心病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2359, '2026-03-19 17:14:30.609407', 'patient_060', '郑涛', '男', '71', '159', '89', '164', '63', 56.00, 11.00, 3.00, '消化内科', NULL, '冠心病', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2360, '2026-03-19 22:17:30.609407', 'patient_077', '孙丽', '女', '59', '159', '53', '150', '95', 55.00, 8.00, 2.00, '消化内科', NULL, '高血脂', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2361, '2026-03-20 02:41:30.609407', 'patient_018', '周明', '男', '54', '167', '52', '157', '61', 79.00, 6.00, 3.00, '神经内科', NULL, '糖尿病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2362, '2026-03-19 19:48:30.609407', 'patient_050', '王芳', '女', '43', '178', '69', '156', '74', 56.00, 9.00, 6.00, '神经内科', NULL, '糖尿病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2363, '2026-03-21 00:42:30.609407', 'patient_046', '孙丽', '男', '79', '185', '90', '118', '71', 63.00, 5.00, 3.00, '消化内科', NULL, '冠心病', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2364, '2026-03-20 23:32:30.609407', 'patient_021', '王芳', '男', '45', '167', '60', '128', '68', 88.00, 6.00, 4.00, '消化内科', NULL, '高血压', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2365, '2026-03-21 02:50:30.609407', 'patient_018', '郑涛', '男', '44', '173', '84', '166', '75', 68.00, 10.00, 3.00, '神经内科', NULL, '糖尿病', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2366, '2026-03-20 21:40:30.609407', 'patient_028', '周明', '男', '47', '155', '52', '148', '66', 84.00, 5.00, 6.00, '消化内科', NULL, '糖尿病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2367, '2026-03-20 20:44:30.609407', 'patient_017', '郑涛', '男', '62', '183', '66', '116', '103', 71.00, 11.00, 3.00, '心内科', NULL, '冠心病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2368, '2026-03-20 23:54:30.609407', 'patient_040', '郑涛', '男', '65', '158', '56', '127', '72', 105.00, 6.00, 6.00, '神经内科', NULL, '高血脂', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2369, '2026-03-21 00:27:30.609407', 'patient_063', '周明', '女', '62', '177', '57', '126', '64', 82.00, 6.00, 3.00, '内分泌科', NULL, '高血压', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2370, '2026-03-20 21:57:30.609407', 'patient_064', '赵强', '男', '51', '184', '74', '107', '85', 66.00, 7.00, 5.00, '内分泌科', NULL, '糖尿病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2371, '2026-03-20 18:31:30.609407', 'patient_005', '周明', '女', '57', '184', '52', '158', '75', 93.00, 4.00, 6.00, '神经内科', NULL, '高血脂', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2372, '2026-03-20 18:24:30.609407', 'patient_096', '李娜', '男', '64', '175', '54', '142', '101', 88.00, 4.00, 2.00, '心内科', NULL, '冠心病', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2373, '2026-03-21 19:30:30.609407', 'patient_012', '周明', '男', '62', '157', '51', '101', '65', 64.00, 11.00, 5.00, '神经内科', NULL, '高血脂', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2374, '2026-03-22 00:53:30.609407', 'patient_055', '张伟', '女', '66', '163', '90', '105', '68', 68.00, 7.00, 4.00, '消化内科', NULL, '高血压', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2375, '2026-03-22 01:42:30.609407', 'patient_064', '吴静', '女', '32', '171', '50', '138', '86', 99.00, 10.00, 3.00, '心内科', NULL, '冠心病', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2376, '2026-03-21 19:51:30.609407', 'patient_005', '吴静', '男', '50', '173', '52', '131', '94', 55.00, 6.00, 4.00, '神经内科', NULL, '高血压', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2377, '2026-03-21 22:26:30.609407', 'patient_034', '周明', '男', '75', '169', '51', '116', '99', 63.00, 5.00, 5.00, '神经内科', NULL, '糖尿病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2378, '2026-03-21 23:33:30.609407', 'patient_067', '孙丽', '女', '34', '180', '65', '118', '91', 73.00, 8.00, 3.00, '心内科', NULL, '糖尿病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2379, '2026-03-21 22:18:30.609407', 'patient_002', '郑涛', '男', '44', '181', '64', '150', '105', 85.00, 8.00, 5.00, '神经内科', NULL, '高血压', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2380, '2026-03-22 03:09:30.609407', 'patient_053', '张伟', '女', '80', '156', '75', '128', '75', 91.00, 5.00, 4.00, '心内科', NULL, '高血压', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2381, '2026-03-22 00:59:30.609407', 'patient_075', '周明', '女', '65', '159', '66', '148', '74', 76.00, 8.00, 5.00, '内分泌科', NULL, '冠心病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2382, '2026-03-22 00:37:30.609407', 'patient_055', '周明', '男', '67', '173', '79', '109', '67', 56.00, 7.00, 5.00, '心内科', NULL, '糖尿病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2383, '2026-03-21 16:41:30.609407', 'patient_024', '张伟', '男', '52', '155', '63', '161', '95', 65.00, 9.00, 6.00, '心内科', NULL, '高血脂', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2384, '2026-03-21 19:21:30.609407', 'patient_061', '郑涛', '女', '58', '160', '70', '114', '95', 100.00, 11.00, 2.00, '内分泌科', NULL, '糖尿病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2385, '2026-03-22 01:01:30.609407', 'patient_014', '周明', '男', '35', '181', '69', '168', '86', 65.00, 5.00, 4.00, '内分泌科', NULL, '冠心病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2386, '2026-03-21 18:54:30.609407', 'patient_059', '赵强', '女', '35', '182', '52', '150', '101', 78.00, 9.00, 6.00, '心内科', NULL, '糖尿病', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2387, '2026-03-22 18:04:30.609407', 'patient_050', '周明', '女', '68', '162', '67', '129', '101', 87.00, 7.00, 3.00, '内分泌科', NULL, '高血压', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2388, '2026-03-22 19:08:30.609407', 'patient_070', '孙丽', '男', '49', '157', '51', '104', '101', 86.00, 4.00, 5.00, '心内科', NULL, '糖尿病', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2389, '2026-03-23 01:55:30.609407', 'patient_028', '张伟', '男', '78', '157', '71', '107', '85', 66.00, 5.00, 3.00, '心内科', NULL, '冠心病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2390, '2026-03-22 22:45:30.609407', 'patient_066', '王芳', '男', '57', '156', '65', '119', '85', 70.00, 10.00, 2.00, '神经内科', NULL, '高血压', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2391, '2026-03-22 20:47:30.609407', 'patient_027', '李娜', '男', '40', '165', '80', '158', '91', 72.00, 5.00, 2.00, '神经内科', NULL, '高血压', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2392, '2026-03-23 00:35:30.609407', 'patient_077', '王芳', '男', '39', '163', '79', '105', '100', 77.00, 5.00, 6.00, '心内科', NULL, '糖尿病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2393, '2026-03-22 22:24:30.609407', 'patient_058', '周明', '男', '53', '175', '57', '108', '66', 96.00, 5.00, 4.00, '神经内科', NULL, '冠心病', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2394, '2026-03-23 00:34:30.609407', 'patient_013', '张伟', '女', '74', '159', '80', '149', '96', 55.00, 6.00, 6.00, '消化内科', NULL, '高血脂', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2395, '2026-03-22 20:51:30.609407', 'patient_043', '孙丽', '男', '62', '182', '70', '167', '94', 59.00, 11.00, 4.00, '神经内科', NULL, '高血压', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2396, '2026-03-22 19:27:30.609407', 'patient_010', '孙丽', '男', '76', '185', '52', '122', '91', 99.00, 8.00, 4.00, '消化内科', NULL, '冠心病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2397, '2026-03-22 17:52:30.609407', 'patient_080', '吴静', '男', '40', '178', '60', '156', '77', 90.00, 9.00, 5.00, '消化内科', NULL, '高血压', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2398, '2026-03-22 20:25:30.609407', 'patient_040', '周明', '女', '78', '163', '65', '136', '87', 92.00, 9.00, 4.00, '消化内科', NULL, '糖尿病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2399, '2026-03-22 19:35:30.609407', 'patient_078', '周明', '女', '54', '180', '51', '143', '78', 69.00, 5.00, 3.00, '内分泌科', NULL, '冠心病', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2400, '2026-03-22 21:09:30.609407', 'patient_032', '李娜', '男', '44', '168', '75', '128', '65', 84.00, 10.00, 5.00, '神经内科', NULL, '高血压', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2401, '2026-03-23 17:25:30.609407', 'patient_049', '李娜', '女', '52', '161', '87', '170', '81', 93.00, 8.00, 4.00, '消化内科', NULL, '冠心病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2402, '2026-03-23 17:33:30.609407', 'patient_040', '吴静', '男', '42', '176', '76', '102', '72', 70.00, 8.00, 4.00, '心内科', NULL, '高血压', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2403, '2026-03-23 20:49:30.609407', 'patient_010', '周明', '女', '58', '179', '59', '161', '75', 56.00, 9.00, 6.00, '神经内科', NULL, '糖尿病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2404, '2026-03-23 18:32:30.609407', 'patient_066', '赵强', '男', '67', '167', '71', '170', '86', 64.00, 5.00, 3.00, '消化内科', NULL, '高血压', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2405, '2026-03-23 22:37:30.609407', 'patient_091', '周明', '男', '30', '156', '59', '130', '99', 55.00, 9.00, 2.00, '消化内科', NULL, '高血脂', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2406, '2026-03-23 21:10:30.609407', 'patient_044', '吴静', '女', '31', '170', '72', '115', '81', 83.00, 7.00, 5.00, '消化内科', NULL, '高血压', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2407, '2026-03-24 20:25:30.609407', 'patient_040', '李娜', '男', '39', '182', '53', '103', '65', 94.00, 11.00, 4.00, '内分泌科', NULL, '高血脂', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2408, '2026-03-24 21:02:30.609407', 'patient_070', '吴静', '女', '40', '169', '60', '150', '65', 83.00, 6.00, 3.00, '消化内科', NULL, '高血压', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2409, '2026-03-24 21:44:30.609407', 'patient_078', '李娜', '男', '46', '168', '82', '108', '92', 84.00, 10.00, 3.00, '心内科', NULL, '高血脂', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2410, '2026-03-24 22:43:30.609407', 'patient_065', '李娜', '女', '55', '158', '70', '127', '95', 101.00, 8.00, 6.00, '心内科', NULL, '高血压', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2411, '2026-03-24 23:52:30.609407', 'patient_077', '李娜', '女', '40', '161', '79', '166', '78', 103.00, 6.00, 6.00, '神经内科', NULL, '糖尿病', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2412, '2026-03-25 01:00:30.609407', 'patient_058', '李娜', '女', '41', '175', '56', '128', '63', 76.00, 6.00, 6.00, '内分泌科', NULL, '高血脂', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2413, '2026-03-24 23:04:30.609407', 'patient_049', '王芳', '女', '46', '168', '74', '144', '85', 87.00, 6.00, 4.00, '心内科', NULL, '糖尿病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2414, '2026-03-24 16:53:30.609407', 'patient_064', '吴静', '男', '71', '176', '76', '129', '74', 104.00, 7.00, 4.00, '心内科', NULL, '冠心病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2415, '2026-03-25 01:15:30.609407', 'patient_053', '郑涛', '男', '73', '172', '82', '105', '105', 73.00, 7.00, 5.00, '心内科', NULL, '糖尿病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2416, '2026-03-24 18:00:30.609407', 'patient_084', '张伟', '女', '46', '159', '80', '170', '71', 84.00, 5.00, 3.00, '消化内科', NULL, '高血压', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2417, '2026-03-25 03:40:30.609407', 'patient_066', '吴静', '男', '62', '159', '51', '151', '100', 77.00, 8.00, 2.00, '内分泌科', NULL, '糖尿病', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2418, '2026-03-24 21:12:30.609407', 'patient_061', '吴静', '女', '50', '175', '61', '135', '61', 88.00, 8.00, 3.00, '内分泌科', NULL, '冠心病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2419, '2026-03-24 17:04:30.609407', 'patient_064', '孙丽', '男', '47', '179', '72', '150', '84', 67.00, 11.00, 6.00, '心内科', NULL, '糖尿病', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2420, '2026-03-25 18:12:30.609407', 'patient_017', '李娜', '男', '63', '173', '59', '122', '105', 63.00, 4.00, 2.00, '心内科', NULL, '冠心病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2421, '2026-03-25 21:06:30.609407', 'patient_066', '张伟', '女', '78', '167', '90', '140', '74', 69.00, 7.00, 3.00, '心内科', NULL, '糖尿病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2422, '2026-03-26 03:11:30.609407', 'patient_076', '王芳', '男', '67', '155', '71', '137', '66', 56.00, 7.00, 3.00, '神经内科', NULL, '糖尿病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2423, '2026-03-25 22:04:30.609407', 'patient_058', '李娜', '男', '59', '157', '62', '113', '70', 71.00, 4.00, 6.00, '内分泌科', NULL, '高血脂', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2424, '2026-03-26 01:07:30.609407', 'patient_003', '孙丽', '女', '31', '177', '76', '169', '83', 79.00, 6.00, 4.00, '消化内科', NULL, '高血脂', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2425, '2026-03-26 17:27:30.609407', 'patient_052', '吴静', '女', '72', '162', '72', '130', '91', 80.00, 9.00, 3.00, '心内科', NULL, '糖尿病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2426, '2026-03-27 03:00:30.609407', 'patient_091', '郑涛', '女', '60', '171', '58', '101', '65', 75.00, 11.00, 2.00, '神经内科', NULL, '糖尿病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2427, '2026-03-26 23:41:30.609407', 'patient_059', '张伟', '女', '59', '161', '55', '110', '64', 74.00, 10.00, 5.00, '神经内科', NULL, '糖尿病', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2428, '2026-03-26 22:43:30.609407', 'patient_087', '赵强', '女', '73', '184', '54', '157', '60', 84.00, 6.00, 4.00, '消化内科', NULL, '高血压', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2429, '2026-03-26 20:17:30.609407', 'patient_024', '孙丽', '男', '45', '160', '63', '167', '77', 84.00, 11.00, 3.00, '神经内科', NULL, '高血脂', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2430, '2026-03-26 23:57:30.609407', 'patient_035', '李娜', '男', '40', '174', '76', '122', '75', 83.00, 11.00, 4.00, '消化内科', NULL, '高血脂', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2431, '2026-03-27 21:04:30.609407', 'patient_094', '张伟', '女', '78', '169', '71', '107', '99', 95.00, 8.00, 3.00, '心内科', NULL, '高血脂', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2432, '2026-03-27 22:00:30.609407', 'patient_009', '郑涛', '男', '63', '156', '73', '113', '73', 78.00, 11.00, 5.00, '心内科', NULL, '冠心病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2433, '2026-03-27 22:35:30.609407', 'patient_043', '吴静', '女', '39', '165', '69', '146', '66', 69.00, 4.00, 6.00, '消化内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2434, '2026-03-28 20:27:30.609407', 'patient_059', '李娜', '男', '59', '172', '55', '104', '102', 66.00, 8.00, 2.00, '消化内科', NULL, '糖尿病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2435, '2026-03-29 23:46:30.609407', 'patient_077', '吴静', '男', '71', '175', '74', '121', '87', 95.00, 9.00, 3.00, '内分泌科', NULL, '冠心病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2436, '2026-03-29 23:34:30.609407', 'patient_015', '周明', '男', '77', '156', '84', '126', '77', 99.00, 7.00, 5.00, '消化内科', NULL, '糖尿病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2437, '2026-03-29 22:32:30.609407', 'patient_014', '郑涛', '女', '30', '179', '73', '143', '87', 63.00, 10.00, 3.00, '神经内科', NULL, '冠心病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2438, '2026-03-29 19:04:30.609407', 'patient_099', '赵强', '男', '40', '161', '71', '101', '85', 103.00, 5.00, 6.00, '内分泌科', NULL, '冠心病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2439, '2026-03-29 21:55:30.609407', 'patient_018', '吴静', '男', '30', '163', '59', '152', '71', 61.00, 4.00, 4.00, '心内科', NULL, '高血脂', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2440, '2026-03-30 21:04:30.609407', 'patient_064', '孙丽', '女', '35', '171', '60', '136', '96', 63.00, 5.00, 4.00, '消化内科', NULL, '糖尿病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2441, '2026-03-30 23:18:30.609407', 'patient_003', '吴静', '男', '32', '163', '80', '125', '68', 81.00, 11.00, 3.00, '消化内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2442, '2026-03-31 01:56:30.609407', 'patient_069', '周明', '男', '67', '172', '57', '129', '93', 86.00, 10.00, 2.00, '神经内科', NULL, '高血脂', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2443, '2026-04-01 00:37:30.609407', 'patient_081', '吴静', '女', '71', '167', '80', '102', '66', 76.00, 5.00, 5.00, '消化内科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2444, '2026-03-31 21:14:30.609407', 'patient_031', '李娜', '女', '71', '174', '64', '141', '91', 74.00, 10.00, 6.00, '心内科', NULL, '糖尿病', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2445, '2026-03-31 19:38:30.609407', 'patient_078', '郑涛', '女', '43', '166', '54', '131', '102', 67.00, 4.00, 3.00, '消化内科', NULL, '高血压', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2446, '2026-04-01 02:26:30.609407', 'patient_056', '李娜', '男', '47', '160', '90', '121', '69', 70.00, 11.00, 4.00, '消化内科', NULL, '糖尿病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2447, '2026-04-01 03:03:30.609407', 'patient_020', '周明', '男', '62', '185', '68', '100', '86', 74.00, 5.00, 6.00, '心内科', NULL, '高血压', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2448, '2026-03-31 20:19:30.609407', 'patient_013', '李娜', '男', '51', '170', '88', '129', '70', 68.00, 5.00, 5.00, '消化内科', NULL, '高血压', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2449, '2026-03-31 22:24:30.609407', 'patient_085', '孙丽', '女', '68', '165', '87', '103', '60', 90.00, 6.00, 5.00, '心内科', NULL, '高血压', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2450, '2026-03-31 22:35:30.609407', 'patient_075', '孙丽', '男', '44', '165', '53', '122', '77', 101.00, 6.00, 4.00, '内分泌科', NULL, '冠心病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2451, '2026-04-01 03:08:30.609407', 'patient_062', '李娜', '女', '54', '155', '50', '135', '63', 91.00, 6.00, 2.00, '内分泌科', NULL, '冠心病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2452, '2026-04-01 01:41:30.609407', 'patient_003', '李娜', '女', '34', '160', '84', '120', '93', 65.00, 5.00, 3.00, '内分泌科', NULL, '高血压', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2453, '2026-04-01 01:47:30.609407', 'patient_061', '王芳', '女', '54', '175', '54', '120', '94', 83.00, 8.00, 3.00, '内分泌科', NULL, '糖尿病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2454, '2026-04-01 00:26:30.609407', 'patient_075', '吴静', '女', '57', '175', '85', '130', '103', 98.00, 6.00, 5.00, '消化内科', NULL, '高血脂', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2455, '2026-03-31 22:08:30.609407', 'patient_065', '周明', '男', '54', '179', '54', '147', '68', 88.00, 6.00, 6.00, '消化内科', NULL, '冠心病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2456, '2026-04-02 02:11:30.609407', 'patient_015', '孙丽', '女', '49', '163', '75', '119', '88', 76.00, 6.00, 6.00, '消化内科', NULL, '冠心病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2457, '2026-04-02 00:27:30.609407', 'patient_090', '周明', '男', '69', '180', '88', '150', '77', 62.00, 11.00, 5.00, '消化内科', NULL, '冠心病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2458, '2026-04-02 02:43:30.609407', 'patient_043', '李娜', '女', '37', '176', '84', '133', '99', 103.00, 8.00, 6.00, '消化内科', NULL, '糖尿病', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2459, '2026-04-01 17:02:30.609407', 'patient_060', '赵强', '男', '72', '177', '63', '160', '78', 62.00, 5.00, 5.00, '内分泌科', NULL, '高血脂', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2460, '2026-04-01 21:38:30.609407', 'patient_068', '李娜', '女', '57', '160', '80', '167', '71', 83.00, 5.00, 3.00, '心内科', NULL, '高血脂', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2461, '2026-04-01 20:05:30.609407', 'patient_040', '张伟', '女', '73', '157', '80', '143', '68', 77.00, 7.00, 4.00, '心内科', NULL, '高血脂', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2462, '2026-04-01 19:23:30.609407', 'patient_028', '孙丽', '男', '53', '175', '72', '108', '105', 93.00, 7.00, 3.00, '消化内科', NULL, '糖尿病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2463, '2026-04-01 18:32:30.609407', 'patient_035', '孙丽', '女', '43', '158', '71', '124', '83', 65.00, 8.00, 6.00, '神经内科', NULL, '高血脂', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2464, '2026-04-01 22:23:30.609407', 'patient_032', '张伟', '女', '36', '164', '83', '138', '63', 99.00, 4.00, 2.00, '内分泌科', NULL, '高血压', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2465, '2026-04-01 17:40:30.609407', 'patient_012', '张伟', '男', '52', '162', '84', '161', '84', 59.00, 7.00, 6.00, '消化内科', NULL, '高血压', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2466, '2026-04-02 03:34:30.609407', 'patient_021', '郑涛', '女', '64', '181', '78', '149', '98', 64.00, 6.00, 6.00, '心内科', NULL, '冠心病', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2467, '2026-04-01 17:53:30.609407', 'patient_036', '王芳', '男', '53', '169', '53', '122', '100', 79.00, 7.00, 4.00, '消化内科', NULL, '冠心病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2468, '2026-04-02 00:11:30.609407', 'patient_083', '李娜', '女', '36', '178', '69', '140', '95', 69.00, 10.00, 5.00, '心内科', NULL, '高血压', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2469, '2026-04-02 00:24:30.609407', 'patient_093', '张伟', '男', '58', '157', '52', '148', '81', 69.00, 4.00, 6.00, '消化内科', NULL, '高血脂', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2470, '2026-04-02 03:05:30.609407', 'patient_021', '张伟', '女', '74', '173', '69', '156', '87', 78.00, 7.00, 4.00, '消化内科', NULL, '高血压', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2471, '2026-04-02 23:42:30.609407', 'patient_078', '孙丽', '女', '40', '155', '51', '127', '85', 102.00, 9.00, 3.00, '神经内科', NULL, '糖尿病', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2472, '2026-04-03 00:31:30.609407', 'patient_064', '张伟', '女', '78', '162', '56', '126', '94', 96.00, 5.00, 6.00, '心内科', NULL, '冠心病', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2473, '2026-04-02 22:34:30.609407', 'patient_027', '吴静', '女', '35', '184', '79', '124', '68', 63.00, 8.00, 2.00, '消化内科', NULL, '高血压', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2474, '2026-04-04 00:18:30.609407', 'patient_012', '孙丽', '男', '32', '161', '52', '116', '61', 64.00, 10.00, 3.00, '内分泌科', NULL, '高血压', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2475, '2026-04-05 03:12:30.609407', 'patient_006', '郑涛', '女', '54', '167', '56', '159', '63', 73.00, 7.00, 2.00, '神经内科', NULL, '高血脂', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2476, '2026-04-04 20:01:30.609407', 'patient_020', '孙丽', '男', '30', '166', '66', '161', '90', 95.00, 10.00, 4.00, '神经内科', NULL, '冠心病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2477, '2026-04-04 21:31:30.609407', 'patient_047', '赵强', '女', '63', '180', '61', '141', '67', 89.00, 11.00, 4.00, '消化内科', NULL, '糖尿病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2478, '2026-04-06 01:17:30.609407', 'patient_024', '吴静', '女', '39', '158', '59', '128', '75', 57.00, 5.00, 5.00, '心内科', NULL, '高血脂', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2479, '2026-04-06 01:49:30.609407', 'patient_006', '赵强', '男', '74', '176', '83', '141', '83', 83.00, 7.00, 6.00, '消化内科', NULL, '糖尿病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2480, '2026-04-06 02:11:30.609407', 'patient_056', '李娜', '男', '32', '170', '63', '159', '73', 62.00, 6.00, 2.00, '心内科', NULL, '高血压', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2481, '2026-04-05 17:14:30.609407', 'patient_015', '张伟', '女', '65', '161', '65', '136', '77', 100.00, 8.00, 6.00, '心内科', NULL, '糖尿病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2482, '2026-04-06 00:13:30.609407', 'patient_061', '郑涛', '女', '48', '178', '74', '103', '60', 80.00, 11.00, 4.00, '内分泌科', NULL, '高血压', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2483, '2026-04-06 00:36:30.609407', 'patient_004', '周明', '女', '46', '162', '51', '113', '62', 96.00, 4.00, 5.00, '消化内科', NULL, '高血脂', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2484, '2026-04-05 22:48:30.609407', 'patient_054', '孙丽', '男', '34', '170', '78', '135', '67', 77.00, 9.00, 5.00, '神经内科', NULL, '高血压', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2485, '2026-04-05 21:25:30.609407', 'patient_013', '周明', '女', '70', '165', '54', '110', '60', 65.00, 4.00, 4.00, '神经内科', NULL, '高血压', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2486, '2026-04-06 02:22:30.609407', 'patient_096', '李娜', '男', '58', '164', '50', '159', '73', 104.00, 7.00, 5.00, '心内科', NULL, '冠心病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2487, '2026-04-05 18:08:30.609407', 'patient_040', '张伟', '女', '56', '161', '69', '134', '67', 60.00, 5.00, 5.00, '内分泌科', NULL, '冠心病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2488, '2026-04-05 20:24:30.609407', 'patient_076', '孙丽', '男', '76', '172', '74', '116', '102', 83.00, 7.00, 4.00, '心内科', NULL, '冠心病', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2489, '2026-04-06 03:29:30.609407', 'patient_042', '郑涛', '女', '53', '183', '80', '120', '95', 82.00, 7.00, 4.00, '内分泌科', NULL, '糖尿病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2490, '2026-04-05 23:01:30.609407', 'patient_011', '张伟', '男', '67', '176', '69', '162', '92', 68.00, 5.00, 6.00, '消化内科', NULL, '冠心病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2491, '2026-04-05 18:05:30.609407', 'patient_040', '孙丽', '男', '35', '171', '57', '156', '105', 102.00, 5.00, 6.00, '内分泌科', NULL, '冠心病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2492, '2026-04-05 17:05:30.609407', 'patient_089', '王芳', '男', '35', '185', '67', '160', '98', 98.00, 6.00, 3.00, '内分泌科', NULL, '高血压', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2493, '2026-04-07 01:31:30.609407', 'patient_085', '孙丽', '女', '48', '161', '66', '107', '98', 93.00, 8.00, 5.00, '心内科', NULL, '冠心病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2494, '2026-04-06 17:51:30.609407', 'patient_060', '王芳', '女', '69', '174', '76', '168', '73', 84.00, 4.00, 3.00, '神经内科', NULL, '高血脂', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2495, '2026-04-06 23:32:30.609407', 'patient_060', '张伟', '男', '56', '179', '72', '147', '77', 72.00, 4.00, 3.00, '内分泌科', NULL, '冠心病', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2496, '2026-04-07 00:24:30.609407', 'patient_083', '李娜', '男', '51', '172', '56', '125', '74', 104.00, 11.00, 6.00, '内分泌科', NULL, '高血压', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2497, '2026-04-06 23:40:30.609407', 'patient_019', '吴静', '男', '57', '162', '50', '131', '66', 97.00, 10.00, 4.00, '神经内科', NULL, '冠心病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2498, '2026-04-06 17:18:30.609407', 'patient_023', '张伟', '男', '75', '181', '77', '137', '96', 80.00, 5.00, 3.00, '内分泌科', NULL, '高血压', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2499, '2026-04-07 00:46:30.609407', 'patient_071', '郑涛', '男', '56', '161', '57', '102', '64', 72.00, 8.00, 3.00, '内分泌科', NULL, '冠心病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2500, '2026-04-07 03:06:30.609407', 'patient_026', '吴静', '男', '57', '161', '68', '143', '75', 74.00, 8.00, 3.00, '心内科', NULL, '糖尿病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2501, '2026-04-06 17:12:30.609407', 'patient_078', '李娜', '女', '41', '185', '86', '103', '94', 61.00, 5.00, 3.00, '内分泌科', NULL, '高血脂', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2502, '2026-04-07 01:40:30.609407', 'patient_100', '李娜', '女', '61', '164', '56', '132', '88', 59.00, 10.00, 3.00, '消化内科', NULL, '糖尿病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2503, '2026-04-06 18:25:30.609407', 'patient_059', '王芳', '女', '44', '159', '83', '101', '92', 105.00, 8.00, 2.00, '消化内科', NULL, '高血脂', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2504, '2026-04-07 02:32:30.609407', 'patient_034', '周明', '女', '77', '162', '73', '117', '84', 87.00, 11.00, 2.00, '心内科', NULL, '糖尿病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2505, '2026-04-06 17:55:30.609407', 'patient_010', '周明', '男', '58', '160', '58', '149', '89', 60.00, 6.00, 4.00, '内分泌科', NULL, '冠心病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2506, '2026-04-06 16:50:30.609407', 'patient_057', '郑涛', '男', '39', '155', '84', '130', '62', 67.00, 5.00, 6.00, '神经内科', NULL, '冠心病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2507, '2026-04-07 20:24:30.609407', 'patient_088', '赵强', '男', '73', '182', '81', '115', '104', 79.00, 10.00, 3.00, '神经内科', NULL, '糖尿病', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2508, '2026-04-07 17:11:30.609407', 'patient_066', '李娜', '女', '72', '173', '78', '104', '100', 65.00, 6.00, 3.00, '心内科', NULL, '冠心病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2509, '2026-04-09 02:45:30.609407', 'patient_081', '郑涛', '男', '75', '176', '62', '120', '88', 84.00, 5.00, 5.00, '消化内科', NULL, '冠心病', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2510, '2026-04-08 16:42:30.609407', 'patient_091', '孙丽', '女', '45', '185', '67', '159', '82', 81.00, 4.00, 2.00, '心内科', NULL, '冠心病', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2511, '2026-04-08 17:34:30.609407', 'patient_017', '李娜', '女', '47', '175', '55', '116', '80', 97.00, 5.00, 3.00, '内分泌科', NULL, '高血脂', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2512, '2026-04-09 02:39:30.609407', 'patient_059', '王芳', '女', '56', '158', '57', '110', '88', 77.00, 7.00, 5.00, '神经内科', NULL, '糖尿病', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2513, '2026-04-08 17:05:30.609407', 'patient_081', '张伟', '女', '71', '168', '79', '133', '67', 95.00, 8.00, 3.00, '心内科', NULL, '糖尿病', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2514, '2026-04-09 00:48:30.609407', 'patient_020', '孙丽', '女', '54', '160', '60', '135', '88', 68.00, 12.00, 4.00, '内分泌科', NULL, '高血压', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2515, '2026-04-08 22:38:30.609407', 'patient_003', '吴静', '女', '80', '168', '84', '105', '95', 102.00, 10.00, 3.00, '内分泌科', NULL, '高血压', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2516, '2026-04-08 21:49:30.609407', 'patient_031', '吴静', '男', '73', '173', '80', '123', '60', 68.00, 5.00, 3.00, '消化内科', NULL, '高血压', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2517, '2026-04-09 02:28:30.609407', 'patient_058', '郑涛', '女', '69', '170', '66', '144', '86', 79.00, 6.00, 3.00, '内分泌科', NULL, '糖尿病', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2518, '2026-04-09 02:11:30.609407', 'patient_040', '李娜', '女', '43', '170', '65', '163', '90', 97.00, 4.00, 3.00, '神经内科', NULL, '冠心病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2519, '2026-04-08 18:50:30.609407', 'patient_100', '张伟', '女', '31', '178', '89', '115', '97', 80.00, 5.00, 5.00, '心内科', NULL, '高血压', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2520, '2026-04-09 02:27:30.609407', 'patient_087', '李娜', '女', '39', '181', '76', '108', '61', 86.00, 6.00, 4.00, '消化内科', NULL, '高血脂', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2521, '2026-04-10 19:31:30.609407', 'patient_021', '赵强', '女', '36', '185', '64', '143', '88', 74.00, 9.00, 2.00, '神经内科', NULL, '糖尿病', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2522, '2026-04-11 01:40:30.609407', 'patient_025', '吴静', '女', '58', '168', '89', '148', '71', 101.00, 10.00, 5.00, '内分泌科', NULL, '冠心病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2523, '2026-04-12 03:27:30.609407', 'patient_098', '郑涛', '女', '43', '179', '62', '130', '92', 70.00, 8.00, 6.00, '心内科', NULL, '冠心病', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2524, '2026-04-11 17:04:30.609407', 'patient_030', '李娜', '女', '72', '156', '58', '131', '99', 93.00, 11.00, 6.00, '内分泌科', NULL, '糖尿病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2525, '2026-04-11 19:49:30.609407', 'patient_016', '王芳', '男', '63', '172', '52', '170', '96', 58.00, 8.00, 5.00, '神经内科', NULL, '高血压', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2526, '2026-04-11 23:55:30.609407', 'patient_052', '周明', '男', '35', '182', '68', '154', '96', 98.00, 4.00, 2.00, '心内科', NULL, '冠心病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2527, '2026-04-11 19:42:30.609407', 'patient_085', '李娜', '男', '50', '165', '55', '105', '74', 80.00, 6.00, 3.00, '内分泌科', NULL, '糖尿病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2528, '2026-04-11 19:19:30.609407', 'patient_012', '赵强', '女', '71', '156', '68', '153', '72', 64.00, 6.00, 6.00, '神经内科', NULL, '高血脂', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2529, '2026-04-12 20:01:30.609407', 'patient_078', '孙丽', '女', '67', '176', '76', '147', '93', 90.00, 5.00, 4.00, '心内科', NULL, '高血脂', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2530, '2026-04-12 18:26:30.609407', 'patient_026', '王芳', '男', '70', '157', '55', '133', '70', 81.00, 5.00, 3.00, '消化内科', NULL, '冠心病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2531, '2026-04-12 22:00:30.609407', 'patient_021', '周明', '男', '53', '159', '82', '143', '78', 88.00, 9.00, 4.00, '心内科', NULL, '冠心病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2532, '2026-04-13 01:00:30.609407', 'patient_025', '李娜', '男', '67', '157', '80', '109', '66', 81.00, 6.00, 5.00, '神经内科', NULL, '糖尿病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2533, '2026-04-12 18:58:30.609407', 'patient_084', '李娜', '女', '45', '165', '81', '133', '71', 69.00, 6.00, 6.00, '消化内科', NULL, '高血压', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2534, '2026-04-13 00:18:30.609407', 'patient_005', '张伟', '男', '54', '178', '58', '103', '66', 85.00, 4.00, 5.00, '消化内科', NULL, '高血压', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2535, '2026-04-13 01:44:30.609407', 'patient_060', '孙丽', '男', '72', '175', '75', '145', '75', 63.00, 5.00, 2.00, '神经内科', NULL, '冠心病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2536, '2026-04-12 20:46:30.609407', 'patient_002', '张伟', '男', '51', '178', '72', '153', '63', 57.00, 10.00, 5.00, '消化内科', NULL, '冠心病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2537, '2026-04-12 20:00:30.609407', 'patient_046', '王芳', '男', '64', '159', '90', '158', '89', 87.00, 4.00, 3.00, '神经内科', NULL, '高血脂', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2538, '2026-04-12 22:04:30.609407', 'patient_026', '李娜', '男', '72', '165', '57', '103', '91', 89.00, 7.00, 5.00, '消化内科', NULL, '高血压', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2539, '2026-04-12 19:49:30.609407', 'patient_086', '赵强', '男', '73', '182', '58', '147', '103', 103.00, 7.00, 2.00, '内分泌科', NULL, '冠心病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2540, '2026-04-12 21:43:30.609407', 'patient_094', '王芳', '男', '73', '181', '51', '155', '74', 78.00, 11.00, 3.00, '内分泌科', NULL, '糖尿病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2541, '2026-04-14 01:01:30.609407', 'patient_096', '张伟', '女', '61', '166', '57', '139', '100', 88.00, 11.00, 6.00, '心内科', NULL, '高血压', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2542, '2026-04-13 22:16:30.609407', 'patient_019', '郑涛', '男', '38', '155', '72', '131', '83', 84.00, 7.00, 5.00, '内分泌科', NULL, '糖尿病', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2543, '2026-04-14 03:39:30.609407', 'patient_041', '张伟', '男', '41', '171', '58', '144', '91', 80.00, 6.00, 6.00, '消化内科', NULL, '高血脂', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2544, '2026-04-13 23:29:30.609407', 'patient_093', '王芳', '男', '80', '172', '81', '141', '78', 81.00, 7.00, 4.00, '心内科', NULL, '高血压', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2545, '2026-04-14 01:00:30.609407', 'patient_060', '吴静', '男', '70', '164', '69', '110', '102', 93.00, 4.00, 3.00, '内分泌科', NULL, '糖尿病', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2546, '2026-04-13 18:39:30.609407', 'patient_066', '孙丽', '男', '52', '184', '90', '137', '64', 91.00, 4.00, 4.00, '神经内科', NULL, '糖尿病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2547, '2026-04-14 02:31:30.609407', 'patient_004', '李娜', '女', '39', '185', '70', '136', '103', 95.00, 4.00, 3.00, '神经内科', NULL, '糖尿病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2548, '2026-04-13 23:48:30.609407', 'patient_044', '孙丽', '女', '57', '155', '52', '116', '105', 89.00, 5.00, 2.00, '心内科', NULL, '糖尿病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2549, '2026-04-14 21:29:30.609407', 'patient_052', '李娜', '女', '72', '178', '77', '110', '66', 67.00, 6.00, 3.00, '内分泌科', NULL, '糖尿病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2550, '2026-04-15 01:30:30.609407', 'patient_064', '赵强', '男', '45', '165', '90', '152', '63', 85.00, 7.00, 5.00, '心内科', NULL, '高血压', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2551, '2026-04-14 17:06:30.609407', 'patient_023', '吴静', '男', '71', '167', '67', '161', '80', 76.00, 4.00, 5.00, '内分泌科', NULL, '高血压', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2552, '2026-04-14 17:30:30.609407', 'patient_055', '孙丽', '女', '79', '156', '56', '169', '94', 60.00, 10.00, 6.00, '神经内科', NULL, '冠心病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2553, '2026-04-14 20:55:30.609407', 'patient_057', '孙丽', '男', '41', '162', '68', '153', '96', 78.00, 11.00, 3.00, '心内科', NULL, '高血压', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2554, '2026-04-14 17:24:30.609407', 'patient_049', '吴静', '男', '38', '182', '58', '127', '82', 90.00, 11.00, 5.00, '心内科', NULL, '高血压', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2555, '2026-04-14 22:19:30.609407', 'patient_028', '赵强', '男', '74', '167', '89', '163', '88', 67.00, 10.00, 5.00, '心内科', NULL, '糖尿病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2556, '2026-04-15 02:10:30.609407', 'patient_001', '孙丽', '男', '31', '177', '55', '145', '71', 97.00, 9.00, 5.00, '消化内科', NULL, '高血脂', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2557, '2026-04-15 01:45:30.609407', 'patient_040', '张伟', '男', '35', '164', '63', '115', '91', 77.00, 6.00, 3.00, '神经内科', NULL, '高血压', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2558, '2026-04-14 20:35:30.609407', 'patient_063', '王芳', '女', '73', '184', '57', '163', '88', 81.00, 9.00, 4.00, '消化内科', NULL, '高血脂', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2559, '2026-04-15 03:35:30.609407', 'patient_059', '孙丽', '男', '56', '174', '64', '109', '89', 60.00, 5.00, 6.00, '神经内科', NULL, '高血压', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2560, '2026-04-14 21:39:30.609407', 'patient_042', '王芳', '女', '41', '159', '50', '169', '74', 60.00, 7.00, 4.00, '内分泌科', NULL, '高血压', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2561, '2026-04-15 17:59:30.609407', 'patient_059', '郑涛', '男', '30', '161', '73', '155', '71', 103.00, 10.00, 6.00, '消化内科', NULL, '糖尿病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2562, '2026-04-15 21:15:30.609407', 'patient_066', '周明', '男', '58', '168', '80', '158', '70', 55.00, 11.00, 4.00, '内分泌科', NULL, '高血脂', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2563, '2026-04-15 20:45:30.609407', 'patient_069', '张伟', '女', '63', '172', '55', '141', '78', 77.00, 6.00, 5.00, '神经内科', NULL, '糖尿病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2564, '2026-04-15 21:08:30.609407', 'patient_066', '郑涛', '男', '52', '166', '62', '158', '86', 76.00, 4.00, 6.00, '神经内科', NULL, '糖尿病', '偶尔', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2565, '2026-04-15 19:49:30.609407', 'patient_014', '李娜', '女', '73', '172', '87', '111', '62', 79.00, 8.00, 3.00, '心内科', NULL, '糖尿病', '是', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2566, '2026-04-15 19:16:30.609407', 'patient_097', '孙丽', '男', '77', '183', '54', '105', '68', 87.00, 8.00, 4.00, '心内科', NULL, '冠心病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2567, '2026-04-16 00:28:30.609407', 'patient_023', '郑涛', '女', '52', '170', '80', '109', '89', 59.00, 6.00, 6.00, '消化内科', NULL, '糖尿病', '否', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2568, '2026-04-15 20:41:30.609407', 'patient_093', '孙丽', '男', '60', '164', '58', '121', '64', 105.00, 5.00, 6.00, '消化内科', NULL, '高血压', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2569, '2026-04-16 03:20:30.609407', 'patient_076', '郑涛', '男', '62', '181', '76', '165', '72', 103.00, 9.00, 6.00, '内分泌科', NULL, '冠心病', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2570, '2026-04-16 02:46:30.609407', 'patient_045', '吴静', '女', '51', '184', '80', '155', '84', 93.00, 9.00, 2.00, '心内科', NULL, '高血脂', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2571, '2026-04-16 19:45:30.609407', 'patient_010', '吴静', '女', '41', '161', '89', '127', '79', 60.00, 11.00, 2.00, '神经内科', NULL, '高血压', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2572, '2026-04-16 21:05:30.609407', 'patient_092', '赵强', '男', '31', '178', '59', '150', '99', 62.00, 10.00, 3.00, '心内科', NULL, '高血压', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2573, '2026-04-16 20:06:30.609407', 'patient_007', '王芳', '女', '41', '178', '62', '148', '65', 89.00, 10.00, 6.00, '心内科', NULL, '糖尿病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2574, '2026-04-17 02:47:30.609407', 'patient_014', '吴静', '男', '40', '181', '75', '147', '88', 58.00, 4.00, 4.00, '消化内科', NULL, '冠心病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2575, '2026-04-16 17:33:30.609407', 'patient_034', '张伟', '男', '75', '169', '64', '143', '90', 61.00, 10.00, 4.00, '内分泌科', NULL, '高血脂', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2576, '2026-04-16 21:34:30.609407', 'patient_031', '周明', '男', '68', '157', '59', '112', '68', 91.00, 11.00, 2.00, '消化内科', NULL, '高血脂', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2577, '2026-04-16 17:40:30.609407', 'patient_060', '王芳', '女', '51', '159', '77', '120', '79', 68.00, 10.00, 4.00, '消化内科', NULL, '高血脂', '偶尔', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2578, '2026-04-17 00:38:30.609407', 'patient_080', '李娜', '女', '31', '156', '81', '129', '77', 105.00, 10.00, 3.00, '内分泌科', NULL, '冠心病', '是', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2579, '2026-04-17 03:32:30.609407', 'patient_087', '吴静', '男', '47', '158', '59', '139', '90', 102.00, 6.00, 4.00, '内分泌科', NULL, '高血压', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2580, '2026-04-16 19:02:30.609407', 'patient_066', '张伟', '男', '64', '161', '51', '104', '105', 67.00, 6.00, 5.00, '内分泌科', NULL, '高血脂', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2581, '2026-04-16 22:05:30.609407', 'patient_045', '张伟', '女', '68', '175', '61', '119', '101', 73.00, 8.00, 5.00, '神经内科', NULL, '高血脂', '否', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2582, '2026-04-17 02:52:30.609407', 'patient_049', '郑涛', '男', '63', '171', '54', '148', '94', 89.00, 5.00, 4.00, '心内科', NULL, '冠心病', '偶尔', '偶尔', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2583, '2026-04-16 22:30:30.609407', 'patient_030', '周明', '女', '79', '165', '72', '123', '60', 91.00, 9.00, 5.00, '神经内科', NULL, '糖尿病', '是', '是', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2584, '2026-04-16 23:51:30.609407', 'patient_016', '吴静', '男', '33', '167', '69', '126', '79', 91.00, 8.00, 4.00, '内分泌科', NULL, '高血脂', '否', '否', NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2704, '2026-04-18 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '127', '74', 79.00, 6.06, 4.55, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2703, '2026-04-17 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '125', '79', 66.00, 5.38, 4.31, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2702, '2026-04-16 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '117', '81', 65.00, 5.14, 4.44, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2701, '2026-04-15 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '128', '79', 84.00, 5.34, 5.46, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2700, '2026-04-14 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '121', '77', 66.00, 6.31, 5.03, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2699, '2026-04-13 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '114', '77', 82.00, 5.67, 5.20, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2698, '2026-04-12 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '125', '83', 69.00, 6.11, 4.32, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2697, '2026-04-11 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '112', '76', 68.00, 5.53, 4.75, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2696, '2026-04-10 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '120', '82', 82.00, 6.27, 4.77, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2695, '2026-04-09 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '112', '84', 76.00, 5.19, 4.82, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2694, '2026-04-08 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '116', '77', 82.00, 5.70, 5.00, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2693, '2026-04-07 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '133', '76', 65.00, 5.33, 5.06, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2692, '2026-04-06 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '119', '81', 81.00, 5.81, 5.39, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2691, '2026-04-05 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '126', '86', 80.00, 5.09, 5.19, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2690, '2026-04-04 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '127', '83', 80.00, 5.24, 4.38, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2689, '2026-04-03 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '110', '77', 73.00, 5.47, 4.92, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2688, '2026-04-02 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '114', '78', 77.00, 5.11, 4.76, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2687, '2026-04-01 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '111', '85', 70.00, 5.41, 5.27, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2686, '2026-03-31 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '120', '77', 81.00, 5.81, 5.00, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2685, '2026-03-30 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '124', '78', 81.00, 5.71, 4.46, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2684, '2026-03-29 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '116', '81', 75.00, 6.26, 5.08, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2683, '2026-03-28 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '114', '76', 65.00, 5.10, 4.06, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2682, '2026-03-27 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '117', '77', 68.00, 5.68, 5.28, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2681, '2026-03-26 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '135', '77', 76.00, 5.94, 5.04, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2680, '2026-03-25 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '132', '87', 72.00, 5.04, 4.23, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2679, '2026-03-24 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '120', '77', 82.00, 5.78, 5.25, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2678, '2026-03-23 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '125', '88', 80.00, 5.18, 4.22, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2677, '2026-03-22 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '121', '85', 69.00, 6.06, 5.46, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2676, '2026-03-21 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '126', '76', 66.00, 5.86, 4.43, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2675, '2026-03-20 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '119', '79', 67.00, 5.67, 4.81, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2674, '2026-03-19 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '124', '85', 71.00, 5.13, 5.35, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2673, '2026-03-18 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '121', '81', 64.00, 5.86, 4.34, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2672, '2026-03-17 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '112', '86', 80.00, 6.33, 5.12, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2671, '2026-03-16 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '116', '81', 65.00, 5.14, 4.63, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2670, '2026-03-15 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '134', '86', 68.00, 6.25, 4.80, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2669, '2026-03-14 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '117', '78', 82.00, 5.75, 4.80, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2668, '2026-03-13 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '117', '74', 84.00, 5.92, 5.21, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2667, '2026-03-12 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '117', '88', 83.00, 5.89, 4.14, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2666, '2026-03-11 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '123', '73', 77.00, 6.49, 4.61, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2665, '2026-03-10 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '118', '83', 75.00, 6.10, 4.79, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2664, '2026-03-09 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '118', '77', 72.00, 5.77, 5.03, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2663, '2026-03-08 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '118', '73', 66.00, 5.96, 4.29, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2662, '2026-03-07 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '129', '87', 83.00, 6.24, 5.45, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2661, '2026-03-06 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '128', '79', 77.00, 5.16, 4.35, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2660, '2026-03-05 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '113', '77', 66.00, 5.87, 4.94, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2659, '2026-03-04 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '112', '79', 65.00, 5.15, 5.20, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2658, '2026-03-03 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '119', '76', 72.00, 5.69, 5.15, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2657, '2026-03-02 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '115', '81', 65.00, 5.31, 4.33, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2656, '2026-03-01 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '112', '77', 66.00, 6.11, 4.49, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2655, '2026-02-28 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '129', '81', 84.00, 5.20, 4.70, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2654, '2026-02-27 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '114', '73', 82.00, 6.00, 4.77, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2653, '2026-02-26 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '132', '75', 66.00, 6.16, 5.07, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2652, '2026-02-25 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '112', '74', 81.00, 5.27, 4.79, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2651, '2026-02-24 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '113', '82', 83.00, 5.09, 5.37, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2650, '2026-02-23 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '126', '75', 73.00, 5.04, 4.97, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2649, '2026-02-22 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '110', '77', 82.00, 6.25, 4.33, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2648, '2026-02-21 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '132', '80', 83.00, 5.23, 4.29, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2647, '2026-02-20 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '120', '79', 76.00, 5.97, 4.27, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2646, '2026-02-19 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '116', '87', 73.00, 5.92, 4.12, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2645, '2026-02-18 11:51:50.000000', 'user001', '张三', '男', '35', '170', '70', '112', '76', 75.00, 6.35, 4.14, NULL, NULL, '健康体检', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2705, '2026-04-17 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.54622834935466', '120', '72', 77.00, 4.00, 211.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '6.335004143287738', '无', '无', '77', NULL);
INSERT INTO `jiankangshuju` VALUES (2706, '2026-04-15 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.64456840659513', '117', '84', 84.00, 7.00, 159.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周1次', '8.86922890211655', '无', '无', '52', NULL);
INSERT INTO `jiankangshuju` VALUES (2707, '2026-04-13 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.33651496820592', '118', '84', 89.00, 7.00, 208.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周1次', '7.207027013048439', '无', '无', '179', NULL);
INSERT INTO `jiankangshuju` VALUES (2708, '2026-04-11 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.0130775256821', '137', '71', 82.00, 4.00, 211.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '6.949070975847093', '无', '无', '78', NULL);
INSERT INTO `jiankangshuju` VALUES (2709, '2026-04-09 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.18492005920402', '111', '89', 83.00, 5.00, 201.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周3次', '7.378826902711989', '无', '无', '50', NULL);
INSERT INTO `jiankangshuju` VALUES (2710, '2026-04-07 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.61176043153087', '114', '76', 86.00, 7.00, 156.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周1次', '6.34722241307926', '无', '无', '101', NULL);
INSERT INTO `jiankangshuju` VALUES (2711, '2026-04-05 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.8408077705461', '117', '82', 65.00, 7.00, 160.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '7.7507614887259955', '无', '无', '176', NULL);
INSERT INTO `jiankangshuju` VALUES (2712, '2026-04-03 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.98141999670423', '115', '90', 79.00, 4.00, 172.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周3次', '8.851189050297227', '无', '无', '102', NULL);
INSERT INTO `jiankangshuju` VALUES (2713, '2026-04-01 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.40072515318023', '131', '76', 88.00, 6.00, 151.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周3次', '8.426877209983314', '无', '无', '67', NULL);
INSERT INTO `jiankangshuju` VALUES (2714, '2026-03-30 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.07538014931252', '110', '71', 89.00, 5.00, 176.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周1次', '8.473168920480397', '无', '无', '180', NULL);
INSERT INTO `jiankangshuju` VALUES (2715, '2026-03-28 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.18811483163279', '126', '76', 79.00, 7.00, 173.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '8.630425956349544', '无', '无', '97', NULL);
INSERT INTO `jiankangshuju` VALUES (2716, '2026-03-26 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.6230650988506', '130', '79', 83.00, 5.00, 219.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '8.72563267458731', '无', '无', '198', NULL);
INSERT INTO `jiankangshuju` VALUES (2717, '2026-03-24 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.00306633822271', '128', '72', 86.00, 6.00, 155.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '6.13889468578558', '无', '无', '112', NULL);
INSERT INTO `jiankangshuju` VALUES (2718, '2026-03-22 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.93160887945173', '114', '74', 86.00, 5.00, 166.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周1次', '6.625921955230594', '无', '无', '55', NULL);
INSERT INTO `jiankangshuju` VALUES (2719, '2026-03-20 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.89868959768306', '130', '77', 70.00, 5.00, 156.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '6.762396425452907', '无', '无', '67', NULL);
INSERT INTO `jiankangshuju` VALUES (2720, '2026-03-18 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.20989491787034', '118', '76', 77.00, 4.00, 169.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '8.84394181523977', '无', '无', '187', NULL);
INSERT INTO `jiankangshuju` VALUES (2721, '2026-03-16 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.96498841616287', '134', '89', 60.00, 7.00, 211.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周3次', '8.841931627447357', '无', '无', '80', NULL);
INSERT INTO `jiankangshuju` VALUES (2722, '2026-03-14 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.05388925868446', '121', '75', 83.00, 5.00, 178.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '6.050003763603906', '无', '无', '112', NULL);
INSERT INTO `jiankangshuju` VALUES (2723, '2026-03-12 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.59163083132724', '116', '75', 75.00, 7.00, 166.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '6.248615359851012', '无', '无', '164', NULL);
INSERT INTO `jiankangshuju` VALUES (2724, '2026-03-10 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.47627119574673', '129', '77', 85.00, 7.00, 173.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '7.135403562447063', '无', '无', '143', NULL);
INSERT INTO `jiankangshuju` VALUES (2725, '2026-03-08 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.2554247103543', '121', '83', 61.00, 4.00, 192.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '7.904669969730553', '无', '无', '67', NULL);
INSERT INTO `jiankangshuju` VALUES (2726, '2026-03-06 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.19199992777013', '117', '86', 88.00, 4.00, 174.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '8.963475969473931', '无', '无', '160', NULL);
INSERT INTO `jiankangshuju` VALUES (2727, '2026-03-04 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.255264231482', '129', '70', 75.00, 4.00, 168.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '8.336551241961434', '无', '无', '132', NULL);
INSERT INTO `jiankangshuju` VALUES (2728, '2026-03-02 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.45243399392649', '136', '73', 81.00, 4.00, 150.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周1次', '7.885411577825273', '无', '无', '110', NULL);
INSERT INTO `jiankangshuju` VALUES (2729, '2026-02-28 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.20216048912245', '125', '90', 72.00, 6.00, 164.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '8.244948631871832', '无', '无', '71', NULL);
INSERT INTO `jiankangshuju` VALUES (2730, '2026-02-26 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.29405681715926', '136', '83', 62.00, 5.00, 193.00, '内科', '门诊', '常规检查', '偶尔', '偶尔', '每周3次', '6.843333890745667', '无', '无', '194', NULL);
INSERT INTO `jiankangshuju` VALUES (2731, '2026-02-24 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.85110240397609', '113', '88', 70.00, 7.00, 189.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周1次', '7.929563479316772', '无', '无', '144', NULL);
INSERT INTO `jiankangshuju` VALUES (2732, '2026-02-22 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.46872422043594', '121', '81', 70.00, 4.00, 199.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '7.878076315104703', '无', '无', '78', NULL);
INSERT INTO `jiankangshuju` VALUES (2733, '2026-02-20 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.27377760635954', '125', '73', 87.00, 4.00, 212.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周3次', '6.856295791197492', '无', '无', '148', NULL);
INSERT INTO `jiankangshuju` VALUES (2734, '2026-02-18 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.37934023420443', '134', '72', 81.00, 5.00, 173.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周1次', '6.92548841998394', '无', '无', '183', NULL);
INSERT INTO `jiankangshuju` VALUES (2735, '2026-02-16 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.16655373920271', '127', '78', 82.00, 6.00, 176.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '8.952284488334808', '无', '无', '166', NULL);
INSERT INTO `jiankangshuju` VALUES (2736, '2026-02-14 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.99403924675903', '130', '72', 72.00, 7.00, 194.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '8.474533437231138', '无', '无', '187', NULL);
INSERT INTO `jiankangshuju` VALUES (2737, '2026-02-12 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.47506389460683', '122', '70', 70.00, 7.00, 217.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '8.607336633158425', '无', '无', '113', NULL);
INSERT INTO `jiankangshuju` VALUES (2738, '2026-02-10 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.02639898863163', '133', '90', 88.00, 6.00, 218.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周1次', '8.398396827202907', '无', '无', '127', NULL);
INSERT INTO `jiankangshuju` VALUES (2739, '2026-02-08 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.48605138844748', '132', '72', 83.00, 7.00, 172.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '8.054013913659235', '无', '无', '81', NULL);
INSERT INTO `jiankangshuju` VALUES (2740, '2026-02-06 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.37162724321256', '139', '90', 70.00, 5.00, 166.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '6.656085119124426', '无', '无', '147', NULL);
INSERT INTO `jiankangshuju` VALUES (2741, '2026-02-04 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.52111002999891', '136', '79', 63.00, 7.00, 197.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '7.284428361992299', '无', '无', '81', NULL);
INSERT INTO `jiankangshuju` VALUES (2742, '2026-02-02 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.09592988524224', '128', '84', 70.00, 4.00, 191.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周1次', '7.085902689027666', '无', '无', '195', NULL);
INSERT INTO `jiankangshuju` VALUES (2743, '2026-01-31 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.0880483521166', '124', '86', 63.00, 5.00, 163.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '6.772170051374632', '无', '无', '191', NULL);
INSERT INTO `jiankangshuju` VALUES (2744, '2026-01-29 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.91584652588328', '132', '86', 81.00, 5.00, 180.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '6.990723008175166', '无', '无', '165', NULL);
INSERT INTO `jiankangshuju` VALUES (2745, '2026-01-27 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.38654450887277', '135', '81', 88.00, 6.00, 188.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '8.633860249294855', '无', '无', '132', NULL);
INSERT INTO `jiankangshuju` VALUES (2746, '2026-01-25 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.63332888069317', '115', '77', 90.00, 6.00, 193.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周3次', '7.805667119073009', '无', '无', '192', NULL);
INSERT INTO `jiankangshuju` VALUES (2747, '2026-01-23 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.07969069887515', '119', '79', 84.00, 6.00, 219.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '6.040307016882636', '无', '无', '184', NULL);
INSERT INTO `jiankangshuju` VALUES (2748, '2026-01-21 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.09431935870595', '120', '85', 89.00, 4.00, 174.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周3次', '8.321800676238723', '无', '无', '138', NULL);
INSERT INTO `jiankangshuju` VALUES (2749, '2026-01-19 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.45475018676575', '116', '74', 75.00, 6.00, 180.00, '内科', '门诊', '常规检查', '偶尔', '偶尔', '每周1次', '8.992685112789673', '无', '无', '148', NULL);
INSERT INTO `jiankangshuju` VALUES (2750, '2026-01-17 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.88409550763122', '136', '71', 76.00, 7.00, 179.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '8.904644180015078', '无', '无', '141', NULL);
INSERT INTO `jiankangshuju` VALUES (2751, '2026-01-15 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.61177913056447', '134', '88', 67.00, 7.00, 217.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '7.975968198898026', '无', '无', '121', NULL);
INSERT INTO `jiankangshuju` VALUES (2752, '2026-01-13 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.54236846343653', '123', '90', 80.00, 6.00, 163.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '6.019102239751547', '无', '无', '166', NULL);
INSERT INTO `jiankangshuju` VALUES (2753, '2026-01-11 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.69919304242919', '116', '73', 69.00, 5.00, 193.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '6.6598561606059645', '无', '无', '148', NULL);
INSERT INTO `jiankangshuju` VALUES (2754, '2026-01-09 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.03645406637561', '132', '77', 79.00, 5.00, 180.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周1次', '6.020492413046875', '无', '无', '70', NULL);
INSERT INTO `jiankangshuju` VALUES (2755, '2026-01-07 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.22880832406938', '123', '89', 64.00, 7.00, 186.00, '内科', '门诊', '常规检查', '偶尔', '偶尔', '每周1次', '8.279107597008013', '无', '无', '78', NULL);
INSERT INTO `jiankangshuju` VALUES (2756, '2026-01-05 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.99620567972057', '121', '72', 62.00, 5.00, 177.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '6.881276867341896', '无', '无', '193', NULL);
INSERT INTO `jiankangshuju` VALUES (2757, '2026-01-03 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.34681717339782', '130', '88', 64.00, 6.00, 196.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周3次', '6.370692116662631', '无', '无', '133', NULL);
INSERT INTO `jiankangshuju` VALUES (2758, '2026-01-01 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.38779101140366', '119', '87', 69.00, 5.00, 212.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '7.042845134536261', '无', '无', '183', NULL);
INSERT INTO `jiankangshuju` VALUES (2759, '2025-12-30 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.33455727974257', '139', '73', 73.00, 6.00, 183.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '7.213194521887776', '无', '无', '172', NULL);
INSERT INTO `jiankangshuju` VALUES (2760, '2025-12-28 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.72877676298776', '129', '85', 82.00, 4.00, 214.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '8.124389115070645', '无', '无', '51', NULL);
INSERT INTO `jiankangshuju` VALUES (2761, '2025-12-26 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.83573760131704', '122', '78', 61.00, 4.00, 213.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '6.702812360797718', '无', '无', '130', NULL);
INSERT INTO `jiankangshuju` VALUES (2762, '2025-12-24 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.98463428210576', '123', '80', 76.00, 6.00, 176.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '7.6893733415850125', '无', '无', '138', NULL);
INSERT INTO `jiankangshuju` VALUES (2763, '2025-12-22 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.08141602455417', '111', '86', 79.00, 6.00, 206.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '7.331075242326187', '无', '无', '163', NULL);
INSERT INTO `jiankangshuju` VALUES (2764, '2025-12-20 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.79691674623393', '118', '76', 76.00, 6.00, 179.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '6.5551233292296756', '无', '无', '153', NULL);
INSERT INTO `jiankangshuju` VALUES (2765, '2025-12-18 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.24817872258643', '138', '79', 79.00, 6.00, 190.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '7.616634012058944', '无', '无', '172', NULL);
INSERT INTO `jiankangshuju` VALUES (2766, '2025-12-16 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.95646771305678', '138', '81', 74.00, 7.00, 206.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '6.509765678346857', '无', '无', '122', NULL);
INSERT INTO `jiankangshuju` VALUES (2767, '2025-12-14 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.2205058203871', '127', '77', 68.00, 7.00, 217.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '6.799712341356793', '无', '无', '140', NULL);
INSERT INTO `jiankangshuju` VALUES (2768, '2025-12-12 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.89503991488954', '134', '83', 88.00, 6.00, 169.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '7.920633712032297', '无', '无', '55', NULL);
INSERT INTO `jiankangshuju` VALUES (2769, '2025-12-10 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.23568205176008', '140', '82', 60.00, 7.00, 183.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '6.537233492329325', '无', '无', '110', NULL);
INSERT INTO `jiankangshuju` VALUES (2770, '2025-12-08 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.33172863412044', '132', '82', 66.00, 7.00, 177.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '7.207071377696016', '无', '无', '180', NULL);
INSERT INTO `jiankangshuju` VALUES (2771, '2025-12-06 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.81667054256263', '130', '78', 75.00, 5.00, 204.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周3次', '8.471068270862403', '无', '无', '57', NULL);
INSERT INTO `jiankangshuju` VALUES (2772, '2025-12-04 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.14974936522574', '116', '80', 73.00, 7.00, 187.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周1次', '7.639218160022491', '无', '无', '184', NULL);
INSERT INTO `jiankangshuju` VALUES (2773, '2025-12-02 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.46721007543206', '111', '89', 68.00, 6.00, 156.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '6.678157041323241', '无', '无', '130', NULL);
INSERT INTO `jiankangshuju` VALUES (2774, '2025-11-30 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.93667456816512', '128', '79', 76.00, 4.00, 190.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '7.140515322144707', '无', '无', '143', NULL);
INSERT INTO `jiankangshuju` VALUES (2775, '2025-11-28 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.59330023203333', '112', '77', 60.00, 4.00, 179.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '7.6773478545795975', '无', '无', '172', NULL);
INSERT INTO `jiankangshuju` VALUES (2776, '2025-11-26 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.81043417855876', '130', '82', 76.00, 7.00, 161.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周1次', '7.518038232700018', '无', '无', '171', NULL);
INSERT INTO `jiankangshuju` VALUES (2777, '2025-11-24 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.8222255750367', '137', '82', 81.00, 5.00, 202.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '7.000681022876284', '无', '无', '199', NULL);
INSERT INTO `jiankangshuju` VALUES (2778, '2025-11-22 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.50250867560652', '139', '83', 61.00, 4.00, 215.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周3次', '6.856120239605744', '无', '无', '175', NULL);
INSERT INTO `jiankangshuju` VALUES (2779, '2025-11-20 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.89893844948661', '132', '89', 66.00, 5.00, 159.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周3次', '8.359137168983764', '无', '无', '64', NULL);
INSERT INTO `jiankangshuju` VALUES (2780, '2025-11-18 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.88523566046203', '138', '80', 67.00, 7.00, 207.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周1次', '6.830889434382474', '无', '无', '134', NULL);
INSERT INTO `jiankangshuju` VALUES (2781, '2025-11-16 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.34730932376367', '125', '79', 66.00, 6.00, 198.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '6.519257668016462', '无', '无', '159', NULL);
INSERT INTO `jiankangshuju` VALUES (2782, '2025-11-14 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.27859649759601', '136', '72', 82.00, 7.00, 216.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '8.642234551557868', '无', '无', '143', NULL);
INSERT INTO `jiankangshuju` VALUES (2783, '2025-11-12 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.42706561087964', '116', '88', 73.00, 4.00, 186.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '8.499318260522879', '无', '无', '178', NULL);
INSERT INTO `jiankangshuju` VALUES (2784, '2025-11-10 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.05894233441994', '115', '72', 61.00, 7.00, 202.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '8.39010627751531', '无', '无', '101', NULL);
INSERT INTO `jiankangshuju` VALUES (2785, '2025-11-08 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.6787451003247', '121', '78', 83.00, 5.00, 191.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '8.711638203700112', '无', '无', '92', NULL);
INSERT INTO `jiankangshuju` VALUES (2786, '2025-11-06 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.75753729173321', '139', '90', 68.00, 4.00, 158.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周1次', '6.27888363308981', '无', '无', '102', NULL);
INSERT INTO `jiankangshuju` VALUES (2787, '2025-11-04 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.34220933479659', '120', '81', 90.00, 7.00, 218.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周1次', '8.61252951841792', '无', '无', '54', NULL);
INSERT INTO `jiankangshuju` VALUES (2788, '2025-11-02 17:48:52.116487', 'user001', '张三', '男', '35', '170', '68.05241301163022', '116', '80', 73.00, 5.00, 154.00, '内科', '门诊', '常规检查', '无', '无', '每周3次', '7.049265546486106', '无', '无', '102', NULL);
INSERT INTO `jiankangshuju` VALUES (2789, '2025-10-31 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.6731467530141', '137', '76', 61.00, 6.00, 158.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '8.824181833878036', '无', '无', '69', NULL);
INSERT INTO `jiankangshuju` VALUES (2790, '2025-10-29 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.10404964771551', '134', '90', 64.00, 6.00, 214.00, '内科', '门诊', '常规检查', '偶尔', '无', '每周3次', '8.47881588885021', '无', '无', '179', NULL);
INSERT INTO `jiankangshuju` VALUES (2791, '2025-10-27 17:48:52.116487', 'user001', '张三', '男', '35', '170', '70.71899670212419', '111', '78', 90.00, 7.00, 182.00, '内科', '门诊', '常规检查', '偶尔', '偶尔', '每周1次', '8.800163268695396', '无', '无', '172', NULL);
INSERT INTO `jiankangshuju` VALUES (2792, '2025-10-25 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.6793811015846', '118', '87', 80.00, 4.00, 164.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '7.786051462019362', '无', '无', '62', NULL);
INSERT INTO `jiankangshuju` VALUES (2793, '2025-10-23 17:48:52.116487', 'user001', '张三', '男', '35', '170', '71.54420490118954', '134', '75', 64.00, 7.00, 177.00, '内科', '门诊', '常规检查', '无', '无', '每周1次', '6.631223676613711', '无', '无', '167', NULL);
INSERT INTO `jiankangshuju` VALUES (2794, '2025-10-21 17:48:52.116487', 'user001', '张三', '男', '35', '170', '69.22456254856908', '134', '72', 64.00, 6.00, 167.00, '内科', '门诊', '常规检查', '无', '偶尔', '每周1次', '8.498194203130467', '无', '无', '105', NULL);
INSERT INTO `jiankangshuju` VALUES (2795, '2025-01-01 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.02', '143', '94', 75.00, 7.62, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2796, '2025-01-03 00:00:00.000000', 'user001', '张三', '男', '35', '175', '75.57', '142', '95', 75.00, 7.57, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2797, '2025-01-05 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.64', '147', '94', 75.00, 7.30, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2798, '2025-01-07 00:00:00.000000', 'user001', '张三', '男', '35', '175', '75.57', '142', '96', 75.00, 7.17, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2799, '2025-01-09 00:00:00.000000', 'user001', '张三', '男', '35', '175', '75.74', '142', '93', 75.00, 7.27, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2800, '2025-01-11 00:00:00.000000', 'user001', '张三', '男', '35', '175', '75.81', '144', '93', 75.00, 7.29, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2801, '2025-01-13 00:00:00.000000', 'user001', '张三', '男', '35', '175', '75.02', '143', '94', 75.00, 7.25, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2802, '2025-01-15 00:00:00.000000', 'user001', '张三', '男', '35', '175', '75.26', '143', '95', 75.00, 7.64, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2803, '2025-01-17 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.58', '141', '96', 75.00, 7.37, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2804, '2025-01-19 00:00:00.000000', 'user001', '张三', '男', '35', '175', '75.41', '140', '94', 75.00, 7.42, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2805, '2025-01-21 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.94', '144', '96', 75.00, 7.32, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2806, '2025-01-23 00:00:00.000000', 'user001', '张三', '男', '35', '175', '75.14', '142', '94', 75.00, 7.37, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2807, '2025-01-25 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.93', '145', '95', 75.00, 7.17, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2808, '2025-01-27 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.22', '146', '92', 75.00, 7.42, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2809, '2025-01-29 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.58', '141', '92', 75.00, 7.12, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2810, '2025-01-31 00:00:00.000000', 'user001', '张三', '男', '35', '175', '75.44', '146', '92', 75.00, 7.26, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2811, '2025-02-02 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.88', '139', '92', 75.00, 7.42, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2812, '2025-02-04 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.87', '139', '91', 75.00, 7.04, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2813, '2025-02-06 00:00:00.000000', 'user001', '张三', '男', '35', '175', '75.33', '139', '91', 75.00, 7.38, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2814, '2025-02-08 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.13', '144', '92', 75.00, 7.06, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2815, '2025-02-10 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.98', '141', '92', 75.00, 7.34, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2816, '2025-02-12 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.76', '141', '90', 75.00, 7.20, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2817, '2025-02-14 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.14', '142', '91', 75.00, 7.09, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2818, '2025-02-16 00:00:00.000000', 'user001', '张三', '男', '35', '175', '75.12', '140', '90', 75.00, 6.90, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2819, '2025-02-18 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.79', '142', '93', 75.00, 7.10, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2820, '2025-02-20 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.83', '143', '94', 75.00, 7.37, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2821, '2025-02-22 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.60', '138', '90', 75.00, 7.33, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2822, '2025-02-24 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.23', '141', '91', 75.00, 7.25, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2823, '2025-02-26 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.52', '141', '93', 75.00, 7.01, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2824, '2025-02-28 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.20', '141', '92', 75.00, 7.41, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2825, '2025-03-02 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.57', '142', '94', 75.00, 6.86, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2826, '2025-03-04 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.53', '141', '92', 75.00, 6.97, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2827, '2025-03-06 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.39', '142', '90', 75.00, 7.23, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2828, '2025-03-08 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.34', '143', '89', 75.00, 6.98, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2829, '2025-03-10 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.50', '143', '91', 75.00, 7.23, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2830, '2025-03-12 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.44', '141', '91', 75.00, 7.26, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2831, '2025-03-14 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.93', '137', '90', 75.00, 7.31, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2832, '2025-03-16 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.70', '138', '92', 75.00, 7.11, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2833, '2025-03-18 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.16', '141', '90', 75.00, 6.72, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2834, '2025-03-20 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.24', '141', '89', 75.00, 6.73, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2835, '2025-03-22 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.21', '142', '91', 75.00, 6.93, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2836, '2025-03-24 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.60', '142', '91', 75.00, 7.00, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2837, '2025-03-26 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.74', '142', '89', 75.00, 6.80, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2838, '2025-03-28 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.53', '142', '92', 75.00, 6.67, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2839, '2025-03-30 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.39', '141', '90', 75.00, 7.10, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2840, '2025-04-01 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.01', '137', '92', 75.00, 6.61, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2841, '2025-04-03 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.38', '141', '92', 75.00, 7.16, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2842, '2025-04-05 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.42', '136', '91', 75.00, 6.91, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2843, '2025-04-07 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.05', '135', '89', 75.00, 6.72, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2844, '2025-04-09 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.25', '135', '89', 75.00, 6.70, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2845, '2025-04-11 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.46', '136', '92', 75.00, 6.77, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2846, '2025-04-13 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.04', '135', '87', 75.00, 6.56, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2847, '2025-04-15 00:00:00.000000', 'user001', '张三', '男', '35', '175', '74.00', '137', '87', 75.00, 6.76, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2848, '2025-04-17 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.26', '137', '90', 75.00, 6.68, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2849, '2025-04-19 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.96', '138', '89', 75.00, 7.05, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2850, '2025-04-21 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.03', '136', '90', 75.00, 6.70, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2851, '2025-04-23 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.33', '137', '89', 75.00, 6.58, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2852, '2025-04-25 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.95', '139', '91', 75.00, 6.71, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2853, '2025-04-27 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.86', '135', '88', 75.00, 7.00, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2854, '2025-04-29 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.97', '138', '89', 75.00, 6.50, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2855, '2025-05-01 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.71', '138', '91', 75.00, 6.84, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2856, '2025-05-03 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.41', '134', '88', 75.00, 6.42, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2857, '2025-05-05 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.46', '138', '87', 75.00, 6.45, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2858, '2025-05-07 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.96', '137', '88', 75.00, 6.62, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2859, '2025-05-09 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.45', '136', '87', 75.00, 6.49, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2860, '2025-05-11 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.13', '133', '90', 75.00, 6.74, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2861, '2025-05-13 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.79', '133', '88', 75.00, 6.50, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2862, '2025-05-15 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.84', '135', '86', 75.00, 6.66, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2863, '2025-05-17 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.40', '137', '88', 75.00, 6.81, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2864, '2025-05-19 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.13', '136', '87', 75.00, 6.61, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2865, '2025-05-21 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.65', '134', '88', 75.00, 6.63, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2866, '2025-05-23 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.52', '132', '85', 75.00, 6.76, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2867, '2025-05-25 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.94', '133', '86', 75.00, 6.75, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2868, '2025-05-27 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.79', '136', '86', 75.00, 6.77, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2869, '2025-05-29 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.61', '136', '89', 75.00, 6.37, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2870, '2025-05-31 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.93', '135', '87', 75.00, 6.64, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2871, '2025-06-02 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.42', '134', '88', 75.00, 6.44, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2872, '2025-06-04 00:00:00.000000', 'user001', '张三', '男', '35', '175', '73.19', '131', '85', 75.00, 6.72, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2873, '2025-06-06 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.07', '134', '88', 75.00, 6.24, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2874, '2025-06-08 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.03', '131', '87', 75.00, 6.55, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2875, '2025-06-10 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.20', '132', '88', 75.00, 6.20, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2876, '2025-06-12 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.97', '137', '86', 75.00, 6.66, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2877, '2025-06-14 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.56', '135', '88', 75.00, 6.26, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2878, '2025-06-16 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.51', '133', '88', 75.00, 6.29, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2879, '2025-06-18 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.94', '134', '84', 75.00, 6.15, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2880, '2025-06-20 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.47', '131', '85', 75.00, 6.22, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2881, '2025-06-22 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.43', '135', '86', 75.00, 6.47, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2882, '2025-06-24 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.06', '133', '87', 75.00, 6.62, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2883, '2025-06-26 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.83', '134', '85', 75.00, 6.11, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2884, '2025-06-28 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.64', '132', '87', 75.00, 6.54, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2885, '2025-06-30 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.58', '132', '88', 75.00, 6.33, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2886, '2025-07-02 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.56', '132', '87', 75.00, 6.15, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2887, '2025-07-04 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.52', '134', '85', 75.00, 6.04, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2888, '2025-07-06 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.23', '132', '87', 75.00, 6.38, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2889, '2025-07-08 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.72', '132', '86', 75.00, 6.45, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2890, '2025-07-10 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.37', '130', '84', 75.00, 6.40, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2891, '2025-07-12 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.53', '132', '85', 75.00, 6.00, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2892, '2025-07-14 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.40', '134', '83', 75.00, 6.12, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2893, '2025-07-16 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.79', '130', '87', 75.00, 6.30, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2894, '2025-07-18 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.31', '133', '86', 75.00, 6.10, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2895, '2025-07-20 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.24', '133', '83', 75.00, 6.05, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2896, '2025-07-22 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.80', '134', '84', 75.00, 6.18, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2897, '2025-07-24 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.36', '131', '82', 75.00, 6.07, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2898, '2025-07-26 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.50', '134', '86', 75.00, 5.90, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2899, '2025-07-28 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.54', '134', '85', 75.00, 5.84, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2900, '2025-07-30 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.73', '132', '84', 75.00, 5.82, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2901, '2025-08-01 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.42', '130', '83', 75.00, 6.24, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2902, '2025-08-03 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.71', '133', '86', 75.00, 6.10, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2903, '2025-08-05 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.37', '132', '82', 75.00, 5.79, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2904, '2025-08-07 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.79', '129', '85', 75.00, 6.24, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2905, '2025-08-09 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.32', '132', '83', 75.00, 5.91, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2906, '2025-08-11 00:00:00.000000', 'user001', '张三', '男', '35', '175', '72.09', '130', '81', 75.00, 6.10, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2907, '2025-08-13 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.47', '132', '82', 75.00, 5.85, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2908, '2025-08-15 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.81', '132', '83', 75.00, 6.14, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2909, '2025-08-17 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.85', '131', '84', 75.00, 5.99, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2910, '2025-08-19 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.94', '127', '82', 75.00, 5.75, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2911, '2025-08-21 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.84', '130', '85', 75.00, 5.75, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2912, '2025-08-23 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.25', '128', '84', 75.00, 5.78, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2913, '2025-08-25 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.38', '127', '85', 75.00, 5.77, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2914, '2025-08-27 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.22', '129', '81', 75.00, 5.70, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2915, '2025-08-29 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.50', '129', '85', 75.00, 5.62, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2916, '2025-08-31 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.54', '128', '82', 75.00, 6.08, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2917, '2025-09-02 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.09', '125', '84', 75.00, 6.13, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2918, '2025-09-04 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.46', '126', '84', 75.00, 5.77, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2919, '2025-09-06 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.23', '126', '83', 75.00, 5.73, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2920, '2025-09-08 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.08', '129', '80', 75.00, 6.07, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2921, '2025-09-10 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.19', '131', '80', 75.00, 5.53, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2922, '2025-09-12 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.73', '125', '80', 75.00, 5.85, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2923, '2025-09-14 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.57', '127', '83', 75.00, 5.79, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2924, '2025-09-16 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.01', '125', '83', 75.00, 5.83, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2925, '2025-09-18 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.29', '130', '83', 75.00, 5.90, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2926, '2025-09-20 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.17', '126', '79', 75.00, 5.54, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2927, '2025-09-22 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.16', '129', '79', 75.00, 5.72, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2928, '2025-09-24 00:00:00.000000', 'user001', '张三', '男', '35', '175', '69.76', '129', '79', 75.00, 5.91, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2929, '2025-09-26 00:00:00.000000', 'user001', '张三', '男', '35', '175', '69.81', '128', '83', 75.00, 5.83, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2930, '2025-09-28 00:00:00.000000', 'user001', '张三', '男', '35', '175', '69.88', '124', '80', 75.00, 5.42, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2931, '2025-09-30 00:00:00.000000', 'user001', '张三', '男', '35', '175', '69.67', '125', '80', 75.00, 5.61, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2932, '2025-10-02 00:00:00.000000', 'user001', '张三', '男', '35', '175', '69.52', '125', '79', 75.00, 5.72, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2933, '2025-10-04 00:00:00.000000', 'user001', '张三', '男', '35', '175', '71.39', '124', '81', 75.00, 5.63, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2934, '2025-10-06 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.05', '127', '80', 75.00, 5.87, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2935, '2025-10-08 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.22', '129', '82', 75.00, 5.45, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2936, '2025-10-10 00:00:00.000000', 'user001', '张三', '男', '35', '175', '69.97', '129', '80', 75.00, 5.48, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2937, '2025-10-12 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.19', '124', '79', 75.00, 5.35, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2938, '2025-10-14 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.33', '126', '80', 75.00, 5.34, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2939, '2025-10-16 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.62', '126', '81', 75.00, 5.30, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2940, '2025-10-18 00:00:00.000000', 'user001', '张三', '男', '35', '175', '70.95', '128', '82', 75.00, 5.43, 180.00, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `jiankangshuju` VALUES (2941, '2026-04-22 09:05:03.000000', 'P024', '王芳', '女', '41', '155', '45', '107', '75', 94.00, 45.00, 183.00, '心血管科', '住院', '心力衰竭', '无', '偶尔', '每周3-4次', '7', '尘螨', '无', '3298', 81.52);
INSERT INTO `jiankangshuju` VALUES (2942, '2026-04-16 07:50:03.000000', 'P188', '徐霞', '女', '71', '163', '57', '134', '84', 63.00, 40.00, 171.00, '儿科', '复诊', '感冒', '经常', '偶尔', '偶尔', '5', '尘螨', '脑血管病', '89', 83.59);
INSERT INTO `jiankangshuju` VALUES (2943, '2026-04-15 23:05:03.000000', 'P659', '马强', '男', '50', '167', '54', '109', '78', 76.00, 74.00, 210.00, '内科', '住院', '糖尿病', '经常', '经常', '从不', '8', '海鲜', '糖尿病', '2106', 67.5);
INSERT INTO `jiankangshuju` VALUES (2944, '2026-04-21 02:59:04.000000', 'P870', '林强', '女', '20', '164', '55', '111', '65', 77.00, 59.00, 158.00, '体检科', '急诊', '定期体检', '偶尔', '偶尔', '每周3-4次', '8', '青霉素', '高血压', '197', 69.78);
INSERT INTO `jiankangshuju` VALUES (2945, '2026-04-16 23:36:04.000000', 'P801', '李敏', '女', '24', '156', '50', '111', '83', 85.00, 44.00, 175.00, '儿科', '复诊', '肺炎', '无', '偶尔', '每天', '6', '青霉素', '心脏病', '110', 65.6);
INSERT INTO `jiankangshuju` VALUES (2946, '2026-04-18 20:04:04.000000', 'P380', '高秀英', '女', '70', '157', '48', '135', '78', 87.00, 41.00, 205.00, '儿科', '急诊', '肺炎', '无', '无', '每天', '8', '芒果', '无', '374', 84.35);
INSERT INTO `jiankangshuju` VALUES (2947, '2026-04-15 13:41:04.000000', 'P324', '高海', '男', '20', '165', '61', '119', '70', 95.00, 56.00, 182.00, '内科', '住院', '胃炎', '已戒烟', '经常', '每周1-2次', '8', '青霉素', '肿瘤', '2670', 80.78);
INSERT INTO `jiankangshuju` VALUES (2948, '2026-04-15 22:13:04.000000', 'P432', '张秀兰', '男', '45', '166', '70', '112', '87', 69.00, 46.00, 211.00, '心血管科', '急诊', '心肌缺血', '无', '已戒酒', '每周3-4次', '5', '尘螨', '高血压', '513', 82.23);
INSERT INTO `jiankangshuju` VALUES (2949, '2026-04-16 09:56:05.000000', 'P482', '张海', '女', '53', '155', '45', '107', '79', 81.00, 55.00, 246.00, '心血管科', '急诊', '高血脂', '无', '无', '每周1-2次', '9', '尘螨', '高血压', '400', 82.55);
INSERT INTO `jiankangshuju` VALUES (2950, '2026-04-19 11:00:05.000000', 'P511', '杨芳', '男', '30', '174', '73', '129', '87', 66.00, 45.00, 202.00, '体检科', '门诊', '入职体检', '无', '经常', '偶尔', '8', '花粉', '肿瘤', '84', 72.47);
INSERT INTO `jiankangshuju` VALUES (2951, '2026-04-18 05:14:05.000000', 'P231', '杨杰', '女', '27', '161', '51', '114', '88', 65.00, 42.00, 154.00, '内分泌科', '复诊', '骨质疏松', '经常', '无', '每天', '8', '芒果', '肿瘤', '131', 70.92);
INSERT INTO `jiankangshuju` VALUES (2952, '2026-04-17 12:01:05.000000', 'P490', '王霞', '男', '78', '171', '69', '112', '85', 70.00, 44.00, 211.00, '心血管科', '复诊', '心力衰竭', '已戒烟', '已戒酒', '偶尔', '6', '芒果', '心脏病', '120', 68.58);
INSERT INTO `jiankangshuju` VALUES (2953, '2026-04-17 05:41:05.000000', 'P797', '吴秀英', '男', '33', '174', '73', '134', '76', 85.00, 41.00, 188.00, '外科', '门诊', '阑尾炎', '经常', '经常', '从不', '9', '芒果', '无', '185', 71.38);
INSERT INTO `jiankangshuju` VALUES (2954, '2026-04-15 07:48:06.000000', 'P902', '孙秀英', '男', '29', '180', '79', '104', '67', 83.00, 56.00, 288.00, '心血管科', '门诊', '高血脂', '偶尔', '经常', '每周1-2次', '8', '青霉素', '肿瘤', '193', 66.93);
INSERT INTO `jiankangshuju` VALUES (2955, '2026-04-18 21:02:06.000000', 'P372', '王敏', '女', '28', '164', '58', '107', '65', 80.00, 103.00, 159.00, '内科', '复诊', '糖尿病', '无', '已戒酒', '每天', '5', '芒果', '心脏病', '104', 77.75);
INSERT INTO `jiankangshuju` VALUES (2956, '2026-04-20 06:53:06.000000', 'P697', '胡洋', '女', '77', '163', '55', '106', '80', 62.00, 59.00, 182.00, '外科', '门诊', '胆囊炎', '经常', '偶尔', '每周3-4次', '5', '青霉素', '心脏病', '134', 74.62);
INSERT INTO `jiankangshuju` VALUES (2957, '2026-04-19 00:39:06.000000', 'P724', '徐艳', '男', '23', '172', '79', '104', '67', 94.00, 55.00, 197.00, '外科', '复诊', '术后康复', '无', '经常', '每周1-2次', '7', '海鲜', '无', '100', 86.01);
INSERT INTO `jiankangshuju` VALUES (2958, '2026-04-21 21:44:07.000000', 'P059', '孙霞', '女', '59', '167', '65', '108', '68', 69.00, 53.00, 194.00, '儿科', '急诊', '发烧', '无', '经常', '每周1-2次', '7', '无', '肿瘤', '439', 84.96);
INSERT INTO `jiankangshuju` VALUES (2959, '2026-04-18 17:06:07.000000', 'P409', '杨勇', '男', '49', '168', '66', '132', '88', 75.00, 60.00, 216.00, '内科', '复诊', '胃炎', '偶尔', '经常', '每周3-4次', '5', '无', '心脏病', '134', 81.87);
INSERT INTO `jiankangshuju` VALUES (2960, '2026-04-16 05:05:07.000000', 'P085', '陈秀兰', '男', '56', '179', '83', '100', '80', 90.00, 48.00, 169.00, '内分泌科', '门诊', '甲状腺疾病', '经常', '偶尔', '每周3-4次', '5', '花粉', '无', '99', 80.05);
INSERT INTO `jiankangshuju` VALUES (2961, '2026-04-18 01:44:07.000000', 'P706', '刘海', '女', '34', '157', '45', '107', '79', 68.00, 57.00, 161.00, '儿科', '门诊', '发育不良', '经常', '无', '每天', '7', '无', '高血压', '109', 71.61);
INSERT INTO `jiankangshuju` VALUES (2962, '2026-04-21 03:15:07.000000', 'P786', '郭秀兰', '男', '49', '175', '67', '143', '94', 67.00, 58.00, 177.00, '内科', '住院', '高血压', '经常', '无', '每周3-4次', '5', '无', '高血压', '1938', 67.02);
INSERT INTO `jiankangshuju` VALUES (2963, '2026-04-16 02:11:08.000000', 'P003', '张军', '男', '71', '176', '78', '132', '68', 78.00, 56.00, 207.00, '体检科', '急诊', '健康体检', '经常', '偶尔', '从不', '6', '无', '无', '300', 83.08);
INSERT INTO `jiankangshuju` VALUES (2964, '2026-04-16 07:37:08.000000', 'P395', '何洋', '女', '52', '169', '59', '111', '72', 86.00, 41.00, 200.00, '内分泌科', '住院', '肥胖症', '偶尔', '经常', '每天', '8', '无', '糖尿病', '2332', 65.36);
INSERT INTO `jiankangshuju` VALUES (2965, '2026-04-19 10:10:08.000000', 'P762', '何磊', '女', '50', '167', '52', '108', '68', 73.00, 57.00, 197.00, '内科', '复诊', '冠心病', '偶尔', '经常', '每周3-4次', '9', '海鲜', '高血压', '119', 71.55);
INSERT INTO `jiankangshuju` VALUES (2966, '2026-04-16 13:18:08.000000', 'P178', '陈娜', '女', '48', '158', '58', '122', '83', 72.00, 52.00, 212.00, '外科', '住院', '阑尾炎', '已戒烟', '经常', '偶尔', '7', '花粉', '高血压', '3506', 75.81);
INSERT INTO `jiankangshuju` VALUES (2967, '2026-04-20 05:04:08.000000', 'P569', '胡超', '女', '77', '158', '45', '118', '76', 60.00, 44.00, 213.00, '外科', '住院', '胆囊炎', '经常', '已戒酒', '每天', '9', '尘螨', '无', '3131', 73.42);
INSERT INTO `jiankangshuju` VALUES (2968, '2026-04-19 19:05:09.000000', 'P447', '马磊', '男', '21', '169', '68', '135', '73', 84.00, 59.00, 166.00, '儿科', '复诊', '感冒', '已戒烟', '偶尔', '从不', '5', '花粉', '脑血管病', '91', 83.76);
INSERT INTO `jiankangshuju` VALUES (2969, '2026-04-22 03:34:09.000000', 'P784', '周秀英', '女', '24', '166', '52', '110', '82', 86.00, 45.00, 173.00, '神经内科', '复诊', '神经衰弱', '无', '无', '每周3-4次', '9', '无', '肿瘤', '89', 84.62);
INSERT INTO `jiankangshuju` VALUES (2970, '2026-04-16 04:34:09.000000', 'P174', '林军', '男', '36', '166', '64', '114', '88', 93.00, 46.00, 206.00, '内分泌科', '住院', '肥胖症', '已戒烟', '经常', '从不', '6', '芒果', '心脏病', '2870', 81.64);
INSERT INTO `jiankangshuju` VALUES (2971, '2026-04-22 15:53:09.000000', 'P770', '罗艳', '男', '35', '178', '82', '115', '77', 80.00, 40.00, 178.00, '儿科', '门诊', '肺炎', '已戒烟', '经常', '从不', '9', '青霉素', '无', '120', 82.98);
INSERT INTO `jiankangshuju` VALUES (2972, '2026-04-21 06:14:09.000000', 'P586', '郭海', '女', '65', '165', '48', '124', '81', 81.00, 42.00, 184.00, '儿科', '住院', '发育不良', '已戒烟', '无', '每周1-2次', '6', '青霉素', '脑血管病', '2367', 68.93);
INSERT INTO `jiankangshuju` VALUES (2973, '2026-04-18 21:13:10.000000', 'P994', '李伟', '男', '64', '166', '59', '107', '68', 75.00, 57.00, 199.00, '神经内科', '急诊', '头晕', '经常', '已戒酒', '从不', '6', '花粉', '无', '471', 73.96);
INSERT INTO `jiankangshuju` VALUES (2974, '2026-04-21 16:04:10.000000', 'P498', '高军', '男', '61', '175', '83', '132', '81', 87.00, 49.00, 168.00, '体检科', '急诊', '专项体检', '无', '经常', '偶尔', '6', '青霉素', '心脏病', '220', 76.35);
INSERT INTO `jiankangshuju` VALUES (2975, '2026-04-15 21:35:10.000000', 'P252', '林磊', '男', '37', '179', '87', '134', '72', 93.00, 55.00, 215.00, '内分泌科', '住院', '肥胖症', '已戒烟', '经常', '每周1-2次', '8', '青霉素', '脑血管病', '1856', 74.22);
INSERT INTO `jiankangshuju` VALUES (2976, '2026-04-20 10:03:10.000000', 'P923', '郭磊', '女', '38', '159', '55', '122', '78', 73.00, 58.00, 201.00, '儿科', '复诊', '腹泻', '无', '已戒酒', '每天', '9', '尘螨', '无', '108', 65.05);
INSERT INTO `jiankangshuju` VALUES (2977, '2026-04-16 01:02:10.000000', 'P249', '李秀英', '男', '29', '167', '56', '108', '66', 89.00, 42.00, 186.00, '儿科', '住院', '发烧', '无', '无', '每周3-4次', '6', '尘螨', '肿瘤', '2235', 82.63);
INSERT INTO `jiankangshuju` VALUES (2978, '2026-04-16 15:49:11.000000', 'P884', '杨静', '女', '23', '166', '48', '123', '72', 74.00, 45.00, 171.00, '儿科', '急诊', '感冒', '无', '已戒酒', '从不', '9', '花粉', '肿瘤', '291', 72.25);
INSERT INTO `jiankangshuju` VALUES (2979, '2026-04-20 23:29:11.000000', 'P882', '徐敏', '女', '48', '162', '54', '119', '80', 65.00, 41.00, 186.00, '外科', '急诊', '阑尾炎', '无', '经常', '从不', '8', '尘螨', '心脏病', '420', 69.96);
INSERT INTO `jiankangshuju` VALUES (2980, '2026-04-17 13:15:11.000000', 'P288', '高勇', '女', '77', '163', '59', '122', '88', 80.00, 54.00, 219.00, '体检科', '急诊', '定期体检', '偶尔', '已戒酒', '偶尔', '6', '花粉', '高血压', '342', 80.2);
INSERT INTO `jiankangshuju` VALUES (2981, '2026-04-20 06:04:11.000000', 'P084', '孙秀兰', '男', '32', '176', '79', '115', '65', 79.00, 54.00, 199.00, '内科', '复诊', '胃炎', '经常', '偶尔', '每周3-4次', '5', '青霉素', '脑血管病', '96', 72.2);
INSERT INTO `jiankangshuju` VALUES (2982, '2026-04-17 16:40:05.000000', 'P444', '陈洋', '男', '71', '168', '76', '112', '85', 61.00, 52.00, 199.00, '内分泌科', '门诊', '甲状腺疾病', '偶尔', '经常', '每周3-4次', '9', '尘螨', '高血压', '103', 65.73);
INSERT INTO `jiankangshuju` VALUES (2983, '2026-04-20 09:00:05.000000', 'P775', '高霞', '女', '59', '160', '46', '133', '85', 95.00, 59.00, 185.00, '外科', '急诊', '胆囊炎', '经常', '已戒酒', '每周1-2次', '8', '尘螨', '心脏病', '538', 74.37);
INSERT INTO `jiankangshuju` VALUES (2984, '2026-04-18 04:28:05.000000', 'P017', '罗强', '女', '29', '158', '45', '120', '65', 92.00, 45.00, 173.00, '神经内科', '复诊', '头痛', '经常', '偶尔', '偶尔', '5', '芒果', '脑血管病', '80', 65.2);
INSERT INTO `jiankangshuju` VALUES (2985, '2026-04-21 03:48:05.000000', 'P756', '周强', '男', '38', '171', '64', '105', '81', 76.00, 40.00, 250.00, '心血管科', '急诊', '高血脂', '经常', '已戒酒', '从不', '7', '花粉', '心脏病', '428', 84.39);
INSERT INTO `jiankangshuju` VALUES (2986, '2026-04-19 01:48:06.000000', 'P162', '张军', '女', '64', '164', '66', '107', '74', 77.00, 54.00, 196.00, '体检科', '门诊', '定期体检', '已戒烟', '偶尔', '偶尔', '7', '无', '糖尿病', '102', 70.92);
INSERT INTO `jiankangshuju` VALUES (2987, '2026-04-16 03:45:06.000000', 'P680', '赵芳', '女', '26', '156', '55', '131', '85', 75.00, 45.00, 170.00, '儿科', '住院', '发育不良', '偶尔', '经常', '从不', '8', '海鲜', '糖尿病', '1640', 67.85);
INSERT INTO `jiankangshuju` VALUES (2988, '2026-04-18 21:37:06.000000', 'P430', '孙洋', '男', '28', '165', '58', '131', '65', 79.00, 46.00, 216.00, '儿科', '急诊', '腹泻', '已戒烟', '无', '每周3-4次', '9', '尘螨', '肿瘤', '312', 69.8);
INSERT INTO `jiankangshuju` VALUES (2989, '2026-04-18 21:37:06.000000', 'P073', '罗强', '男', '64', '169', '78', '125', '82', 85.00, 51.00, 159.00, '内分泌科', '急诊', '肥胖症', '经常', '无', '每周3-4次', '7', '芒果', '脑血管病', '376', 70.84);
INSERT INTO `jiankangshuju` VALUES (2990, '2026-04-16 03:39:06.000000', 'P733', '王磊', '男', '44', '171', '61', '124', '87', 65.00, 45.00, 157.00, '心血管科', '复诊', '心肌缺血', '经常', '经常', '每周3-4次', '6', '花粉', '肿瘤', '142', 78.9);
INSERT INTO `jiankangshuju` VALUES (2991, '2026-04-19 21:36:07.000000', 'P220', '吴伟', '男', '40', '172', '67', '119', '65', 79.00, 96.00, 215.00, '内分泌科', '住院', '糖尿病', '无', '无', '每周3-4次', '6', '无', '高血压', '2551', 69);
INSERT INTO `jiankangshuju` VALUES (2992, '2026-04-16 02:50:07.000000', 'P380', '林丽', '女', '19', '169', '63', '165', '90', 88.00, 46.00, 196.00, '内科', '复诊', '高血压', '无', '偶尔', '每天', '7', '无', '肿瘤', '132', 71.14);
INSERT INTO `jiankangshuju` VALUES (2993, '2026-04-20 09:18:07.000000', 'P868', '王杰', '女', '59', '161', '63', '128', '88', 95.00, 53.00, 161.00, '儿科', '复诊', '发育不良', '已戒烟', '经常', '每周1-2次', '7', '花粉', '高血压', '84', 69.99);
INSERT INTO `jiankangshuju` VALUES (2994, '2026-04-22 05:15:42.000000', 'P709', '王磊', '女', '62', '167', '60', '101', '84', 78.00, 45.00, 176.00, '心血管科', '急诊', '心肌缺血', '无', '已戒酒', '每周1-2次', '7', '海鲜', '高血压', '495', 71.56);
INSERT INTO `jiankangshuju` VALUES (2995, '2026-04-17 10:44:43.000000', 'P777', '罗伟', '女', '35', '165', '67', '117', '76', 80.00, 59.00, 206.00, '神经内科', '住院', '失眠', '无', '偶尔', '从不', '6', '无', '糖尿病', '1948', 75.64);
INSERT INTO `jiankangshuju` VALUES (2996, '2026-04-17 15:03:43.000000', 'P722', '刘丽', '女', '61', '169', '62', '132', '78', 86.00, 49.00, 167.00, '内分泌科', '复诊', '肥胖症', '已戒烟', '无', '每周3-4次', '7', '海鲜', '肿瘤', '131', 70.37);
INSERT INTO `jiankangshuju` VALUES (2997, '2026-04-15 05:38:43.000000', 'P137', '周涛', '男', '23', '178', '81', '144', '98', 71.00, 45.00, 194.00, '内科', '急诊', '高血压', '偶尔', '偶尔', '每周3-4次', '8', '无', '心脏病', '504', 80.62);
INSERT INTO `jiankangshuju` VALUES (2998, '2026-04-20 15:22:43.000000', 'P979', '吴强', '女', '77', '162', '52', '122', '87', 67.00, 40.00, 179.00, '外科', '门诊', '骨折', '无', '无', '每周1-2次', '8', '青霉素', '高血压', '130', 70.1);
INSERT INTO `jiankangshuju` VALUES (2999, '2026-04-15 17:46:44.000000', 'P051', '陈艳', '女', '69', '162', '64', '129', '72', 61.00, 59.00, 216.00, '神经内科', '急诊', '神经衰弱', '经常', '已戒酒', '从不', '7', '无', '脑血管病', '493', 83.43);
INSERT INTO `jiankangshuju` VALUES (3000, '2026-04-15 22:15:44.000000', 'P277', '赵伟', '女', '68', '169', '57', '102', '74', 61.00, 49.00, 150.00, '体检科', '住院', '专项体检', '偶尔', '经常', '从不', '9', '青霉素', '脑血管病', '2215', 65.09);
INSERT INTO `jiankangshuju` VALUES (3001, '2026-04-22 07:27:44.000000', 'P943', '吴娜', '男', '26', '167', '75', '125', '84', 86.00, 50.00, 165.00, '体检科', '住院', '定期体检', '偶尔', '偶尔', '偶尔', '5', '青霉素', '糖尿病', '1991', 74.49);
INSERT INTO `jiankangshuju` VALUES (3002, '2026-04-14 20:22:44.000000', 'P126', '马强', '女', '31', '164', '57', '105', '71', 86.00, 49.00, 180.00, '心血管科', '住院', '心力衰竭', '已戒烟', '已戒酒', '每周1-2次', '6', '花粉', '无', '2633', 69.64);
INSERT INTO `jiankangshuju` VALUES (3003, '2026-04-17 13:20:44.000000', 'P961', '张秀英', '女', '49', '168', '65', '112', '67', 77.00, 46.00, 159.00, '神经内科', '住院', '神经衰弱', '无', '无', '每天', '9', '无', '心脏病', '3575', 72.7);
INSERT INTO `jiankangshuju` VALUES (3004, '2026-04-21 19:33:45.000000', 'P133', '陈娜', '女', '69', '156', '52', '120', '74', 72.00, 46.00, 159.00, '内科', '复诊', '支气管炎', '已戒烟', '已戒酒', '每周3-4次', '7', '海鲜', '心脏病', '77', 72);
INSERT INTO `jiankangshuju` VALUES (3005, '2026-04-17 21:17:45.000000', 'P604', '陈敏', '男', '74', '166', '63', '129', '65', 61.00, 53.00, 182.00, '外科', '急诊', '术后康复', '无', '经常', '偶尔', '8', '青霉素', '高血压', '598', 60.57);
INSERT INTO `jiankangshuju` VALUES (3006, '2026-04-14 20:43:45.000000', 'P166', '周涛', '女', '19', '163', '56', '135', '86', 66.00, 44.00, 200.00, '体检科', '门诊', '入职体检', '无', '无', '偶尔', '8', '海鲜', '心脏病', '67', 76.19);
INSERT INTO `jiankangshuju` VALUES (3007, '2026-04-19 02:36:45.000000', 'P456', '赵杰', '女', '40', '170', '54', '172', '98', 65.00, 40.00, 197.00, '内科', '急诊', '高血压', '无', '经常', '每周3-4次', '8', '海鲜', '心脏病', '301', 70.6);
INSERT INTO `jiankangshuju` VALUES (3008, '2026-04-22 05:57:45.000000', 'P945', '林静', '男', '71', '168', '74', '107', '71', 89.00, 60.00, 154.00, '内分泌科', '复诊', '骨质疏松', '经常', '已戒酒', '每天', '8', '尘螨', '高血压', '73', 65.19);
INSERT INTO `jiankangshuju` VALUES (3009, '2026-04-20 11:40:46.000000', 'P197', '王秀英', '女', '26', '161', '60', '131', '86', 65.00, 46.00, 168.00, '儿科', '复诊', '发育不良', '无', '经常', '每周3-4次', '7', '青霉素', '高血压', '90', 84.77);
INSERT INTO `jiankangshuju` VALUES (3010, '2026-04-16 22:27:46.000000', 'P151', '高秀兰', '女', '52', '168', '62', '124', '71', 87.00, 44.00, 178.00, '神经内科', '复诊', '失眠', '经常', '经常', '从不', '7', '芒果', '脑血管病', '103', 70.6);
INSERT INTO `jiankangshuju` VALUES (3011, '2026-04-22 10:37:46.000000', 'P351', '赵霞', '女', '25', '165', '53', '117', '73', 67.00, 52.00, 196.00, '外科', '住院', '阑尾炎', '偶尔', '偶尔', '每天', '8', '无', '无', '2612', 70.57);
INSERT INTO `jiankangshuju` VALUES (3012, '2026-04-17 06:30:46.000000', 'P639', '陈敏', '男', '60', '169', '56', '115', '67', 72.00, 55.00, 209.00, '内科', '门诊', '支气管炎', '偶尔', '无', '每周3-4次', '6', '海鲜', '脑血管病', '167', 65.39);
INSERT INTO `jiankangshuju` VALUES (3013, '2026-04-14 20:15:46.000000', 'P816', '朱伟', '女', '63', '170', '63', '121', '83', 77.00, 50.00, 181.00, '儿科', '复诊', '发烧', '经常', '偶尔', '每周1-2次', '6', '无', '心脏病', '71', 77.65);
INSERT INTO `jiankangshuju` VALUES (3014, '2026-04-18 14:57:47.000000', 'P387', '张霞', '女', '52', '170', '64', '135', '81', 81.00, 44.00, 178.00, '内科', '住院', '冠心病', '经常', '无', '偶尔', '7', '海鲜', '无', '3074', 74.69);
INSERT INTO `jiankangshuju` VALUES (3015, '2026-04-19 18:05:47.000000', 'P219', '刘秀英', '女', '63', '159', '49', '112', '68', 80.00, 43.00, 204.00, '内科', '复诊', '冠心病', '无', '无', '从不', '5', '无', '高血压', '142', 67.61);
INSERT INTO `jiankangshuju` VALUES (3016, '2026-04-20 20:37:47.000000', 'P228', '刘军', '女', '49', '166', '48', '115', '69', 84.00, 106.00, 194.00, '内科', '住院', '糖尿病', '已戒烟', '已戒酒', '每天', '9', '青霉素', '脑血管病', '3410', 65.81);
INSERT INTO `jiankangshuju` VALUES (3017, '2026-04-19 05:10:00.000000', 'P081', '吴军', '男', '22', '165', '69', '121', '81', 70.00, 46.00, 166.00, '儿科', '急诊', '腹泻', '偶尔', '无', '每周3-4次', '7', '青霉素', '心脏病', '357', 77.71);
INSERT INTO `jiankangshuju` VALUES (3018, '2026-04-19 11:33:00.000000', 'P650', '朱秀英', '女', '40', '170', '52', '114', '71', 72.00, 51.00, 204.00, '外科', '门诊', '外伤', '已戒烟', '无', '每周3-4次', '9', '海鲜', '无', '159', 78.77);
INSERT INTO `jiankangshuju` VALUES (3019, '2026-04-21 22:04:00.000000', 'P187', '高强', '女', '49', '158', '60', '115', '73', 95.00, 50.00, 161.00, '体检科', '门诊', '专项体检', '经常', '已戒酒', '每天', '7', '海鲜', '糖尿病', '70', 74.81);
INSERT INTO `jiankangshuju` VALUES (3020, '2026-04-19 18:14:01.000000', 'P386', '黄丽', '女', '69', '157', '48', '175', '96', 68.00, 42.00, 173.00, '内科', '急诊', '高血压', '无', '经常', '每天', '6', '芒果', '无', '493', 68.18);
INSERT INTO `jiankangshuju` VALUES (3021, '2026-04-16 14:09:01.000000', 'P082', '杨秀英', '男', '80', '172', '62', '104', '66', 83.00, 46.00, 178.00, '神经内科', '门诊', '头痛', '无', '偶尔', '偶尔', '7', '尘螨', '高血压', '139', 78);
INSERT INTO `jiankangshuju` VALUES (3022, '2026-04-15 01:55:01.000000', 'P552', '黄伟', '女', '57', '161', '49', '101', '88', 69.00, 58.00, 177.00, '神经内科', '复诊', '神经衰弱', '无', '已戒酒', '从不', '5', '无', '心脏病', '123', 73.01);
INSERT INTO `jiankangshuju` VALUES (3023, '2026-04-17 19:00:01.000000', 'P948', '朱伟', '男', '26', '165', '65', '119', '68', 94.00, 52.00, 157.00, '外科', '急诊', '阑尾炎', '经常', '偶尔', '每周3-4次', '5', '芒果', '无', '459', 79.19);
INSERT INTO `jiankangshuju` VALUES (3024, '2026-04-15 11:44:01.000000', 'P932', '杨军', '女', '28', '160', '56', '118', '84', 89.00, 48.00, 175.00, '儿科', '住院', '腹泻', '无', '偶尔', '从不', '8', '花粉', '高血压', '2675', 65.5);
INSERT INTO `jiankangshuju` VALUES (3025, '2026-04-19 06:15:02.000000', 'P211', '徐艳', '男', '71', '169', '78', '107', '77', 89.00, 47.00, 205.00, '儿科', '门诊', '肺炎', '无', '无', '从不', '7', '尘螨', '心脏病', '143', 75.72);
INSERT INTO `jiankangshuju` VALUES (3026, '2026-04-17 19:34:02.000000', 'P145', '罗秀兰', '男', '34', '178', '81', '132', '70', 67.00, 52.00, 161.00, '内科', '复诊', '冠心病', '经常', '已戒酒', '每周3-4次', '5', '尘螨', '心脏病', '120', 70.06);
INSERT INTO `jiankangshuju` VALUES (3027, '2026-04-21 15:46:02.000000', 'P423', '陈勇', '男', '27', '169', '58', '126', '65', 92.00, 48.00, 196.00, '儿科', '门诊', '感冒', '偶尔', '无', '偶尔', '8', '芒果', '无', '104', 66.8);
INSERT INTO `jiankangshuju` VALUES (3028, '2026-04-17 02:57:02.000000', 'P512', '刘秀兰', '女', '44', '168', '70', '113', '67', 94.00, 59.00, 195.00, '儿科', '急诊', '腹泻', '偶尔', '无', '每周3-4次', '6', '无', '肿瘤', '368', 77.12);
INSERT INTO `jiankangshuju` VALUES (3029, '2026-04-15 05:39:03.000000', 'P865', '孙磊', '女', '58', '166', '65', '104', '71', 94.00, 45.00, 156.00, '体检科', '急诊', '入职体检', '偶尔', '偶尔', '偶尔', '7', '无', '肿瘤', '207', 73.38);
INSERT INTO `jiankangshuju` VALUES (3030, '2026-04-21 01:41:03.000000', 'P410', '高静', '女', '25', '155', '56', '149', '107', 86.00, 47.00, 151.00, '内科', '复诊', '高血压', '偶尔', '经常', '每周3-4次', '9', '海鲜', '心脏病', '109', 78.48);
INSERT INTO `jiankangshuju` VALUES (3031, '2026-04-15 22:44:03.000000', 'P733', '杨洋', '男', '71', '168', '64', '117', '77', 90.00, 42.00, 211.00, '体检科', '急诊', '定期体检', '无', '无', '从不', '5', '芒果', '心脏病', '223', 84.84);
INSERT INTO `jiankangshuju` VALUES (3032, '2026-04-19 20:38:03.000000', 'P024', '吴超', '男', '46', '179', '68', '134', '68', 67.00, 124.00, 180.00, '内科', '急诊', '糖尿病', '无', '偶尔', '从不', '7', '海鲜', '脑血管病', '515', 80.27);
INSERT INTO `jiankangshuju` VALUES (3033, '2026-04-16 19:57:03.000000', 'P834', '刘强', '女', '18', '155', '49', '129', '82', 66.00, 44.00, 211.00, '内科', '复诊', '胃炎', '已戒烟', '无', '每周1-2次', '8', '青霉素', '糖尿病', '142', 75.12);
INSERT INTO `jiankangshuju` VALUES (3034, '2026-04-22 08:14:04.000000', 'P550', '徐强', '女', '33', '157', '47', '131', '69', 82.00, 54.00, 167.00, '儿科', '复诊', '感冒', '已戒烟', '无', '从不', '9', '海鲜', '高血压', '72', 76.78);
INSERT INTO `jiankangshuju` VALUES (3035, '2026-04-21 06:58:04.000000', 'P313', '朱涛', '女', '69', '169', '51', '135', '70', 66.00, 41.00, 200.00, '神经内科', '住院', '头痛', '经常', '已戒酒', '每天', '5', '无', '脑血管病', '2865', 82.63);
INSERT INTO `jiankangshuju` VALUES (3036, '2026-04-16 00:23:04.000000', 'P130', '郭磊', '女', '20', '168', '63', '102', '66', 85.00, 51.00, 300.00, '心血管科', '急诊', '高血脂', '无', '经常', '每周3-4次', '7', '花粉', '无', '380', 69.97);
INSERT INTO `jiankangshuju` VALUES (3037, '2026-04-22 18:55:04.000000', 'P249', '孙涛', '女', '48', '155', '47', '129', '72', 93.00, 42.00, 176.00, '外科', '门诊', '术后康复', '无', '已戒酒', '偶尔', '9', '尘螨', '脑血管病', '218', 66.02);
INSERT INTO `jiankangshuju` VALUES (3038, '2026-04-22 09:39:04.000000', 'P281', '陈勇', '男', '56', '172', '63', '112', '84', 87.00, 53.00, 193.00, '外科', '急诊', '外伤', '偶尔', '经常', '每天', '5', '花粉', '心脏病', '451', 73.17);
INSERT INTO `jiankangshuju` VALUES (3039, '2026-04-22 15:01:05.000000', 'P893', '吴磊', '男', '40', '169', '79', '120', '80', 85.00, 43.00, 152.00, '内分泌科', '门诊', '骨质疏松', '偶尔', '偶尔', '偶尔', '8', '无', '肿瘤', '143', 65.76);
INSERT INTO `jiankangshuju` VALUES (3040, '2026-04-18 05:36:05.000000', 'P543', '张超', '女', '31', '160', '61', '112', '69', 73.00, 44.00, 158.00, '神经内科', '住院', '失眠', '已戒烟', '偶尔', '每天', '9', '花粉', '肿瘤', '3549', 74.38);
INSERT INTO `jiankangshuju` VALUES (3041, '2026-04-18 01:21:05.000000', 'P062', '杨磊', '女', '52', '168', '51', '115', '70', 88.00, 54.00, 198.00, '心血管科', '门诊', '心肌缺血', '已戒烟', '无', '每天', '8', '芒果', '心脏病', '134', 66.94);
INSERT INTO `jiankangshuju` VALUES (3042, '2026-04-20 12:10:05.000000', 'P751', '罗磊', '女', '32', '158', '45', '128', '73', 73.00, 43.00, 209.00, '神经内科', '急诊', '头晕', '已戒烟', '无', '从不', '9', '尘螨', '脑血管病', '382', 66.28);
INSERT INTO `jiankangshuju` VALUES (3043, '2026-04-14 20:49:05.000000', 'P513', '朱军', '男', '69', '166', '59', '116', '67', 89.00, 55.00, 180.00, '心血管科', '住院', '心肌缺血', '偶尔', '已戒酒', '从不', '5', '青霉素', '高血压', '2887', 70.97);
INSERT INTO `jiankangshuju` VALUES (3044, '2026-04-19 03:00:06.000000', 'P696', '李秀英', '男', '53', '177', '72', '128', '78', 65.00, 52.00, 220.00, '体检科', '门诊', '健康体检', '经常', '无', '偶尔', '5', '海鲜', '无', '95', 76.08);
INSERT INTO `jiankangshuju` VALUES (3045, '2026-04-18 16:31:06.000000', 'P413', '陈敏', '女', '28', '157', '54', '124', '86', 76.00, 49.00, 178.00, '外科', '门诊', '阑尾炎', '偶尔', '已戒酒', '从不', '5', '海鲜', '无', '222', 84.84);
INSERT INTO `jiankangshuju` VALUES (3046, '2026-04-15 19:22:06.000000', 'P857', '何秀英', '男', '21', '171', '67', '119', '87', 83.00, 54.00, 166.00, '外科', '门诊', '胆囊炎', '经常', '已戒酒', '从不', '6', '海鲜', '脑血管病', '137', 74.65);
INSERT INTO `jiankangshuju` VALUES (3047, '2026-04-18 01:17:06.000000', 'P494', '周秀兰', '女', '51', '159', '58', '109', '88', 65.00, 43.00, 177.00, '儿科', '住院', '感冒', '无', '偶尔', '每周1-2次', '7', '青霉素', '肿瘤', '2795', 83.53);
INSERT INTO `jiankangshuju` VALUES (3048, '2026-04-20 20:12:07.000000', 'P267', '黄勇', '女', '29', '160', '48', '129', '67', 75.00, 47.00, 211.00, '神经内科', '复诊', '失眠', '经常', '无', '偶尔', '8', '无', '糖尿病', '96', 80.22);
INSERT INTO `jiankangshuju` VALUES (3049, '2026-04-21 19:34:07.000000', 'P571', '杨军', '女', '45', '167', '63', '144', '108', 69.00, 51.00, 187.00, '内科', '住院', '高血压', '已戒烟', '偶尔', '每周3-4次', '8', '无', '糖尿病', '3396', 69.5);
INSERT INTO `jiankangshuju` VALUES (3050, '2026-04-17 10:20:07.000000', 'P133', '胡霞', '男', '66', '177', '85', '150', '94', 69.00, 46.00, 201.00, '内科', '门诊', '高血压', '已戒烟', '无', '从不', '5', '青霉素', '肿瘤', '133', 75.11);
INSERT INTO `jiankangshuju` VALUES (3051, '2026-04-22 03:45:07.000000', 'P485', '胡秀英', '男', '51', '168', '77', '129', '84', 87.00, 44.00, 162.00, '外科', '急诊', '阑尾炎', '已戒烟', '无', '每天', '9', '无', '高血压', '389', 73.09);
INSERT INTO `jiankangshuju` VALUES (3052, '2026-04-15 02:51:07.000000', 'P474', '赵秀兰', '女', '71', '169', '51', '100', '88', 88.00, 60.00, 174.00, '体检科', '住院', '专项体检', '偶尔', '经常', '偶尔', '7', '海鲜', '脑血管病', '1850', 73.04);
INSERT INTO `jiankangshuju` VALUES (3053, '2026-04-21 13:56:08.000000', 'P203', '杨秀兰', '女', '32', '164', '54', '106', '81', 82.00, 43.00, 191.00, '儿科', '门诊', '发烧', '偶尔', '无', '从不', '7', '海鲜', '心脏病', '81', 80.64);
INSERT INTO `jiankangshuju` VALUES (3054, '2026-04-17 06:09:08.000000', 'P356', '孙丽', '男', '36', '166', '55', '130', '79', 70.00, 45.00, 211.00, '内分泌科', '门诊', '骨质疏松', '已戒烟', '经常', '每周1-2次', '8', '无', '心脏病', '112', 67.95);
INSERT INTO `jiankangshuju` VALUES (3055, '2026-04-22 13:28:08.000000', 'P354', '徐敏', '女', '78', '155', '48', '101', '85', 78.00, 49.00, 168.00, '内分泌科', '急诊', '肥胖症', '无', '已戒酒', '每周3-4次', '9', '芒果', '高血压', '268', 69);
INSERT INTO `jiankangshuju` VALUES (3056, '2026-04-15 14:55:08.000000', 'P643', '王艳', '男', '80', '173', '63', '163', '91', 67.00, 57.00, 163.00, '内科', '门诊', '高血压', '已戒烟', '经常', '每周1-2次', '7', '尘螨', '糖尿病', '175', 71.25);
INSERT INTO `jiankangshuju` VALUES (3057, '2026-04-15 21:32:08.000000', 'P737', '孙磊', '男', '74', '171', '66', '126', '77', 88.00, 44.00, 220.00, '儿科', '复诊', '腹泻', '偶尔', '已戒酒', '每周3-4次', '8', '海鲜', '肿瘤', '66', 66.03);
INSERT INTO `jiankangshuju` VALUES (3058, '2026-04-19 02:56:09.000000', 'P039', '张伟', '女', '30', '166', '50', '127', '80', 71.00, 42.00, 199.00, '神经内科', '门诊', '头痛', '无', '偶尔', '偶尔', '7', '青霉素', '高血压', '138', 73.03);
INSERT INTO `jiankangshuju` VALUES (3059, '2026-04-18 05:33:09.000000', 'P945', '赵涛', '女', '40', '163', '50', '122', '87', 70.00, 60.00, 173.00, '神经内科', '急诊', '帕金森', '已戒烟', '经常', '每周3-4次', '8', '花粉', '糖尿病', '515', 68.99);
INSERT INTO `jiankangshuju` VALUES (3060, '2026-04-18 11:26:09.000000', 'P974', '周磊', '女', '37', '158', '45', '111', '75', 72.00, 55.00, 211.00, '心血管科', '住院', '心律失常', '已戒烟', '偶尔', '每天', '7', '海鲜', '脑血管病', '2617', 71.96);
INSERT INTO `jiankangshuju` VALUES (3061, '2026-04-19 01:37:09.000000', 'P003', '林杰', '女', '38', '155', '47', '110', '65', 77.00, 60.00, 176.00, '内分泌科', '急诊', '骨质疏松', '无', '偶尔', '每天', '6', '青霉素', '脑血管病', '371', 72.67);
INSERT INTO `jiankangshuju` VALUES (3062, '2026-04-17 10:39:10.000000', 'P022', '徐强', '男', '37', '180', '72', '132', '79', 89.00, 49.00, 155.00, '外科', '门诊', '骨折', '已戒烟', '无', '每周1-2次', '6', '芒果', '心脏病', '213', 67.35);
INSERT INTO `jiankangshuju` VALUES (3063, '2026-04-16 02:18:10.000000', 'P204', '黄海', '女', '63', '156', '45', '175', '104', 65.00, 51.00, 199.00, '内科', '门诊', '高血压', '已戒烟', '无', '每周1-2次', '6', '青霉素', '脑血管病', '146', 68.59);
INSERT INTO `jiankangshuju` VALUES (3064, '2026-04-19 05:18:10.000000', 'P058', '林超', '女', '54', '156', '45', '130', '85', 78.00, 46.00, 184.00, '内科', '急诊', '冠心病', '已戒烟', '偶尔', '每周1-2次', '7', '尘螨', '糖尿病', '361', 74.81);
INSERT INTO `jiankangshuju` VALUES (3065, '2026-04-22 00:43:10.000000', 'P519', '刘强', '男', '46', '172', '72', '128', '78', 82.00, 54.00, 167.00, '体检科', '急诊', '入职体检', '经常', '无', '偶尔', '5', '花粉', '脑血管病', '317', 76.88);
INSERT INTO `jiankangshuju` VALUES (3066, '2026-04-22 14:41:10.000000', 'P597', '马伟', '男', '41', '173', '61', '119', '87', 72.00, 47.00, 183.00, '体检科', '复诊', '入职体检', '经常', '偶尔', '每天', '7', '无', '高血压', '52', 81.28);
INSERT INTO `jiankangshuju` VALUES (3067, '2026-04-22 17:44:11.000000', 'P791', '王秀英', '女', '45', '170', '65', '130', '70', 82.00, 48.00, 213.00, '内分泌科', '住院', '肥胖症', '已戒烟', '已戒酒', '每周1-2次', '5', '青霉素', '心脏病', '1865', 84.36);
INSERT INTO `jiankangshuju` VALUES (3068, '2026-04-17 19:48:11.000000', 'P542', '周艳', '男', '31', '174', '74', '105', '70', 80.00, 54.00, 203.00, '外科', '住院', '术后康复', '无', '无', '偶尔', '8', '海鲜', '高血压', '4231', 80.25);
INSERT INTO `jiankangshuju` VALUES (3069, '2026-04-17 00:09:11.000000', 'P592', '何霞', '女', '50', '158', '58', '108', '82', 78.00, 41.00, 162.00, '内分泌科', '复诊', '骨质疏松', '无', '已戒酒', '偶尔', '7', '海鲜', '无', '121', 74.93);
INSERT INTO `jiankangshuju` VALUES (3070, '2026-04-19 17:25:11.000000', 'P948', '郭勇', '男', '37', '169', '64', '100', '68', 68.00, 41.00, 201.00, '外科', '住院', '术后康复', '已戒烟', '偶尔', '每周1-2次', '8', '无', '无', '2558', 87.17);
INSERT INTO `jiankangshuju` VALUES (3071, '2026-04-17 11:06:11.000000', 'P233', '郭秀英', '女', '69', '159', '51', '105', '75', 72.00, 42.00, 162.00, '内分泌科', '门诊', '甲状腺疾病', '已戒烟', '已戒酒', '偶尔', '6', '芒果', '心脏病', '160', 65.98);
INSERT INTO `jiankangshuju` VALUES (3072, '2026-04-22 02:24:49.000000', 'P089', '马秀英', '男', '34', '167', '75', '100', '72', 87.00, 41.00, 220.00, '神经内科', '住院', '头痛', '偶尔', '无', '每周1-2次', '6', '海鲜', '糖尿病', '2847', 65.89);
INSERT INTO `jiankangshuju` VALUES (3073, '2026-04-19 16:50:49.000000', 'P106', '胡艳', '男', '39', '173', '74', '132', '73', 74.00, 102.00, 219.00, '内分泌科', '门诊', '糖尿病', '已戒烟', '偶尔', '偶尔', '6', '花粉', '高血压', '132', 75.41);
INSERT INTO `jiankangshuju` VALUES (3074, '2026-04-17 23:57:49.000000', 'P970', '刘洋', '女', '21', '162', '49', '110', '66', 74.00, 47.00, 200.00, '外科', '复诊', '骨折', '偶尔', '经常', '每周1-2次', '9', '尘螨', '高血压', '160', 69.82);
INSERT INTO `jiankangshuju` VALUES (3075, '2026-04-17 08:12:49.000000', 'P844', '郭强', '女', '39', '168', '69', '122', '76', 69.00, 54.00, 269.00, '心血管科', '门诊', '高血脂', '经常', '无', '每周1-2次', '8', '青霉素', '糖尿病', '106', 73.28);
INSERT INTO `jiankangshuju` VALUES (3076, '2026-04-15 06:06:50.000000', 'P181', '吴霞', '女', '48', '163', '49', '131', '88', 84.00, 54.00, 193.00, '内科', '住院', '冠心病', '经常', '已戒酒', '偶尔', '6', '海鲜', '糖尿病', '2161', 74.47);
INSERT INTO `jiankangshuju` VALUES (3077, '2026-04-22 18:40:50.000000', 'P942', '朱勇', '女', '28', '166', '50', '130', '66', 89.00, 43.00, 191.00, '心血管科', '复诊', '心肌缺血', '经常', '偶尔', '每周1-2次', '7', '青霉素', '糖尿病', '119', 75.13);
INSERT INTO `jiankangshuju` VALUES (3078, '2026-04-19 23:15:50.000000', 'P655', '吴海', '女', '50', '168', '51', '115', '88', 77.00, 52.00, 165.00, '内分泌科', '复诊', '骨质疏松', '经常', '经常', '偶尔', '8', '青霉素', '肿瘤', '127', 68.32);
INSERT INTO `jiankangshuju` VALUES (3079, '2026-04-20 07:39:50.000000', 'P380', '陈涛', '女', '65', '166', '63', '129', '76', 60.00, 49.00, 205.00, '神经内科', '住院', '头晕', '偶尔', '无', '从不', '5', '尘螨', '肿瘤', '3061', 66.29);
INSERT INTO `jiankangshuju` VALUES (3080, '2026-04-19 15:39:51.000000', 'P762', '林海', '男', '76', '166', '75', '109', '87', 72.00, 44.00, 192.00, '儿科', '门诊', '感冒', '无', '无', '从不', '6', '花粉', '脑血管病', '99', 72.6);
INSERT INTO `jiankangshuju` VALUES (3081, '2026-04-22 17:10:51.000000', 'P169', '孙军', '男', '78', '180', '77', '144', '99', 70.00, 51.00, 155.00, '内科', '住院', '高血压', '经常', '已戒酒', '偶尔', '9', '尘螨', '糖尿病', '2864', 74.92);
INSERT INTO `jiankangshuju` VALUES (3082, '2026-04-17 15:06:51.000000', 'P611', '林超', '男', '37', '170', '77', '128', '82', 78.00, 48.00, 161.00, '体检科', '急诊', '健康体检', '已戒烟', '偶尔', '偶尔', '6', '花粉', '心脏病', '304', 79.32);
INSERT INTO `jiankangshuju` VALUES (3083, '2026-04-15 06:10:51.000000', 'P082', '何艳', '男', '72', '179', '84', '135', '67', 82.00, 52.00, 202.00, '神经内科', '复诊', '帕金森', '已戒烟', '已戒酒', '每周3-4次', '5', '青霉素', '无', '113', 66.35);
INSERT INTO `jiankangshuju` VALUES (3084, '2026-04-16 12:49:51.000000', 'P808', '高强', '男', '60', '171', '60', '132', '70', 95.00, 51.00, 291.00, '心血管科', '急诊', '高血脂', '无', '偶尔', '每周1-2次', '9', '无', '心脏病', '347', 72.47);
INSERT INTO `jiankangshuju` VALUES (3085, '2026-04-21 23:29:52.000000', 'P102', '马娜', '男', '29', '170', '59', '113', '88', 89.00, 45.00, 160.00, '内科', '复诊', '胃炎', '偶尔', '偶尔', '每天', '9', '青霉素', '无', '130', 76.12);
INSERT INTO `jiankangshuju` VALUES (3086, '2026-04-14 23:08:52.000000', 'P416', '罗静', '男', '54', '177', '65', '109', '77', 73.00, 51.00, 193.00, '内分泌科', '急诊', '甲状腺疾病', '无', '偶尔', '偶尔', '6', '花粉', '无', '492', 77.73);
INSERT INTO `jiankangshuju` VALUES (3087, '2026-04-20 18:56:52.000000', 'P310', '罗静', '女', '37', '164', '62', '130', '86', 66.00, 47.00, 208.00, '体检科', '复诊', '定期体检', '经常', '已戒酒', '从不', '7', '尘螨', '肿瘤', '74', 83.3);
INSERT INTO `jiankangshuju` VALUES (3088, '2026-04-20 19:07:52.000000', 'P845', '马芳', '男', '37', '174', '70', '101', '68', 75.00, 51.00, 172.00, '外科', '住院', '术后康复', '无', '已戒酒', '每天', '9', '青霉素', '高血压', '4157', 84.61);
INSERT INTO `jiankangshuju` VALUES (3089, '2026-04-17 07:07:53.000000', 'P301', '何磊', '男', '67', '175', '64', '119', '83', 77.00, 55.00, 190.00, '外科', '急诊', '骨折', '无', '偶尔', '每天', '5', '青霉素', '心脏病', '416', 71.04);
INSERT INTO `jiankangshuju` VALUES (3090, '2026-04-15 01:41:19.000000', 'P210', '张敏', '男', '41', '179', '81', '127', '69', 65.00, 51.00, 188.00, '内科', '复诊', '胃炎', '已戒烟', '经常', '每周1-2次', '8', '青霉素', '心脏病', '141', 69.52);
INSERT INTO `jiankangshuju` VALUES (3091, '2026-04-16 15:13:20.000000', 'P811', '周霞', '男', '68', '170', '68', '112', '69', 75.00, 50.00, 183.00, '体检科', '急诊', '定期体检', '偶尔', '偶尔', '偶尔', '7', '芒果', '脑血管病', '208', 82.16);
INSERT INTO `jiankangshuju` VALUES (3092, '2026-04-21 07:56:23.000000', 'P929', '朱伟', '男', '20', '170', '61', '115', '71', 77.00, 46.00, 198.00, '心血管科', '门诊', '心律失常', '偶尔', '偶尔', '每天', '6', '尘螨', '心脏病', '144', 81.15);
INSERT INTO `jiankangshuju` VALUES (3093, '2026-04-21 03:46:23.000000', 'P201', '孙艳', '男', '24', '180', '76', '103', '78', 73.00, 57.00, 173.00, '体检科', '急诊', '健康体检', '偶尔', '无', '每天', '5', '芒果', '心脏病', '243', 72.97);
INSERT INTO `jiankangshuju` VALUES (3094, '2026-04-19 14:17:26.000000', 'P169', '吴洋', '女', '25', '170', '71', '114', '70', 85.00, 57.00, 184.00, '内科', '急诊', '糖尿病', '无', '无', '每周3-4次', '8', '花粉', '糖尿病', '432', 93.09);
INSERT INTO `jiankangshuju` VALUES (3095, '2026-04-15 00:07:26.000000', 'P799', '李磊', '男', '44', '177', '84', '103', '82', 68.00, 57.00, 177.00, '外科', '门诊', '阑尾炎', '无', '已戒酒', '每周3-4次', '8', '花粉', '脑血管病', '164', 89.52);
INSERT INTO `jiankangshuju` VALUES (3096, '2026-04-17 05:04:29.000000', 'P398', '李勇', '男', '77', '166', '53', '113', '74', 72.00, 48.00, 186.00, '心血管科', '住院', '心力衰竭', '经常', '已戒酒', '每周1-2次', '7', '无', '心脏病', '3265', 72.46);
INSERT INTO `jiankangshuju` VALUES (3097, '2026-04-18 19:19:29.000000', 'P354', '孙静', '男', '57', '177', '84', '165', '109', 92.00, 135.00, 293.00, '心血管科', '住院', '心律失常', '已戒烟', '偶尔', '偶尔', '6', '尘螨', '无', '3194', 86.75);
INSERT INTO `jiankangshuju` VALUES (3098, '2026-04-21 17:48:32.000000', 'P164', '徐勇', '女', '31', '167', '67', '103', '84', 69.00, 48.00, 191.00, '内分泌科', '急诊', '甲状腺疾病', '经常', '已戒酒', '每天', '9', '青霉素', '无', '424', 77.92);
INSERT INTO `jiankangshuju` VALUES (3099, '2026-04-19 15:07:23.000000', 'P393', '孙涛', '女', '21', '159', '56', '119', '65', 76.00, 52.00, 170.00, '神经内科', '急诊', '神经衰弱', '无', '无', '每周1-2次', '6', '青霉素', '无', '442', 79.12);
INSERT INTO `jiankangshuju` VALUES (3100, '2026-04-21 14:07:24.000000', 'P125', '张磊', '男', '37', '170', '61', '118', '66', 67.00, 52.00, 157.00, '内科', '复诊', '糖尿病', '无', '无', '每周3-4次', '6', '芒果', '无', '112', 78.92);
INSERT INTO `jiankangshuju` VALUES (3101, '2026-04-17 19:06:27.000000', 'P410', '杨静', '男', '33', '171', '58', '108', '81', 67.00, 50.00, 188.00, '心血管科', '急诊', '心力衰竭', '无', '经常', '偶尔', '7', '花粉', '肿瘤', '572', 87.86);
INSERT INTO `jiankangshuju` VALUES (3102, '2026-04-16 20:41:27.000000', 'P600', '赵秀兰', '男', '78', '174', '66', '111', '78', 73.00, 45.00, 192.00, '外科', '急诊', '阑尾炎', '经常', '经常', '偶尔', '9', '无', '脑血管病', '360', 80.38);
INSERT INTO `jiankangshuju` VALUES (3103, '2026-04-22 15:35:30.000000', 'P344', '周超', '女', '33', '157', '47', '126', '66', 73.00, 47.00, 157.00, '神经内科', '急诊', '头晕', '已戒烟', '已戒酒', '每周3-4次', '9', '青霉素', '糖尿病', '365', 68.82);
INSERT INTO `jiankangshuju` VALUES (3104, '2026-04-19 15:40:30.000000', 'P014', '吴敏', '女', '43', '158', '45', '112', '77', 75.00, 59.00, 159.00, '体检科', '住院', '专项体检', '无', '偶尔', '每周1-2次', '5', '花粉', '肿瘤', '1967', 72.69);
INSERT INTO `jiankangshuju` VALUES (3105, '2026-04-22 22:44:38.000000', 'P052', '罗秀英', '男', '67', '172', '70', '124', '78', 84.00, 44.00, 197.00, '外科', '复诊', '术后康复', '无', '无', '从不', '6', '青霉素', '高血压', '164', 73.57);
INSERT INTO `jiankangshuju` VALUES (3106, '2026-04-17 19:12:38.000000', 'P014', '林海', '女', '77', '164', '60', '100', '82', 83.00, 43.00, 166.00, '心血管科', '急诊', '高血脂', '经常', '已戒酒', '每天', '6', '无', '高血压', '561', 77.77);
INSERT INTO `jiankangshuju` VALUES (3107, '2026-04-23 07:55:41.000000', 'P867', '刘敏', '女', '39', '169', '62', '120', '78', 84.00, 44.00, 182.00, '外科', '急诊', '外伤', '经常', '偶尔', '每周3-4次', '5', '青霉素', '心脏病', '395', 71.46);
INSERT INTO `jiankangshuju` VALUES (3108, '2026-04-16 13:51:41.000000', 'P978', '赵涛', '女', '35', '163', '50', '120', '69', 84.00, 53.00, 177.00, '内科', '急诊', '糖尿病', '已戒烟', '偶尔', '偶尔', '6', '无', '无', '297', 82.06);
INSERT INTO `jiankangshuju` VALUES (3109, '2026-04-21 21:19:44.000000', 'P785', '罗芳', '男', '80', '165', '58', '116', '72', 67.00, 41.00, 172.00, '心血管科', '急诊', '高血脂', '已戒烟', '已戒酒', '每周1-2次', '5', '芒果', '脑血管病', '373', 83.95);
INSERT INTO `jiankangshuju` VALUES (3110, '2026-04-19 15:29:44.000000', 'P303', '徐勇', '男', '52', '171', '60', '124', '71', 73.00, 49.00, 172.00, '外科', '门诊', '外伤', '无', '偶尔', '每周1-2次', '5', '尘螨', '脑血管病', '185', 76.3);
INSERT INTO `jiankangshuju` VALUES (3111, '2026-04-19 11:40:25.000000', 'P556', '吴娜', '女', '80', '165', '62', '117', '66', 82.00, 48.00, 190.00, '儿科', '住院', '肺炎', '无', '经常', '每周1-2次', '9', '尘螨', '心脏病', '2149', 85.06);
INSERT INTO `jiankangshuju` VALUES (3112, '2026-04-20 16:10:25.000000', 'P603', '罗明', '女', '28', '164', '55', '113', '68', 90.00, 60.00, 178.00, '体检科', '复诊', '定期体检', '已戒烟', '无', '每天', '9', '花粉', '无', '56', 61.41);
INSERT INTO `jiankangshuju` VALUES (3113, '2026-04-21 17:23:28.000000', 'P605', '刘敏', '女', '52', '161', '47', '122', '66', 72.00, 42.00, 195.00, '体检科', '复诊', '入职体检', '无', '偶尔', '每天', '6', '无', '无', '53', 82.69);
INSERT INTO `jiankangshuju` VALUES (3114, '2026-04-19 06:46:28.000000', 'P390', '罗艳', '女', '21', '168', '53', '128', '71', 82.00, 46.00, 158.00, '内科', '复诊', '冠心病', '已戒烟', '无', '偶尔', '5', '无', '肿瘤', '113', 85.06);
INSERT INTO `jiankangshuju` VALUES (3115, '2026-04-19 09:22:41.000000', 'P891', '刘静', '男', '30', '172', '60', '128', '83', 75.00, 54.00, 170.00, '心血管科', '门诊', '高血脂', '经常', '无', '每周1-2次', '8', '无', '无', '142', 74.93);
INSERT INTO `jiankangshuju` VALUES (3116, '2026-04-22 06:23:42.000000', 'P964', '赵静', '男', '31', '173', '77', '108', '78', 91.00, 47.00, 174.00, '体检科', '门诊', '健康体检', '偶尔', '已戒酒', '偶尔', '5', '无', '心脏病', '108', 78.05);
INSERT INTO `jiankangshuju` VALUES (3117, '2026-04-19 21:44:44.000000', 'P178', '张娜', '男', '41', '174', '71', '116', '65', 76.00, 59.00, 176.00, '心血管科', '急诊', '心力衰竭', '偶尔', '经常', '每周1-2次', '7', '芒果', '无', '562', 68.63);
INSERT INTO `jiankangshuju` VALUES (3118, '2026-04-19 19:51:45.000000', 'P482', '王强', '男', '33', '166', '68', '119', '75', 86.00, 46.00, 183.00, '体检科', '住院', '专项体检', '偶尔', '经常', '从不', '5', '芒果', '糖尿病', '1527', 71.86);
INSERT INTO `jiankangshuju` VALUES (3119, '2026-04-24 05:31:47.000000', 'P922', '吴海', '女', '43', '162', '45', '101', '67', 68.00, 51.00, 160.00, '体检科', '复诊', '专项体检', '经常', '偶尔', '从不', '7', '花粉', '肿瘤', '74', 79.18);
INSERT INTO `jiankangshuju` VALUES (3120, '2026-04-19 10:41:46.000000', 'P271', '马静', '男', '53', '165', '54', '119', '78', 93.00, 58.00, 164.00, '神经内科', '急诊', '失眠', '经常', '偶尔', '偶尔', '6', '海鲜', '糖尿病', '296', 90.38);
INSERT INTO `jiankangshuju` VALUES (3121, '2026-04-16 20:41:46.000000', 'P449', '杨杰', '男', '52', '178', '66', '113', '76', 70.00, 48.00, 188.00, '内分泌科', '住院', '甲状腺疾病', '无', '经常', '从不', '5', '尘螨', '无', '2375', 84.03);
INSERT INTO `jiankangshuju` VALUES (3122, '2026-04-17 01:19:49.000000', 'P825', '胡娜', '女', '35', '166', '67', '120', '71', 83.00, 52.00, 188.00, '体检科', '门诊', '健康体检', '经常', '经常', '偶尔', '7', '海鲜', '脑血管病', '117', 91.17);
INSERT INTO `jiankangshuju` VALUES (3123, '2026-04-21 00:41:49.000000', 'P995', '胡霞', '女', '44', '161', '57', '113', '78', 95.00, 52.00, 192.00, '内科', '门诊', '冠心病', '已戒烟', '无', '每周3-4次', '7', '花粉', '脑血管病', '178', 94);
INSERT INTO `jiankangshuju` VALUES (3124, '2026-04-19 01:46:52.000000', 'P790', '黄霞', '女', '37', '159', '55', '102', '76', 70.00, 58.00, 184.00, '外科', '复诊', '术后康复', '无', '偶尔', '每周1-2次', '9', '海鲜', '高血压', '152', 75.23);
INSERT INTO `jiankangshuju` VALUES (3125, '2026-04-18 15:41:52.000000', 'P831', '黄洋', '女', '51', '160', '53', '121', '74', 82.00, 50.00, 175.00, '内科', '急诊', '支气管炎', '经常', '已戒酒', '每周1-2次', '7', '海鲜', '高血压', '359', 79.85);
INSERT INTO `jiankangshuju` VALUES (3126, '2026-04-17 13:20:55.000000', 'P250', '孙磊', '男', '68', '172', '69', '108', '82', 73.00, 50.00, 155.00, '神经内科', '住院', '头晕', '经常', '已戒酒', '从不', '8', '无', '糖尿病', '1964', 94.16);
INSERT INTO `jiankangshuju` VALUES (3127, '2026-04-19 07:44:55.000000', 'P283', '郭磊', '男', '65', '175', '62', '176', '107', 81.00, 97.00, 245.00, '内科', '门诊', '冠心病', '已戒烟', '经常', '每周3-4次', '8', '花粉', '高血压', '172', 86.91);
INSERT INTO `jiankangshuju` VALUES (3128, '2026-04-19 00:58:58.000000', 'P869', '何伟', '男', '27', '168', '62', '125', '82', 82.00, 59.00, 170.00, '体检科', '住院', '定期体检', '已戒烟', '已戒酒', '每周1-2次', '5', '尘螨', '高血压', '2153', 67.05);
INSERT INTO `jiankangshuju` VALUES (3129, '2026-04-21 00:59:58.000000', 'P602', '高洋', '男', '25', '170', '66', '104', '75', 94.00, 41.00, 199.00, '内分泌科', '急诊', '骨质疏松', '无', '偶尔', '从不', '5', '花粉', '肿瘤', '344', 77.3);
INSERT INTO `jiankangshuju` VALUES (3130, '2026-04-19 04:16:01.000000', 'P513', '陈磊', '女', '31', '162', '57', '102', '67', 73.00, 55.00, 171.00, '神经内科', '急诊', '失眠', '经常', '无', '每周1-2次', '8', '芒果', '肿瘤', '515', 63.87);
INSERT INTO `jiankangshuju` VALUES (3131, '2026-04-21 12:06:02.000000', 'P437', '黄敏', '男', '63', '172', '65', '119', '82', 77.00, 56.00, 183.00, '外科', '急诊', '术后康复', '经常', '偶尔', '每天', '7', '无', '心脏病', '592', 86.14);
INSERT INTO `jiankangshuju` VALUES (3132, '2026-04-20 04:39:04.000000', 'P215', '何秀兰', '女', '39', '160', '56', '104', '81', 68.00, 47.00, 172.00, '心血管科', '复诊', '高血脂', '经常', '无', '每周1-2次', '9', '尘螨', '糖尿病', '123', 83.1);
INSERT INTO `jiankangshuju` VALUES (3133, '2026-04-19 00:40:05.000000', 'P109', '胡秀兰', '女', '53', '155', '45', '118', '65', 95.00, 44.00, 178.00, '内分泌科', '门诊', '糖尿病', '无', '经常', '每周1-2次', '7', '无', '糖尿病', '114', 81.7);
INSERT INTO `jiankangshuju` VALUES (3134, '2026-04-18 08:38:07.000000', 'P247', '高伟', '男', '32', '179', '73', '101', '77', 65.00, 48.00, 153.00, '外科', '门诊', '术后康复', '无', '已戒酒', '每周3-4次', '7', '尘螨', '肿瘤', '146', 68.84);
INSERT INTO `jiankangshuju` VALUES (3135, '2026-04-19 16:27:08.000000', 'P703', '何敏', '男', '74', '168', '65', '122', '79', 63.00, 54.00, 172.00, '体检科', '住院', '专项体检', '无', '偶尔', '每周1-2次', '7', '青霉素', '肿瘤', '1645', 81.61);
INSERT INTO `jiankangshuju` VALUES (3136, '2026-04-19 09:29:10.000000', 'P495', '杨伟', '男', '20', '165', '69', '120', '83', 65.00, 57.00, 189.00, '心血管科', '急诊', '高血脂', '经常', '经常', '从不', '5', '无', '肿瘤', '580', 90.95);
INSERT INTO `jiankangshuju` VALUES (3137, '2026-04-17 11:06:11.000000', 'P906', '张超', '女', '66', '161', '63', '162', '108', 80.00, 119.00, 267.00, '心血管科', '门诊', '心肌缺血', '无', '无', '偶尔', '5', '尘螨', '高血压', '162', 67.68);
INSERT INTO `jiankangshuju` VALUES (3138, '2026-04-18 21:50:13.000000', 'P493', '马磊', '男', '76', '169', '62', '102', '71', 86.00, 40.00, 172.00, '神经内科', '住院', '失眠', '偶尔', '偶尔', '从不', '7', '青霉素', '肿瘤', '3492', 62.67);

-- ----------------------------
-- Table structure for menu
-- ----------------------------
DROP TABLE IF EXISTS `menu`;
CREATE TABLE `menu`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `menujson` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 2 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of menu
-- ----------------------------
INSERT INTO `menu` VALUES (1, '2026-04-19 22:37:55.554918', '[{\"backMenu\":[{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-keyboard\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"tijianbaogaoshangchuan\",\"menu\":\"体检报告上传\",\"menuJump\":\"列表\",\"tableName\":\"tijianbaogaoshangchuan\"}],\"fontClass\":\"icon-common15\",\"menu\":\"体检报告上传管理\",\"unicode\":\"&#xedfc;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"导出\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\"],\"classname\":\"jiankangbaogao\",\"menu\":\"健康报告\",\"menuJump\":\"列表\",\"tableName\":\"jiankangbaogao\"}],\"fontClass\":\"icon-common17\",\"menu\":\"健康报告管理\",\"unicode\":\"&#xedfe;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\"],\"classname\":\"suifangjihua\",\"menu\":\"随访计划\",\"menuJump\":\"列表\",\"tableName\":\"suifangjihua\"}],\"fontClass\":\"icon-common31\",\"menu\":\"随访计划管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"血糖\",\"血压\",\"血脂\",\"首页总数\",\"首页统计\"],\"appFrontIcon\":\"cuIcon-clothes\",\"buttons\":[\"查看\",\"血糖\",\"血压\",\"血脂\"],\"classname\":\"gerenjiankangxinxi\",\"menu\":\"个人健康信息\",\"menuJump\":\"列表\",\"tableName\":\"gerenjiankangxinxi\"}],\"fontClass\":\"icon-common31\",\"menu\":\"健康指标管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-wenzi\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"forum\",\"menu\":\"我的发布\",\"menuJump\":\"14\",\"tableName\":\"forum\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-paint\",\"buttons\":[\"查看\",\"修改\",\"删除\"],\"classname\":\"forumReport\",\"menu\":\"论坛举报\",\"menuJump\":\"列表\",\"tableName\":\"forum_report\"}],\"fontClass\":\"icon-common39\",\"menu\":\"社区互动\",\"unicode\":\"&#xeeba;\"}],\"frontMenu\":[{\"child\":[{\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\"],\"classname\":\"news\",\"fontClass\":\"icon-common44\",\"menu\":\"公告\",\"menuJump\":\"列表\",\"tableName\":\"news\",\"unicode\":\"&#xef28;\"}],\"fontClass\":\"icon-common44\",\"menu\":\"用药指导\",\"unicode\":\"&#xef28;\"},{\"child\":[{\"appFrontIcon\":\"cuIcon-brand\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"查看评论\"],\"classname\":\"forum\",\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"menuJump\":\"列表\",\"tableName\":\"forum\",\"unicode\":\"&#xedae;\"}],\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"unicode\":\"&#xedae;\"}],\"hasBackLogin\":\"否\",\"hasBackRegister\":\"否\",\"hasFrontLogin\":\"是\",\"hasFrontRegister\":\"是\",\"pathName\":\"yonghu\",\"roleName\":\"用户\",\"tableName\":\"yonghu\"},{\"backMenu\":[{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"血糖\",\"血压\",\"血脂\",\"首页总数\",\"首页统计\"],\"appFrontIcon\":\"cuIcon-clothes\",\"buttons\":[\"查看\",\"首页总数\",\"首页统计\"],\"classname\":\"gerenjiankangxinxi\",\"menu\":\"个人健康信息\",\"menuJump\":\"列表\",\"tableName\":\"gerenjiankangxinxi\"}],\"fontClass\":\"icon-common31\",\"menu\":\"健康指标管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-keyboard\",\"buttons\":[\"查看\"],\"classname\":\"tijianbaogaoshangchuan\",\"menu\":\"体检报告上传\",\"menuJump\":\"列表\",\"tableName\":\"tijianbaogaoshangchuan\"}],\"fontClass\":\"icon-common15\",\"menu\":\"体检报告上传管理\",\"unicode\":\"&#xedfc;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"导出\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"导出\"],\"classname\":\"jiankangbaogao\",\"menu\":\"健康报告\",\"menuJump\":\"列表\",\"tableName\":\"jiankangbaogao\"},{\"allButtons\":[\"查看\",\"生成\",\"分析\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\",\"生成\",\"分析\"],\"classname\":\"smartReport\",\"menu\":\"智能报告\",\"menuJump\":\"列表\",\"tableName\":\"jiankangbaogao\"}],\"fontClass\":\"icon-common17\",\"menu\":\"健康报告管理\",\"unicode\":\"&#xedfe;\"},{\"child\":[{\"allButtons\":[\"查看\"],\"appFrontIcon\":\"cuIcon-pay\",\"buttons\":[\"查看\"],\"classname\":\"doctorDashboard\",\"menu\":\"看板\",\"tableName\":\"doctorDashboard\"}],\"menu\":\"看板管理\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"suifangjihua\",\"menu\":\"随访计划\",\"menuJump\":\"列表\",\"tableName\":\"suifangjihua\"}],\"fontClass\":\"icon-common31\",\"menu\":\"随访计划管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"姓名统计\",\"性别统计\",\"就诊科室统计\",\"吸烟统计\",\"饮酒史统计\",\"热力图展示\",\"导出\",\"导入\",\"首页总数\",\"首页统计\"],\"appFrontIcon\":\"cuIcon-send\",\"buttons\":[\"查看\",\"修改\",\"删除\",\"导出\",\"导入\",\"首页总数\",\"首页统计\"],\"classname\":\"jiankangshuju\",\"menu\":\"健康数据\",\"menuJump\":\"列表\",\"tableName\":\"jiankangshuju\"}],\"fontClass\":\"icon-common13\",\"menu\":\"健康数据管理\",\"unicode\":\"&#xedf7;\"}],\"frontMenu\":[{\"child\":[{\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\"],\"classname\":\"news\",\"fontClass\":\"icon-common44\",\"menu\":\"公告\",\"menuJump\":\"列表\",\"tableName\":\"news\",\"unicode\":\"&#xef28;\"}],\"fontClass\":\"icon-common44\",\"menu\":\"用药指导\",\"unicode\":\"&#xef28;\"},{\"child\":[{\"appFrontIcon\":\"cuIcon-brand\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"查看评论\"],\"classname\":\"forum\",\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"menuJump\":\"列表\",\"tableName\":\"forum\",\"unicode\":\"&#xedae;\"}],\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"unicode\":\"&#xedae;\"}],\"hasBackLogin\":\"是\",\"hasBackRegister\":\"是\",\"hasFrontLogin\":\"是\",\"hasFrontRegister\":\"否\",\"pathName\":\"yisheng\",\"roleName\":\"医生\",\"tableName\":\"yisheng\"},{\"backMenu\":[{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"姓名统计\",\"性别统计\",\"就诊科室统计\",\"吸烟统计\",\"饮酒史统计\",\"热力图展示\",\"导出\",\"导入\",\"首页总数\",\"首页统计\"],\"appFrontIcon\":\"cuIcon-send\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"导出\",\"导入\",\"首页总数\",\"首页统计\"],\"classname\":\"jiankangshuju\",\"menu\":\"健康数据\",\"menuJump\":\"列表\",\"tableName\":\"jiankangshuju\"}],\"fontClass\":\"icon-common13\",\"menu\":\"健康数据管理\",\"unicode\":\"&#xedf7;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-news\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"popupRemind\",\"menu\":\"弹窗提醒\",\"menuJump\":\"列表\",\"tableName\":\"popup_remind\"}],\"fontClass\":\"icon-common23\",\"menu\":\"弹窗提醒管理\",\"unicode\":\"&#xee05;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"血糖\",\"血压\",\"血脂\",\"首页总数\",\"首页统计\"],\"appFrontIcon\":\"cuIcon-clothes\",\"buttons\":[\"查看\",\"修改\",\"删除\",\"首页总数\",\"首页统计\"],\"classname\":\"gerenjiankangxinxi\",\"menu\":\"个人健康信息\",\"menuJump\":\"列表\",\"tableName\":\"gerenjiankangxinxi\"}],\"fontClass\":\"icon-common31\",\"menu\":\"健康指标管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-keyboard\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"tijianbaogaoshangchuan\",\"menu\":\"体检报告上传\",\"menuJump\":\"列表\",\"tableName\":\"tijianbaogaoshangchuan\"}],\"fontClass\":\"icon-common15\",\"menu\":\"体检报告上传管理\",\"unicode\":\"&#xedfc;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"导出\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"导出\"],\"classname\":\"jiankangbaogao\",\"menu\":\"健康报告\",\"menuJump\":\"列表\",\"tableName\":\"jiankangbaogao\"}],\"fontClass\":\"icon-common17\",\"menu\":\"健康报告管理\",\"unicode\":\"&#xedfe;\"},{\"child\":[{\"allButtons\":[\"查看\",\"修改\"],\"appFrontIcon\":\"cuIcon-full\",\"buttons\":[\"查看\",\"修改\"],\"classname\":\"sensitiveWord\",\"menu\":\"敏感词\",\"menuJump\":\"列表\",\"tableName\":\"sensitive_word\"}],\"fontClass\":\"icon-common21\",\"menu\":\"敏感词管理\",\"unicode\":\"&#xee03;\"},{\"child\":[{\"allButtons\":[\"查看\"],\"appFrontIcon\":\"cuIcon-pay\",\"buttons\":[\"查看\"],\"classname\":\"board\",\"menu\":\"看板\",\"tableName\":\"board\"}],\"menu\":\"看板管理\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-wenzi\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"syslog\",\"menu\":\"操作日志\",\"menuJump\":\"列表\",\"tableName\":\"syslog\"}],\"fontClass\":\"icon-common42\",\"menu\":\"操作日志管理\",\"unicode\":\"&#xef24;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"suifangjihua\",\"menu\":\"随访计划\",\"menuJump\":\"列表\",\"tableName\":\"suifangjihua\"}],\"fontClass\":\"icon-common31\",\"menu\":\"随访计划管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-cardboard\",\"buttons\":[\"查看\",\"修改\",\"删除\"],\"classname\":\"config\",\"menu\":\"轮播图\",\"menuJump\":\"列表\",\"tableName\":\"config\"},{\"allButtons\":[\"菜单管理\"],\"appFrontIcon\":\"cuIcon-brand\",\"buttons\":[\"菜单管理\"],\"classname\":\"menu\",\"menu\":\"菜单\",\"menuJump\":\"列表\",\"tableName\":\"menu\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-paint\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"news\",\"menu\":\"公告\",\"menuJump\":\"列表\",\"tableName\":\"news\"}],\"fontClass\":\"icon-common42\",\"menu\":\"系统管理\",\"unicode\":\"&#xef24;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"查看评论\"],\"appFrontIcon\":\"cuIcon-wenzi\",\"buttons\":[\"查看\",\"修改\",\"删除\",\"查看评论\"],\"classname\":\"forum\",\"menu\":\"社区互动\",\"tableName\":\"forum\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-present\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"forumType\",\"menu\":\"论坛类型\",\"menuJump\":\"列表\",\"tableName\":\"forum_type\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-paint\",\"buttons\":[\"查看\",\"修改\",\"删除\"],\"classname\":\"forumReport\",\"menu\":\"论坛举报\",\"menuJump\":\"列表\",\"tableName\":\"forum_report\"}],\"fontClass\":\"icon-common39\",\"menu\":\"社区互动\",\"unicode\":\"&#xeeba;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-circle\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"chat\",\"menu\":\"AI客服\",\"menuJump\":\"列表\",\"tableName\":\"chat\"}],\"fontClass\":\"icon-common12\",\"menu\":\"AI客服管理\",\"unicode\":\"&#xedf4;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"审核\",\"导出\"],\"appFrontIcon\":\"cuIcon-wenzi\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"审核\",\"导出\"],\"classname\":\"yonghu\",\"menu\":\"用户\",\"menuJump\":\"列表\",\"tableName\":\"yonghu\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-vipcard\",\"buttons\":[\"查看\",\"修改\",\"新增\"],\"classname\":\"users\",\"menu\":\"管理员\",\"menuJump\":\"列表\",\"tableName\":\"users\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"审核\"],\"appFrontIcon\":\"cuIcon-album\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"审核\"],\"classname\":\"yisheng\",\"menu\":\"医生\",\"menuJump\":\"列表\",\"tableName\":\"yisheng\"}],\"fontClass\":\"icon-user8\",\"menu\":\"用户管理\",\"unicode\":\"&#xef9e;\"}],\"frontMenu\":[{\"child\":[{\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\"],\"classname\":\"news\",\"fontClass\":\"icon-common44\",\"menu\":\"公告\",\"menuJump\":\"列表\",\"tableName\":\"news\",\"unicode\":\"&#xef28;\"}],\"fontClass\":\"icon-common44\",\"menu\":\"用药指导\",\"unicode\":\"&#xef28;\"},{\"child\":[{\"appFrontIcon\":\"cuIcon-brand\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"查看评论\"],\"classname\":\"forum\",\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"menuJump\":\"列表\",\"tableName\":\"forum\",\"unicode\":\"&#xedae;\"}],\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"unicode\":\"&#xedae;\"}],\"hasBackLogin\":\"是\",\"hasBackRegister\":\"否\",\"hasFrontLogin\":\"否\",\"hasFrontRegister\":\"否\",\"pathName\":\"users\",\"roleName\":\"管理员\",\"tableName\":\"users\"}]');

-- ----------------------------
-- Table structure for news
-- ----------------------------
DROP TABLE IF EXISTS `news`;
CREATE TABLE `news`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `title` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `introduction` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `picture` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `content` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 10 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of news
-- ----------------------------
INSERT INTO `news` VALUES (1, '2026-04-18 15:34:51.735502', '春季养生注意事项', '春季养生要注意保暖、调节饮食和适量运动', 'file/news_chunji.jpg', '春季是养生的好时节，建议多吃蔬菜水果，适当进行户外运动，如散步、慢跑等。');
INSERT INTO `news` VALUES (2, '2026-04-18 15:34:51.735502', '高血压患者饮食指南', '高血压患者应控制盐分摄入，减少油腻食物', 'file/news_gaoxueya.jpg', '每日盐摄入量应控制在6克以下，多吃富含钾的食物如香蕉、菠菜等。');
INSERT INTO `news` VALUES (3, '2026-04-18 15:34:51.735502', '糖尿病自我管理', '糖尿病患者需定期监测血糖，合理膳食', 'file/news_tangniaobing.jpg', '空腹血糖应控制在4.4-7.0mmol/L之间，餐后血糖应控制在10.0mmol/L以下。');
INSERT INTO `news` VALUES (4, '2026-03-17 01:47:57.000000', '老年人心血管保护', '保护心血管要控血脂稳血压规律作息', 'file/news_老年人心血管保护1.jpg,file/news_老年人心血管保护2.jpg,file/news_老年人心血管保护3.jpg', '老年人通过饮食调理和规律作息可保护心血管降低患病风险');
INSERT INTO `news` VALUES (5, '2026-03-17 01:47:57.000000', '户外防晒技巧', '户外防晒要涂防晒霜加物理遮挡', 'file/news_户外防晒技巧1.jpg,file/news_户外防晒技巧2.jpg,file/news_户外防晒技巧3.jpg', '户外通过物理和化学防晒结合可有效阻挡紫外线保护皮肤');
INSERT INTO `news` VALUES (6, '2026-03-17 01:47:57.000000', '孕期铁元素补充', '孕期补铁可防贫血促胎儿发育', 'file/news_孕期铁元素补充1.jpg,file/news_孕期铁元素补充2.jpg,file/news_孕期铁元素补充3.jpg', '孕期补充铁元素可预防孕妇缺铁性贫血保障胎儿正常发育');
INSERT INTO `news` VALUES (7, '2026-03-17 01:47:57.000000', '快走的健身技巧', '快走需保持身体直立步频适中持续锻炼', 'file/news_快走的健身技巧1.jpg,file/news_快走的健身技巧2.jpg,file/news_快走的健身技巧3.jpg', '快走时保持正确姿势控制步频和时长能达到良好健身效果');
INSERT INTO `news` VALUES (8, '2026-03-17 01:47:57.000000', '减脂期饮食搭配', '减脂饮食要控热量均衡营养', 'file/news_减脂期饮食搭配1.jpg,file/news_减脂期饮食搭配2.jpg,file/news_减脂期饮食搭配3.jpg', '减脂期通过合理搭配蛋白质碳水和蔬菜可达到健康减脂效果');
INSERT INTO `news` VALUES (9, '2026-03-17 01:47:57.000000', '肩周炎康复训练', '肩周炎训练要循序渐进做拉伸', 'file/news_肩周炎康复训练1.jpg,file/news_肩周炎康复训练2.jpg,file/news_肩周炎康复训练3.jpg', '肩周炎患者通过针对性康复训练可缓解疼痛改善关节活动度');

-- ----------------------------
-- Table structure for popup_remind
-- ----------------------------
DROP TABLE IF EXISTS `popup_remind`;
CREATE TABLE `popup_remind`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `userid` bigint(20) NOT NULL,
  `title` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `type` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `brief` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `content` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `remind_time` datetime(6) DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 1 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for sensitive_word
-- ----------------------------
DROP TABLE IF EXISTS `sensitive_word`;
CREATE TABLE `sensitive_word`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `content` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 1 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for suifangjihua
-- ----------------------------
DROP TABLE IF EXISTS `suifangjihua`;
CREATE TABLE `suifangjihua`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `yonghuzhanghao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `yonghuxingming` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xingbie` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `nianling` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `jihuapinci` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `suifangmoshi` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `suifangneirong` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `jihuashijian` date DEFAULT NULL,
  `fabushijian` date DEFAULT NULL,
  `zhanghao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xingming` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 48 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of suifangjihua
-- ----------------------------
INSERT INTO `suifangjihua` VALUES (9, '2026-04-19 09:30:56.663584', 'user001', '用户1', '男', '35', '2次/周', '门诊', '血糖监测', '2026-04-19', '2026-04-19', 'doc001', '都市医生');
INSERT INTO `suifangjihua` VALUES (10, '2026-04-19 09:30:56.664120', 'user001', '用户1', '男', '35', '1次/周', '门诊', '血糖监测', '2026-04-20', '2026-04-19', 'doc001', '都市医生');
INSERT INTO `suifangjihua` VALUES (11, '2026-04-19 09:30:56.664810', 'user001', '用户1', '男', '35', '2次/周', '上门', '血糖监测', '2026-04-21', '2026-04-20', 'doc001', '都市医生');
INSERT INTO `suifangjihua` VALUES (12, '2026-04-19 09:30:56.665661', 'user001', '用户1', '男', '35', '1次/周', '视频', '血糖监测', '2026-04-22', '2026-04-21', 'doc001', '都市医生');
INSERT INTO `suifangjihua` VALUES (13, '2026-04-19 09:30:56.666499', 'user001', '用户1', '男', '35', '1次/周', '电话', '血压监测', '2026-04-23', '2026-04-22', 'doc001', '都市医生');
INSERT INTO `suifangjihua` VALUES (14, '2026-04-19 09:30:56.667204', 'user001', '用户1', '男', '35', '2次/周', '上门', '血压监测', '2026-04-24', '2026-04-23', 'doc001', '都市医生');
INSERT INTO `suifangjihua` VALUES (15, '2026-04-19 09:30:56.667970', 'user001', '用户1', '男', '35', '1次/周', '视频', '血压监测', '2026-04-25', '2026-04-24', 'doc001', '都市医生');
INSERT INTO `suifangjihua` VALUES (16, '2026-04-19 09:30:56.668544', 'user002', '用户2', '女', '28', '2次/周', '上门', '血糖监测', '2026-04-19', '2026-04-19', 'doc002', '钱医生');
INSERT INTO `suifangjihua` VALUES (17, '2026-04-19 09:30:56.668872', 'user002', '用户2', '女', '28', '3次/周', '视频', '血糖监测', '2026-04-20', '2026-04-19', 'doc002', '钱医生');
INSERT INTO `suifangjihua` VALUES (18, '2026-04-19 09:30:56.669048', 'user002', '用户2', '女', '28', '2次/周', '上门', '健康指导', '2026-04-21', '2026-04-20', 'doc002', '钱医生');
INSERT INTO `suifangjihua` VALUES (19, '2026-04-19 09:30:56.669195', 'user002', '用户2', '女', '28', '2次/周', '上门', '血糖监测', '2026-04-22', '2026-04-21', 'doc002', '钱医生');
INSERT INTO `suifangjihua` VALUES (20, '2026-04-19 09:30:56.669572', 'user002', '用户2', '女', '28', '3次/周', '上门', '健康指导', '2026-04-23', '2026-04-22', 'doc002', '钱医生');
INSERT INTO `suifangjihua` VALUES (21, '2026-04-19 09:30:56.669994', 'user002', '用户2', '女', '28', '1次/周', '视频', '综合体检', '2026-04-24', '2026-04-23', 'doc002', '钱医生');
INSERT INTO `suifangjihua` VALUES (22, '2026-04-19 09:30:56.670520', 'user002', '用户2', '女', '28', '2次/周', '视频', '用药评估', '2026-04-25', '2026-04-24', 'doc002', '钱医生');
INSERT INTO `suifangjihua` VALUES (23, '2026-04-19 09:30:56.670953', 'user003', '用户3', '男', '45', '1次/周', '电话', '用药评估', '2026-04-19', '2026-04-19', 'doc003', '孙医生');
INSERT INTO `suifangjihua` VALUES (24, '2026-04-19 09:30:56.671528', 'user003', '用户3', '男', '45', '3次/周', '门诊', '血压监测', '2026-04-20', '2026-04-19', 'doc003', '孙医生');
INSERT INTO `suifangjihua` VALUES (25, '2026-04-19 09:30:56.672185', 'user003', '用户3', '男', '45', '2次/周', '门诊', '健康指导', '2026-04-21', '2026-04-20', 'doc003', '孙医生');
INSERT INTO `suifangjihua` VALUES (26, '2026-04-19 09:30:56.672658', 'user003', '用户3', '男', '45', '1次/周', '上门', '血压监测', '2026-04-22', '2026-04-21', 'doc003', '孙医生');
INSERT INTO `suifangjihua` VALUES (27, '2026-04-19 09:30:56.672834', 'user003', '用户3', '男', '45', '2次/周', '上门', '血糖监测', '2026-04-23', '2026-04-22', 'doc003', '孙医生');
INSERT INTO `suifangjihua` VALUES (28, '2026-04-19 09:30:56.673056', 'user003', '用户3', '男', '45', '1次/周', '上门', '综合体检', '2026-04-24', '2026-04-23', 'doc003', '孙医生');
INSERT INTO `suifangjihua` VALUES (29, '2026-04-19 09:30:56.673243', 'user003', '用户3', '男', '45', '2次/周', '电话', '用药评估', '2026-04-25', '2026-04-24', 'doc003', '孙医生');
INSERT INTO `suifangjihua` VALUES (30, '2026-04-19 09:30:56.673410', 'user004', '用户4', '女', '32', '2次/周', '门诊', '用药评估', '2026-04-19', '2026-04-19', '4', '刘芳');
INSERT INTO `suifangjihua` VALUES (31, '2026-04-19 09:30:56.673800', 'user004', '用户4', '女', '32', '2次/周', '电话', '血压监测', '2026-04-20', '2026-04-19', '4', '刘芳');
INSERT INTO `suifangjihua` VALUES (32, '2026-04-19 09:30:56.674046', 'user004', '用户4', '女', '32', '1次/周', '电话', '用药评估', '2026-04-21', '2026-04-20', '4', '刘芳');
INSERT INTO `suifangjihua` VALUES (33, '2026-04-19 09:30:56.674241', 'user004', '用户4', '女', '32', '2次/周', '门诊', '血压监测', '2026-04-22', '2026-04-21', '4', '刘芳');
INSERT INTO `suifangjihua` VALUES (34, '2026-04-19 09:30:56.674404', 'user004', '用户4', '女', '32', '3次/周', '电话', '用药评估', '2026-04-23', '2026-04-22', '4', '刘芳');
INSERT INTO `suifangjihua` VALUES (35, '2026-04-19 09:30:56.674591', 'user004', '用户4', '女', '32', '3次/周', '门诊', '血压监测', '2026-04-24', '2026-04-23', '4', '刘芳');
INSERT INTO `suifangjihua` VALUES (36, '2026-04-19 09:30:56.674795', 'user004', '用户4', '女', '32', '3次/周', '上门', '用药评估', '2026-04-25', '2026-04-24', '4', '刘芳');
INSERT INTO `suifangjihua` VALUES (37, '2026-04-19 09:30:56.675061', 'user005', '用户5', '男', '55', '2次/周', '门诊', '综合体检', '2026-04-19', '2026-04-19', '5', '陈伟');
INSERT INTO `suifangjihua` VALUES (38, '2026-04-19 09:30:56.675347', 'user005', '用户5', '男', '55', '2次/周', '门诊', '血糖监测', '2026-04-20', '2026-04-19', '5', '陈伟');
INSERT INTO `suifangjihua` VALUES (39, '2026-04-19 09:30:56.676068', 'user005', '用户5', '男', '55', '1次/周', '电话', '血压监测', '2026-04-21', '2026-04-20', '5', '陈伟');
INSERT INTO `suifangjihua` VALUES (40, '2026-04-19 09:30:56.676965', 'user005', '用户5', '男', '55', '1次/周', '上门', '综合体检', '2026-04-22', '2026-04-21', '5', '陈伟');
INSERT INTO `suifangjihua` VALUES (41, '2026-04-19 09:30:56.677632', 'user005', '用户5', '男', '55', '1次/周', '电话', '血糖监测', '2026-04-23', '2026-04-22', '5', '陈伟');
INSERT INTO `suifangjihua` VALUES (42, '2026-04-19 09:30:56.678109', 'user005', '用户5', '男', '55', '1次/周', '电话', '血压监测', '2026-04-24', '2026-04-23', '5', '陈伟');
INSERT INTO `suifangjihua` VALUES (43, '2026-04-19 09:30:56.678674', 'user005', '用户5', '男', '55', '3次/周', '电话', '血糖监测', '2026-04-25', '2026-04-24', '5', '陈伟');
INSERT INTO `suifangjihua` VALUES (44, '2026-04-19 10:07:50.562615', 'user004', '刘芳', '女', '32', '2', 'jia', '', '2026-04-19', '2026-04-19', '', 'aaaa');
INSERT INTO `suifangjihua` VALUES (45, '2026-04-19 16:32:50.000000', 'user001', '用户1', '男', '30', '每天一次', '电话随访', '血压监测', '2026-04-20', '2026-04-19', 'doc001', '董医生');
INSERT INTO `suifangjihua` VALUES (46, '2026-04-19 16:32:56.000000', 'user002', '用户2', '女', '25', '每周一次', '线上随访', '血糖控制和饮食评估', '2026-04-21', '2026-04-19', 'doc001', '董医生');
INSERT INTO `suifangjihua` VALUES (47, '2026-04-19 16:32:56.000000', 'user003', '用户3', '男', '35', '每月一次', '门诊随访', '全面体检和健康评估', '2026-04-25', '2026-04-19', 'doc001', '董医生');

-- ----------------------------
-- Table structure for syslog
-- ----------------------------
DROP TABLE IF EXISTS `syslog`;
CREATE TABLE `syslog`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `username` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `operation` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `method` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `params` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `time` bigint(20) DEFAULT NULL,
  `ip` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 30 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of syslog
-- ----------------------------
INSERT INTO `syslog` VALUES (1, '2026-04-18 15:18:11.919129', 'doc001', '更新健康报告', 'main.Jiankangbaogao_v.jiankangbaogao_update', '{\"id\":1,\"addtime\":\"2026-04-18 15:01:43\",\"baogaobianhao\":\"BG202604001\",\"yonghuzhanghao\":\"user001\",\"yonghuxingming\":\"张三\",\"nianling\":\"35\",\"baogaofujian\":\"\",\"zhanghao\":\"doc001\",\"fengxiandengji\":\"中\",\"jiankangjianyi\":\"<p>建议加强运动，控制饮食</p>\",\"fabushijian\":\"2026-04-18 15:01:43\"}', 11, '127.0.0.1');
INSERT INTO `syslog` VALUES (2, '2026-04-18 22:26:18.004329', 'user001', '新增体检报告上传', 'main.Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_save', '{\"yonghuzhanghao\":\"user001\",\"tijiantupian\":\"\",\"tijianbaogao\":\"file/1776522370041.png\",\"tijianshijian\":\"\",\"shangchuanshijian\":\"2026-04-18 22:26:3\",\"zhanghao\":\"\",\"xingming\":\"\"}', 9, '127.0.0.1');
INSERT INTO `syslog` VALUES (3, '2026-04-18 22:26:47.849263', 'user001', '新增AI客服', 'main.Chat_v.chat_add', '{\"ask\":\"你好\\n\",\"type\":1,\"userid\":\"1\",\"userTableName\":\"yonghu\",\"userImage\":\"file/touxiang1.jpg\",\"userName\":\"user001\"}', 8, '127.0.0.1');
INSERT INTO `syslog` VALUES (4, '2026-04-18 22:26:51.068335', 'user001', '新增AI客服', 'main.Chat_v.chat_save', '{\"reply\":\"你好！很高兴见到你，有什么我可以帮忙的吗？无论是解答问题、提供建议还是陪你聊天，我都在这里为你服务。\",\"userid\":\"1\",\"type\":1,\"userName\":\"智能助手\"}', 3, '127.0.0.1');
INSERT INTO `syslog` VALUES (5, '2026-04-19 10:07:09.841880', 'admin', '新增医生', 'main.Yisheng_v.yisheng_save', '{\"zhanghao\":\"doc004\",\"mima\":\"123456\",\"touxiang\":\"\",\"xingming\":\"huzhenhu\",\"xingbie\":\"女\",\"shoujihaoma\":\"15147417123\",\"yishizheng\":\"\",\"shhf\":\"\"}', 13, '127.0.0.1');
INSERT INTO `syslog` VALUES (6, '2026-04-19 10:07:50.565596', 'admin', '新增随访计划', 'main.Suifangjihua_v.suifangjihua_save', '{\"yonghuzhanghao\":\"user004\",\"yonghuxingming\":\"刘芳\",\"xingbie\":\"女\",\"nianling\":\"32\",\"jihuapinci\":\"2\",\"suifangmoshi\":\"jia\",\"suifangneirong\":\"\",\"jihuashijian\":\"2026-04-19\",\"fabushijian\":\"2026-04-19\",\"zhanghao\":\"\",\"xingming\":\"aaaa\"}', 5, '127.0.0.1');
INSERT INTO `syslog` VALUES (7, '2026-04-19 10:20:52.701163', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"user006\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"aaa\",\"xingbie\":\"女\",\"shoujihaoma\":\"\",\"nianling\":\"34\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 10, '127.0.0.1');
INSERT INTO `syslog` VALUES (8, '2026-04-19 10:27:59.122985', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"user006\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"aaa\",\"xingbie\":\"女\",\"shoujihaoma\":\"\",\"nianling\":\"33\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 289, '127.0.0.1');
INSERT INTO `syslog` VALUES (9, '2026-04-19 10:28:03.801032', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"user006\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"aaa\",\"xingbie\":\"女\",\"shoujihaoma\":\"\",\"nianling\":\"33\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 124, '127.0.0.1');
INSERT INTO `syslog` VALUES (10, '2026-04-19 10:28:04.161711', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"user006\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"aaa\",\"xingbie\":\"女\",\"shoujihaoma\":\"\",\"nianling\":\"33\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 66, '127.0.0.1');
INSERT INTO `syslog` VALUES (11, '2026-04-19 10:28:04.349554', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"user006\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"aaa\",\"xingbie\":\"女\",\"shoujihaoma\":\"\",\"nianling\":\"33\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 68, '127.0.0.1');
INSERT INTO `syslog` VALUES (12, '2026-04-19 10:28:34.123192', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"aaa\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"dsa\",\"xingbie\":\"男\",\"shoujihaoma\":\"\",\"nianling\":\"44\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 41, '127.0.0.1');
INSERT INTO `syslog` VALUES (13, '2026-04-19 10:28:34.800156', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"aaa\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"dsa\",\"xingbie\":\"男\",\"shoujihaoma\":\"\",\"nianling\":\"44\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 67, '127.0.0.1');
INSERT INTO `syslog` VALUES (14, '2026-04-19 10:28:34.968845', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"aaa\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"dsa\",\"xingbie\":\"男\",\"shoujihaoma\":\"\",\"nianling\":\"44\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 81, '127.0.0.1');
INSERT INTO `syslog` VALUES (15, '2026-04-19 10:28:35.622935', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"aaa\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"dsa\",\"xingbie\":\"男\",\"shoujihaoma\":\"\",\"nianling\":\"44\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 67, '127.0.0.1');
INSERT INTO `syslog` VALUES (16, '2026-04-19 10:28:35.899314', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"aaa\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"dsa\",\"xingbie\":\"男\",\"shoujihaoma\":\"\",\"nianling\":\"44\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 188, '127.0.0.1');
INSERT INTO `syslog` VALUES (17, '2026-04-19 10:28:36.302900', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"aaa\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"dsa\",\"xingbie\":\"男\",\"shoujihaoma\":\"\",\"nianling\":\"44\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 90, '127.0.0.1');
INSERT INTO `syslog` VALUES (18, '2026-04-19 10:28:36.424864', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"aaa\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"dsa\",\"xingbie\":\"男\",\"shoujihaoma\":\"\",\"nianling\":\"44\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 89, '127.0.0.1');
INSERT INTO `syslog` VALUES (19, '2026-04-19 10:48:06.103470', 'admin', '新增用户', 'main.Yonghu_v.yonghu_save', '{\"yonghuzhanghao\":\"11111\",\"mima\":\"123456\",\"touxiang\":\"\",\"yonghuxingming\":\"aaa\",\"xingbie\":\"女\",\"shoujihaoma\":\"\",\"nianling\":\"\",\"jinjilianxiren\":\"\",\"shhf\":\"\"}', 4, '127.0.0.1');
INSERT INTO `syslog` VALUES (20, '2026-04-19 10:48:16.230432', 'admin', '更新用户', 'main.Yonghu_v.yonghu_update', '{\"id\":6,\"addtime\":\"2026-04-19 10:48:06\",\"yonghuzhanghao\":\"11111\",\"mima\":\"e10adc3949ba59abbe56e057f20f883e\",\"touxiang\":\"\",\"yonghuxingming\":\"aaa\",\"xingbie\":\"女\",\"shoujihaoma\":\"\",\"nianling\":\"\",\"jinjilianxiren\":\"\",\"sfsh\":\"是\",\"shhf\":\"a\",\"maxPasswordWrong\":-1,\"isLocked\":0}', 28, '127.0.0.1');
INSERT INTO `syslog` VALUES (21, '2026-04-19 10:49:11.428818', 'admin', '新增体检报告上传', 'main.Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_save', '{\"yonghuzhanghao\":\"user001\",\"tijiantupian\":\"file/1776566939403.png\",\"tijianbaogao\":\"file/1776566948584.docx\",\"tijianshijian\":\"2026-04-19\",\"shangchuanshijian\":\"2026-04-19 10:48:42\",\"zhanghao\":\"\",\"xingming\":\"\"}', 6, '127.0.0.1');
INSERT INTO `syslog` VALUES (22, '2026-04-19 10:56:56.023386', 'admin', '更新医生', 'main.Yisheng_v.yisheng_update', '{\"id\":5,\"addtime\":\"2026-04-19 10:47:10\",\"zhanghao\":\"dr_success\",\"mima\":\"e10adc3949ba59abbe56e057f20f883e\",\"touxiang\":\"\",\"xingming\":\"TestDoc\",\"xingbie\":\"male\",\"shoujihaoma\":\"\",\"yishizheng\":\"\",\"sfsh\":\"是\",\"shhf\":\"aa\"}', 35, '127.0.0.1');
INSERT INTO `syslog` VALUES (23, '2026-04-19 10:56:58.990724', 'admin', '更新医生', 'main.Yisheng_v.yisheng_update', '{\"id\":4,\"addtime\":\"2026-04-19 10:45:46\",\"zhanghao\":\"test_explicit\",\"mima\":\"123\",\"touxiang\":\"\",\"xingming\":\"Test\",\"xingbie\":\"male\",\"shoujihaoma\":\"\",\"yishizheng\":\"\",\"sfsh\":\"是\",\"shhf\":\"aa\"}', 37, '127.0.0.1');
INSERT INTO `syslog` VALUES (24, '2026-04-19 11:51:25.040840', 'user001', '更新用户', 'main.Yonghu_v.yonghu_update', '{\"id\":1,\"addtime\":\"2026-04-18 15:01:21\",\"yonghuzhanghao\":\"user001\",\"mima\":\"e10adc3949ba59abbe56e057f20f883e\",\"touxiang\":\"file/touxiang1.jpg\",\"yonghuxingming\":\"张三\",\"xingbie\":\"男\",\"shoujihaoma\":\"13800138001\",\"nianling\":\"35\",\"jinjilianxiren\":\"李四\",\"sfsh\":\"是\",\"shhf\":\"\",\"maxPasswordWrong\":-1,\"isLocked\":0}', 13, '127.0.0.1');
INSERT INTO `syslog` VALUES (25, '2026-04-19 12:00:59.081282', 'doc001', '更新医生', 'main.Yisheng_v.yisheng_update', '{\"id\":1,\"addtime\":\"2026-04-18 15:01:21\",\"zhanghao\":\"doc001\",\"mima\":\"e10adc3949ba59abbe56e057f20f883e\",\"touxiang\":\"file/1776571256165.jpg\",\"xingming\":\"赵医生\",\"xingbie\":\"男\",\"shoujihaoma\":\"13900139001\",\"yishizheng\":\"file/yishizheng1.jpg\",\"sfsh\":\"是\",\"shhf\":\"\"}', 8, '127.0.0.1');
INSERT INTO `syslog` VALUES (26, '2026-04-19 16:38:55.812482', 'doc001', '更新医生', 'main.Yisheng_v.yisheng_update', '{\"id\":1,\"addtime\":\"2026-04-18 15:01:21\",\"zhanghao\":\"doc001\",\"mima\":\"e10adc3949ba59abbe56e057f20f883e\",\"touxiang\":\"file/1776571256165.jpg\",\"xingming\":\"董医生\",\"xingbie\":\"男\",\"shoujihaoma\":\"13900139001\",\"yishizheng\":\"file/yishizheng1.jpg\",\"sfsh\":\"是\",\"shhf\":\"\"}', 15, '127.0.0.1');
INSERT INTO `syslog` VALUES (27, '2026-04-19 17:04:08.984112', 'user001', '新增社区互动', 'main.Forum_v.forum_add', '{\"title\":\"啊啊啊\",\"isdone\":\"开放\",\"isAnonymous\":0,\"content\":\"<p>啊倒萨大大啊</p>\",\"parentid\":0,\"userid\":\"1\",\"username\":\"user001\",\"avatarurl\":\"file/touxiang1.jpg\",\"typeName\":\"Fitness\",\"cover\":\"file/1776589445655.png\"}', 2, '127.0.0.1');
INSERT INTO `syslog` VALUES (28, '2026-04-19 17:12:23.236911', 'user001', '新增论坛举报', 'main.ForumReport_v.forum_report_save', '{\"forumId\":\"\",\"title\":\"\",\"reportUserid\":\"\",\"reportUsername\":\"\",\"reportedUserid\":\"123\",\"reportedUsername\":\"\",\"reason\":\"阿萨大大大\",\"images\":\"\",\"suggestion\":\"\",\"userid\":\"\"}', 16, '127.0.0.1');
INSERT INTO `syslog` VALUES (29, '2026-04-19 17:13:33.600916', 'user001', '新增论坛举报', 'main.ForumReport_v.forum_report_save', '{\"forumId\":\"\",\"title\":\"钱钱钱\",\"reportUserid\":\"\",\"reportUsername\":\"\",\"reportedUserid\":\"撒大大\",\"reportedUsername\":\"\",\"reason\":\"啊大大大撒\",\"images\":\"\",\"suggestion\":\"阿萨大大\",\"userid\":\"\",\"reportType\":\"主题帖举报\"}', 2, '127.0.0.1');

-- ----------------------------
-- Table structure for system_remind
-- ----------------------------
DROP TABLE IF EXISTS `system_remind`;
CREATE TABLE `system_remind`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `userid` bigint(20) NOT NULL,
  `username` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `title` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `content` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `remind_type` varchar(50) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `source_type` varchar(50) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `source_id` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `priority` varchar(20) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `status` varchar(20) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `remind_time` datetime(6) DEFAULT NULL,
  `expire_time` datetime(6) DEFAULT NULL,
  `read_time` datetime(6) DEFAULT NULL,
  `handled_time` datetime(6) DEFAULT NULL,
  `handled_by` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `handled_result` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `metadata` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 1 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for tijianbaogaoshangchuan
-- ----------------------------
DROP TABLE IF EXISTS `tijianbaogaoshangchuan`;
CREATE TABLE `tijianbaogaoshangchuan`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `yonghuzhanghao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `tijiantupian` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `tijianbaogao` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `tijianshijian` date DEFAULT NULL,
  `shangchuanshijian` datetime(6) DEFAULT NULL,
  `zhanghao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `xingming` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 3 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of tijianbaogaoshangchuan
-- ----------------------------
INSERT INTO `tijianbaogaoshangchuan` VALUES (1, '2026-04-18 22:26:17.996605', 'user001', '', 'file/1776522370041.png', NULL, '2026-04-18 22:26:03.000000', '', '');
INSERT INTO `tijianbaogaoshangchuan` VALUES (2, '2026-04-19 10:49:11.425017', 'user001', 'file/1776566939403.png', 'file/1776566948584.docx', '2026-04-19', '2026-04-19 10:48:42.000000', '', '');

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `username` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `password` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `role` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 2 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users
-- ----------------------------
INSERT INTO `users` VALUES (1, '2026-04-18 20:58:02.000000', 'admin', 'e10adc3949ba59abbe56e057f20f883e', 'admin');

-- ----------------------------
-- Table structure for yisheng
-- ----------------------------
DROP TABLE IF EXISTS `yisheng`;
CREATE TABLE `yisheng`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `zhanghao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `mima` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `touxiang` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `xingming` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `xingbie` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `shoujihaoma` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `yishizheng` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `sfsh` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `shhf` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `zhanghao`(`zhanghao`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 6 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of yisheng
-- ----------------------------
INSERT INTO `yisheng` VALUES (1, '2026-04-18 15:01:21.000000', 'doc001', 'e10adc3949ba59abbe56e057f20f883e', 'file/1776571256165.jpg', '董医生', '男', '13900139001', 'file/yishizheng1.jpg', '是', '');
INSERT INTO `yisheng` VALUES (2, '2026-04-18 15:01:21.853350', 'doc002', 'e10adc3949ba59abbe56e057f20f883e', 'file/doc2.jpg', '钱医生', '女', '13900139002', 'file/yishizheng2.jpg', '是', '');
INSERT INTO `yisheng` VALUES (3, '2026-04-18 15:01:21.853350', 'doc003', 'e10adc3949ba59abbe56e057f20f883e', 'file/doc3.jpg', '孙医生', '男', '13900139003', 'file/yishizheng3.jpg', '是', '');
INSERT INTO `yisheng` VALUES (4, '2026-04-19 10:45:46.000000', 'test_explicit', '123', '', 'Test', 'male', '', '', '是', 'aa');
INSERT INTO `yisheng` VALUES (5, '2026-04-19 10:47:10.000000', 'dr_success', 'e10adc3949ba59abbe56e057f20f883e', '', 'TestDoc', 'male', '', '', '是', 'aa');

-- ----------------------------
-- Table structure for yonghu
-- ----------------------------
DROP TABLE IF EXISTS `yonghu`;
CREATE TABLE `yonghu`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `addtime` datetime(6) NOT NULL,
  `yonghuzhanghao` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `mima` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `touxiang` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `yonghuxingming` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `xingbie` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci NOT NULL,
  `shoujihaoma` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `nianling` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `jinjilianxiren` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `sfsh` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `shhf` longtext CHARACTER SET utf8 COLLATE utf8_unicode_ci,
  `max_password_wrong` int(11) NOT NULL,
  `is_locked` int(11) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `yonghuzhanghao`(`yonghuzhanghao`) USING BTREE
) ENGINE = MyISAM AUTO_INCREMENT = 7 CHARACTER SET = utf8 COLLATE = utf8_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of yonghu
-- ----------------------------
INSERT INTO `yonghu` VALUES (1, '2026-04-18 15:01:21.000000', 'user001', 'e10adc3949ba59abbe56e057f20f883e', 'file/touxiang1.jpg', '张三', '男', '13800138001', '35', '李四', '是', '', -1, 0);
INSERT INTO `yonghu` VALUES (2, '2026-04-18 15:01:21.000000', 'user002', 'e10adc3949ba59abbe56e057f20f883e', 'file/touxiang2.jpg', '李娜', '女', '13800138002', '28', '王五', '是', '', -1, 0);
INSERT INTO `yonghu` VALUES (3, '2026-04-18 15:01:21.000000', 'user003', 'e10adc3949ba59abbe56e057f20f883e', 'file/touxiang3.jpg', '王明', '男', '13800138003', '45', '赵六', '是', '', -1, 0);
INSERT INTO `yonghu` VALUES (4, '2026-04-18 15:01:21.853350', 'user004', 'e10adc3949ba59abbe56e057f20f883e', 'file/touxiang4.jpg', '刘芳', '女', '13800138004', '32', '孙七', '是', '', -1, 0);
INSERT INTO `yonghu` VALUES (5, '2026-04-18 15:01:21.853350', 'user005', 'e10adc3949ba59abbe56e057f20f883e', 'file/touxiang5.jpg', '陈伟', '男', '13800138005', '55', '周八', '是', '', -1, 0);
INSERT INTO `yonghu` VALUES (6, '2026-04-19 10:48:06.000000', '11111', 'e10adc3949ba59abbe56e057f20f883e', '', 'aaa', '女', '', '', '', '是', 'a', -1, 0);

SET FOREIGN_KEY_CHECKS = 1;
