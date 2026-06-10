-- MySQL dump 10.13  Distrib 5.7.44, for Linux (x86_64)
--
-- Host: localhost    Database: cl378510265
-- ------------------------------------------------------
-- Server version	5.7.44

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Current Database: `cl378510265`
--

/*!40000 DROP DATABASE IF EXISTS `cl378510265`*/;

CREATE DATABASE /*!32312 IF NOT EXISTS*/ `cl378510265` /*!40100 DEFAULT CHARACTER SET utf8mb4 */;

USE `cl378510265`;

--
-- Table structure for table `chat`
--

DROP TABLE IF EXISTS `chat`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `chat` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `adminid` bigint(20) DEFAULT NULL COMMENT '管理员id',
  `ask` longtext COLLATE utf8mb4_unicode_ci COMMENT '提问内容',
  `reply` longtext COLLATE utf8mb4_unicode_ci COMMENT '回复内容',
  `isreply` int(11) DEFAULT NULL COMMENT '是否回复',
  `admin_table_name` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '管理表',
  `user_table_name` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '用户表',
  `is_read` int(11) DEFAULT '0' COMMENT '已读1/未读0',
  `user_name` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '用户名',
  `user_image` longtext COLLATE utf8mb4_unicode_ci COMMENT '用户头像',
  `type` int(11) DEFAULT '1' COMMENT '内容(1:文本,2:图片,3:视频,4:文件,5:表情)',
  `userid` bigint(20) NOT NULL COMMENT '用户id',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='AI客服';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `chat`
--

LOCK TABLES `chat` WRITE;
/*!40000 ALTER TABLE `chat` DISABLE KEYS */;
INSERT INTO `chat` VALUES (1,'2026-03-17 01:47:58',1,'提问内容1','回复内容1',1,'管理表1','用户表1',1,'用户名1','file/chatUser_image1.jpg,file/chatUser_image2.jpg,file/chatUser_image3.jpg',1,1),(2,'2026-03-17 01:47:58',2,'提问内容2','回复内容2',2,'管理表2','用户表2',2,'用户名2','file/chatUser_image2.jpg,file/chatUser_image3.jpg,file/chatUser_image4.jpg',2,2),(3,'2026-03-17 01:47:58',3,'提问内容3','回复内容3',3,'管理表3','用户表3',3,'用户名3','file/chatUser_image3.jpg,file/chatUser_image4.jpg,file/chatUser_image5.jpg',3,3),(4,'2026-03-17 01:47:58',4,'提问内容4','回复内容4',4,'管理表4','用户表4',4,'用户名4','file/chatUser_image4.jpg,file/chatUser_image5.jpg,file/chatUser_image6.jpg',4,4),(5,'2026-03-17 01:47:58',5,'提问内容5','回复内容5',5,'管理表5','用户表5',5,'用户名5','file/chatUser_image5.jpg,file/chatUser_image6.jpg,file/chatUser_image7.jpg',5,5),(6,'2026-03-17 01:47:58',6,'提问内容6','回复内容6',6,'管理表6','用户表6',6,'用户名6','file/chatUser_image6.jpg,file/chatUser_image7.jpg,file/chatUser_image8.jpg',6,6),(7,'2026-03-17 01:47:58',7,'提问内容7','回复内容7',7,'管理表7','用户表7',7,'用户名7','file/chatUser_image7.jpg,file/chatUser_image8.jpg,file/chatUser_image9.jpg',7,7),(8,'2026-03-17 01:47:58',8,'提问内容8','回复内容8',8,'管理表8','用户表8',8,'用户名8','file/chatUser_image8.jpg,file/chatUser_image9.jpg,file/chatUser_image10.jpg',8,8),(9,'2026-03-17 01:47:58',9,'提问内容9','回复内容9',9,'管理表9','用户表9',9,'用户名9','file/chatUser_image9.jpg,file/chatUser_image10.jpg,file/chatUser_image11.jpg',9,9),(10,'2026-03-17 01:47:58',10,'提问内容10','回复内容10',10,'管理表10','用户表10',10,'用户名10','file/chatUser_image10.jpg,file/chatUser_image11.jpg,file/chatUser_image12.jpg',10,10);
/*!40000 ALTER TABLE `chat` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `chathelper`
--

DROP TABLE IF EXISTS `chathelper`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `chathelper` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `ask` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '提问内容',
  `reply` longtext COLLATE utf8mb4_unicode_ci COMMENT '回复内容',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='聊天助手';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `chathelper`
--

LOCK TABLES `chathelper` WRITE;
/*!40000 ALTER TABLE `chathelper` DISABLE KEYS */;
INSERT INTO `chathelper` VALUES (1,'2026-03-17 01:47:58','提问内容1','回复内容1'),(2,'2026-03-17 01:47:58','提问内容2','回复内容2'),(3,'2026-03-17 01:47:58','提问内容3','回复内容3'),(4,'2026-03-17 01:47:58','提问内容4','回复内容4'),(5,'2026-03-17 01:47:58','提问内容5','回复内容5'),(6,'2026-03-17 01:47:58','提问内容6','回复内容6'),(7,'2026-03-17 01:47:58','提问内容7','回复内容7'),(8,'2026-03-17 01:47:58','提问内容8','回复内容8'),(9,'2026-03-17 01:47:58','提问内容9','回复内容9'),(10,'2026-03-17 01:47:58','提问内容10','回复内容10');
/*!40000 ALTER TABLE `chathelper` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `config`
--

DROP TABLE IF EXISTS `config`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `config` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `name` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '名称',
  `value` longtext COLLATE utf8mb4_unicode_ci COMMENT '值',
  `url` longtext COLLATE utf8mb4_unicode_ci COMMENT '链接',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='轮播图';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `config`
--

LOCK TABLES `config` WRITE;
/*!40000 ALTER TABLE `config` DISABLE KEYS */;
INSERT INTO `config` VALUES (1,'2026-03-17 01:47:58','swiper1','file/swiperPicture1.jpg',NULL),(2,'2026-03-17 01:47:58','swiper2','file/swiperPicture2.jpg',NULL),(3,'2026-03-17 01:47:58','swiper3','file/swiperPicture3.jpg',NULL);
/*!40000 ALTER TABLE `config` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `forum`
--

DROP TABLE IF EXISTS `forum`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `forum` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `title` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '帖子标题',
  `content` longtext COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '帖子内容',
  `parentid` bigint(20) DEFAULT NULL COMMENT '父节点id',
  `userid` bigint(20) NOT NULL COMMENT '用户id',
  `username` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '用户名',
  `avatarurl` longtext COLLATE utf8mb4_unicode_ci COMMENT '头像',
  `isdone` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '状态',
  `is_top` int(11) DEFAULT '0' COMMENT '是否置顶',
  `top_time` datetime DEFAULT NULL COMMENT '置顶时间',
  `type_name` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '分类名称',
  `cover` longtext COLLATE utf8mb4_unicode_ci COMMENT '封面',
  `is_anonymous` int(11) DEFAULT '0' COMMENT '是否匿名',
  `is_del` int(11) DEFAULT '0' COMMENT '是否删除',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='社区互动';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `forum`
--

LOCK TABLES `forum` WRITE;
/*!40000 ALTER TABLE `forum` DISABLE KEYS */;
INSERT INTO `forum` VALUES (1,'2026-03-17 01:47:57','帖子标题1','帖子内容1',0,1,'用户名1','file/forumAvatarurl1.jpg,file/forumAvatarurl2.jpg,file/forumAvatarurl3.jpg','开放',0,'2026-03-17 09:47:57','分类名称1','file/forumCover1.jpg,file/forumCover2.jpg,file/forumCover3.jpg',1,0),(2,'2026-03-17 01:47:57','帖子标题2','帖子内容2',0,2,'用户名2','file/forumAvatarurl2.jpg,file/forumAvatarurl3.jpg,file/forumAvatarurl4.jpg','开放',0,'2026-03-17 09:47:57','分类名称2','file/forumCover2.jpg,file/forumCover3.jpg,file/forumCover4.jpg',2,0),(3,'2026-03-17 01:47:57','帖子标题3','帖子内容3',0,3,'用户名3','file/forumAvatarurl3.jpg,file/forumAvatarurl4.jpg,file/forumAvatarurl5.jpg','开放',0,'2026-03-17 09:47:57','分类名称3','file/forumCover3.jpg,file/forumCover4.jpg,file/forumCover5.jpg',3,0),(4,'2026-03-17 01:47:57','帖子标题4','帖子内容4',0,4,'用户名4','file/forumAvatarurl4.jpg,file/forumAvatarurl5.jpg,file/forumAvatarurl6.jpg','开放',0,'2026-03-17 09:47:57','分类名称4','file/forumCover4.jpg,file/forumCover5.jpg,file/forumCover6.jpg',4,0),(5,'2026-03-17 01:47:57','帖子标题5','帖子内容5',0,5,'用户名5','file/forumAvatarurl5.jpg,file/forumAvatarurl6.jpg,file/forumAvatarurl7.jpg','开放',0,'2026-03-17 09:47:57','分类名称5','file/forumCover5.jpg,file/forumCover6.jpg,file/forumCover7.jpg',5,0),(6,'2026-03-17 01:47:58','帖子标题6','帖子内容6',0,6,'用户名6','file/forumAvatarurl6.jpg,file/forumAvatarurl7.jpg,file/forumAvatarurl8.jpg','开放',0,'2026-03-17 09:47:58','分类名称6','file/forumCover6.jpg,file/forumCover7.jpg,file/forumCover8.jpg',6,0),(7,'2026-03-17 01:47:58','帖子标题7','帖子内容7',0,7,'用户名7','file/forumAvatarurl7.jpg,file/forumAvatarurl8.jpg,file/forumAvatarurl9.jpg','开放',0,'2026-03-17 09:47:58','分类名称7','file/forumCover7.jpg,file/forumCover8.jpg,file/forumCover9.jpg',7,0),(8,'2026-03-17 01:47:58','帖子标题8','帖子内容8',0,8,'用户名8','file/forumAvatarurl8.jpg,file/forumAvatarurl9.jpg,file/forumAvatarurl10.jpg','开放',0,'2026-03-17 09:47:58','分类名称8','file/forumCover8.jpg,file/forumCover9.jpg,file/forumCover10.jpg',8,0),(9,'2026-03-17 01:47:58','帖子标题9','帖子内容9',0,9,'用户名9','file/forumAvatarurl9.jpg,file/forumAvatarurl10.jpg,file/forumAvatarurl11.jpg','开放',0,'2026-03-17 09:47:58','分类名称9','file/forumCover9.jpg,file/forumCover10.jpg,file/forumCover11.jpg',9,0),(10,'2026-03-17 01:47:58','帖子标题10','帖子内容10',0,10,'用户名10','file/forumAvatarurl10.jpg,file/forumAvatarurl11.jpg,file/forumAvatarurl12.jpg','开放',0,'2026-03-17 09:47:58','分类名称10','file/forumCover10.jpg,file/forumCover11.jpg,file/forumCover12.jpg',10,0);
/*!40000 ALTER TABLE `forum` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `forum_report`
--

DROP TABLE IF EXISTS `forum_report`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `forum_report` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `forum_id` bigint(20) DEFAULT NULL COMMENT '论坛Id',
  `title` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '帖子标题',
  `report_userid` bigint(20) NOT NULL COMMENT '举报人id',
  `report_username` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '举报人账号',
  `reported_userid` bigint(20) NOT NULL COMMENT '被举报人id',
  `reported_username` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '被举报人账号',
  `reason` longtext COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '举报原因',
  `images` longtext COLLATE utf8mb4_unicode_ci COMMENT '举报图片',
  `suggestion` longtext COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '处理建议',
  `status` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT '待处理' COMMENT '处理状态',
  `report_type` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT '主题帖举报' COMMENT '举报类型',
  `userid` bigint(20) NOT NULL COMMENT '用户id',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='论坛举报';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `forum_report`
--

LOCK TABLES `forum_report` WRITE;
/*!40000 ALTER TABLE `forum_report` DISABLE KEYS */;
INSERT INTO `forum_report` VALUES (1,'2026-03-17 01:47:58',1,'帖子标题1',1,'举报人账号1',1,'被举报人账号1','举报原因1','file/forum_reportImages1.jpg,file/forum_reportImages2.jpg,file/forum_reportImages3.jpg','处理建议1','待处理','主题帖举报',1),(2,'2026-03-17 01:47:58',2,'帖子标题2',2,'举报人账号2',2,'被举报人账号2','举报原因2','file/forum_reportImages2.jpg,file/forum_reportImages3.jpg,file/forum_reportImages4.jpg','处理建议2','待处理','主题帖举报',2),(3,'2026-03-17 01:47:58',3,'帖子标题3',3,'举报人账号3',3,'被举报人账号3','举报原因3','file/forum_reportImages3.jpg,file/forum_reportImages4.jpg,file/forum_reportImages5.jpg','处理建议3','待处理','主题帖举报',3),(4,'2026-03-17 01:47:58',4,'帖子标题4',4,'举报人账号4',4,'被举报人账号4','举报原因4','file/forum_reportImages4.jpg,file/forum_reportImages5.jpg,file/forum_reportImages6.jpg','处理建议4','待处理','主题帖举报',4),(5,'2026-03-17 01:47:58',5,'帖子标题5',5,'举报人账号5',5,'被举报人账号5','举报原因5','file/forum_reportImages5.jpg,file/forum_reportImages6.jpg,file/forum_reportImages7.jpg','处理建议5','待处理','主题帖举报',5),(6,'2026-03-17 01:47:58',6,'帖子标题6',6,'举报人账号6',6,'被举报人账号6','举报原因6','file/forum_reportImages6.jpg,file/forum_reportImages7.jpg,file/forum_reportImages8.jpg','处理建议6','待处理','主题帖举报',6),(7,'2026-03-17 01:47:58',7,'帖子标题7',7,'举报人账号7',7,'被举报人账号7','举报原因7','file/forum_reportImages7.jpg,file/forum_reportImages8.jpg,file/forum_reportImages9.jpg','处理建议7','待处理','主题帖举报',7),(8,'2026-03-17 01:47:58',8,'帖子标题8',8,'举报人账号8',8,'被举报人账号8','举报原因8','file/forum_reportImages8.jpg,file/forum_reportImages9.jpg,file/forum_reportImages10.jpg','处理建议8','待处理','主题帖举报',8),(9,'2026-03-17 01:47:58',9,'帖子标题9',9,'举报人账号9',9,'被举报人账号9','举报原因9','file/forum_reportImages9.jpg,file/forum_reportImages10.jpg,file/forum_reportImages11.jpg','处理建议9','待处理','主题帖举报',9),(10,'2026-03-17 01:47:58',10,'帖子标题10',10,'举报人账号10',10,'被举报人账号10','举报原因10','file/forum_reportImages10.jpg,file/forum_reportImages11.jpg,file/forum_reportImages12.jpg','处理建议10','待处理','主题帖举报',10);
/*!40000 ALTER TABLE `forum_report` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `forum_type`
--

DROP TABLE IF EXISTS `forum_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `forum_type` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `type_name` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '分类名称',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='论坛类型';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `forum_type`
--

LOCK TABLES `forum_type` WRITE;
/*!40000 ALTER TABLE `forum_type` DISABLE KEYS */;
INSERT INTO `forum_type` VALUES (1,'2026-03-17 01:47:58','分类名称1'),(2,'2026-03-17 01:47:58','分类名称2'),(3,'2026-03-17 01:47:58','分类名称3'),(4,'2026-03-17 01:47:58','分类名称4'),(5,'2026-03-17 01:47:58','分类名称5'),(6,'2026-03-17 01:47:58','分类名称6'),(7,'2026-03-17 01:47:58','分类名称7'),(8,'2026-03-17 01:47:58','分类名称8'),(9,'2026-03-17 01:47:58','分类名称9'),(10,'2026-03-17 01:47:58','分类名称10');
/*!40000 ALTER TABLE `forum_type` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `gerenjiankangxinxi`
--

DROP TABLE IF EXISTS `gerenjiankangxinxi`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `gerenjiankangxinxi` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `yonghuzhanghao` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '用户账号',
  `yonghuxingming` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '用户姓名',
  `xingbie` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '性别',
  `nianling` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '年龄',
  `xuezhi` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '血脂',
  `xuetang` varchar(16) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '血糖',
  `xueya` varchar(16) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '血压',
  `maibo` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '脉搏',
  `tizhong` varchar(16) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '体重',
  `xinlv` varchar(16) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '心率',
  `bushu` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '步数',
  `shuimianshizhang` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '睡眠时长',
  `zhanghao` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '账号',
  `xingming` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '姓名',
  `jilushijian` datetime DEFAULT NULL COMMENT '记录时间',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='个人健康信息';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `gerenjiankangxinxi`
--

LOCK TABLES `gerenjiankangxinxi` WRITE;
/*!40000 ALTER TABLE `gerenjiankangxinxi` DISABLE KEYS */;
INSERT INTO `gerenjiankangxinxi` VALUES (1,'2026-03-17 01:47:58','用户账号1','用户姓名1','性别1','年龄1','血脂1','5.0','138','脉搏1','88','74','步数1','睡眠时长1','账号1','姓名1','2026-03-17 09:47:58'),(2,'2026-03-17 01:47:58','用户账号2','用户姓名2','性别2','年龄2','血脂2','7.2','145','脉搏2','61','78','步数2','睡眠时长2','账号2','姓名2','2026-03-17 09:47:58'),(3,'2026-03-17 01:47:58','用户账号3','用户姓名3','性别3','年龄3','血脂3','6.0','136','脉搏3','82','73','步数3','睡眠时长3','账号3','姓名3','2026-03-17 09:47:58'),(4,'2026-03-17 01:47:58','用户账号4','用户姓名4','性别4','年龄4','血脂4','6.8','142','脉搏4','60','75','步数4','睡眠时长4','账号4','姓名4','2026-03-17 09:47:58'),(5,'2026-03-17 01:47:58','用户账号5','用户姓名5','性别5','年龄5','血脂5','4.9','125','脉搏5','58','66','步数5','睡眠时长5','账号5','姓名5','2026-03-17 09:47:58'),(6,'2026-03-17 01:47:58','用户账号6','用户姓名6','性别6','年龄6','血脂6','5.5','130','脉搏6','80','70','步数6','睡眠时长6','账号6','姓名6','2026-03-17 09:47:58'),(7,'2026-03-17 01:47:58','用户账号7','用户姓名7','性别7','年龄7','血脂7','5.2','129','脉搏7','62','71','步数7','睡眠时长7','账号7','姓名7','2026-03-17 09:47:58'),(8,'2026-03-17 01:47:58','用户账号8','用户姓名8','性别8','年龄8','血脂8','5.3','135','脉搏8','55','72','步数8','睡眠时长8','账号8','姓名8','2026-03-17 09:47:58'),(9,'2026-03-17 01:47:58','用户账号9','用户姓名9','性别9','年龄9','血脂9','5.4','132','脉搏9','86','69','步数9','睡眠时长9','账号9','姓名9','2026-03-17 09:47:58'),(10,'2026-03-17 01:47:58','用户账号10','用户姓名10','性别10','年龄10','血脂10','5.1','128','脉搏10','72','68','步数10','睡眠时长10','账号10','姓名10','2026-03-17 09:47:58');
/*!40000 ALTER TABLE `gerenjiankangxinxi` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `jiankangbaogao`
--

DROP TABLE IF EXISTS `jiankangbaogao`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `jiankangbaogao` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `baogaobianhao` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '报告编号',
  `yonghuzhanghao` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '用户账号',
  `yonghuxingming` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '用户姓名',
  `nianling` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '年龄',
  `baogaofujian` longtext COLLATE utf8mb4_unicode_ci COMMENT '报告附件',
  `zhanghao` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '账号',
  `fengxiandengji` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '风险等级',
  `jiankangjianyi` longtext COLLATE utf8mb4_unicode_ci COMMENT '健康建议',
  `fabushijian` datetime DEFAULT NULL COMMENT '发布时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `baogaobianhao` (`baogaobianhao`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='健康报告';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `jiankangbaogao`
--

LOCK TABLES `jiankangbaogao` WRITE;
/*!40000 ALTER TABLE `jiankangbaogao` DISABLE KEYS */;
INSERT INTO `jiankangbaogao` VALUES (1,'2026-03-17 01:47:58','1111111111','用户账号1','用户姓名1','年龄1','','账号1','高','健康建议1','2026-03-17 09:47:58'),(2,'2026-03-17 01:47:58','2222222222','用户账号2','用户姓名2','年龄2','','账号2','高','健康建议2','2026-03-17 09:47:58'),(3,'2026-03-17 01:47:58','3333333333','用户账号3','用户姓名3','年龄3','','账号3','高','健康建议3','2026-03-17 09:47:58'),(4,'2026-03-17 01:47:58','4444444444','用户账号4','用户姓名4','年龄4','','账号4','高','健康建议4','2026-03-17 09:47:58'),(5,'2026-03-17 01:47:58','5555555555','用户账号5','用户姓名5','年龄5','','账号5','高','健康建议5','2026-03-17 09:47:58'),(6,'2026-03-17 01:47:58','6666666666','用户账号6','用户姓名6','年龄6','','账号6','高','健康建议6','2026-03-17 09:47:58'),(7,'2026-03-17 01:47:58','7777777777','用户账号7','用户姓名7','年龄7','','账号7','高','健康建议7','2026-03-17 09:47:58'),(8,'2026-03-17 01:47:58','8888888888','用户账号8','用户姓名8','年龄8','','账号8','高','健康建议8','2026-03-17 09:47:58'),(9,'2026-03-17 01:47:58','9999999999','用户账号9','用户姓名9','年龄9','','账号9','高','健康建议9','2026-03-17 09:47:58'),(10,'2026-03-17 01:47:58','11111111110','用户账号10','用户姓名10','年龄10','','账号10','高','健康建议10','2026-03-17 09:47:58');
/*!40000 ALTER TABLE `jiankangbaogao` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `jiankangshuju`
--

DROP TABLE IF EXISTS `jiankangshuju`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `jiankangshuju` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `huanzhe` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '患者ID',
  `xingming` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '姓名',
  `xingbie` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '性别',
  `nianling` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '年龄',
  `shengao` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '身高(cm)',
  `tizhong` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '体重(kg）',
  `xueyashousuoya` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '血压收缩压(mmHg)',
  `xueyashuzhangya` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '血压舒张压(mmHg)',
  `xinlv` int(11) DEFAULT NULL COMMENT '心率(次/分钟)',
  `xuetangzhi` int(11) DEFAULT NULL COMMENT '血糖值(mmol/L)',
  `danguchun` int(11) DEFAULT NULL COMMENT '胆固醇(mg/dL)',
  `jiuzhenkeshi` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '就诊科室',
  `jiuzhenleixing` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '就诊类型',
  `jibingleixing` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '疾病类型',
  `xiyanshi` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '吸烟史',
  `yinjiushi` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '饮酒史',
  `yundongpinlv` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '运动频率',
  `shuimianshizhang` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '睡眠时长(小时/天)',
  `guominshi` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '过敏史',
  `jiazubingshi` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '家族病史',
  `yiliaofeiyong` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '医疗费用(元)',
  `kangfupingfen` double DEFAULT NULL COMMENT '康复评分',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='健康数据';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `jiankangshuju`
--

LOCK TABLES `jiankangshuju` WRITE;
/*!40000 ALTER TABLE `jiankangshuju` DISABLE KEYS */;
INSERT INTO `jiankangshuju` VALUES (1,'2026-03-17 01:47:58','患者ID1','姓名1','性别1','年龄1','身高(cm)1','体重(kg）1','血压收缩压(mmHg)1','血压舒张压(mmHg)1',1,1,1,'就诊科室1','就诊类型1','疾病类型1','吸烟史1','饮酒史1','运动频率1','睡眠时长(小时/天)1','过敏史1','家族病史1','医疗费用(元)1',1),(2,'2026-03-17 01:47:58','患者ID2','姓名2','性别2','年龄2','身高(cm)2','体重(kg）2','血压收缩压(mmHg)2','血压舒张压(mmHg)2',2,2,2,'就诊科室2','就诊类型2','疾病类型2','吸烟史2','饮酒史2','运动频率2','睡眠时长(小时/天)2','过敏史2','家族病史2','医疗费用(元)2',2),(3,'2026-03-17 01:47:58','患者ID3','姓名3','性别3','年龄3','身高(cm)3','体重(kg）3','血压收缩压(mmHg)3','血压舒张压(mmHg)3',3,3,3,'就诊科室3','就诊类型3','疾病类型3','吸烟史3','饮酒史3','运动频率3','睡眠时长(小时/天)3','过敏史3','家族病史3','医疗费用(元)3',3),(4,'2026-03-17 01:47:58','患者ID4','姓名4','性别4','年龄4','身高(cm)4','体重(kg）4','血压收缩压(mmHg)4','血压舒张压(mmHg)4',4,4,4,'就诊科室4','就诊类型4','疾病类型4','吸烟史4','饮酒史4','运动频率4','睡眠时长(小时/天)4','过敏史4','家族病史4','医疗费用(元)4',4),(5,'2026-03-17 01:47:58','患者ID5','姓名5','性别5','年龄5','身高(cm)5','体重(kg）5','血压收缩压(mmHg)5','血压舒张压(mmHg)5',5,5,5,'就诊科室5','就诊类型5','疾病类型5','吸烟史5','饮酒史5','运动频率5','睡眠时长(小时/天)5','过敏史5','家族病史5','医疗费用(元)5',5),(6,'2026-03-17 01:47:58','患者ID6','姓名6','性别6','年龄6','身高(cm)6','体重(kg）6','血压收缩压(mmHg)6','血压舒张压(mmHg)6',6,6,6,'就诊科室6','就诊类型6','疾病类型6','吸烟史6','饮酒史6','运动频率6','睡眠时长(小时/天)6','过敏史6','家族病史6','医疗费用(元)6',6),(7,'2026-03-17 01:47:58','患者ID7','姓名7','性别7','年龄7','身高(cm)7','体重(kg）7','血压收缩压(mmHg)7','血压舒张压(mmHg)7',7,7,7,'就诊科室7','就诊类型7','疾病类型7','吸烟史7','饮酒史7','运动频率7','睡眠时长(小时/天)7','过敏史7','家族病史7','医疗费用(元)7',7),(8,'2026-03-17 01:47:58','患者ID8','姓名8','性别8','年龄8','身高(cm)8','体重(kg）8','血压收缩压(mmHg)8','血压舒张压(mmHg)8',8,8,8,'就诊科室8','就诊类型8','疾病类型8','吸烟史8','饮酒史8','运动频率8','睡眠时长(小时/天)8','过敏史8','家族病史8','医疗费用(元)8',8),(9,'2026-03-17 01:47:58','患者ID9','姓名9','性别9','年龄9','身高(cm)9','体重(kg）9','血压收缩压(mmHg)9','血压舒张压(mmHg)9',9,9,9,'就诊科室9','就诊类型9','疾病类型9','吸烟史9','饮酒史9','运动频率9','睡眠时长(小时/天)9','过敏史9','家族病史9','医疗费用(元)9',9),(10,'2026-03-17 01:47:58','患者ID10','姓名10','性别10','年龄10','身高(cm)10','体重(kg）10','血压收缩压(mmHg)10','血压舒张压(mmHg)10',10,10,10,'就诊科室10','就诊类型10','疾病类型10','吸烟史10','饮酒史10','运动频率10','睡眠时长(小时/天)10','过敏史10','家族病史10','医疗费用(元)10',10);
/*!40000 ALTER TABLE `jiankangshuju` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `menu`
--

DROP TABLE IF EXISTS `menu`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `menu` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `menujson` longtext COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '菜单',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='菜单';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `menu`
--

LOCK TABLES `menu` WRITE;
/*!40000 ALTER TABLE `menu` DISABLE KEYS */;
INSERT INTO `menu` VALUES (1,'2026-03-17 01:47:58','[{\"backMenu\":[{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-keyboard\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"tijianbaogaoshangchuan\",\"menu\":\"体检报告上传\",\"menuJump\":\"列表\",\"tableName\":\"tijianbaogaoshangchuan\"}],\"fontClass\":\"icon-common15\",\"menu\":\"体检报告上传管理\",\"unicode\":\"&#xedfc;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"导出\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\"],\"classname\":\"jiankangbaogao\",\"menu\":\"健康报告\",\"menuJump\":\"列表\",\"tableName\":\"jiankangbaogao\"}],\"fontClass\":\"icon-common17\",\"menu\":\"健康报告管理\",\"unicode\":\"&#xedfe;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\"],\"classname\":\"suifangjihua\",\"menu\":\"随访计划\",\"menuJump\":\"列表\",\"tableName\":\"suifangjihua\"}],\"fontClass\":\"icon-common31\",\"menu\":\"随访计划管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"血糖\",\"血压\",\"血脂\",\"首页总数\",\"首页统计\"],\"appFrontIcon\":\"cuIcon-clothes\",\"buttons\":[\"查看\",\"血糖\",\"血压\",\"血脂\"],\"classname\":\"gerenjiankangxinxi\",\"menu\":\"个人健康信息\",\"menuJump\":\"列表\",\"tableName\":\"gerenjiankangxinxi\"}],\"fontClass\":\"icon-common31\",\"menu\":\"健康指标管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-wenzi\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"forum\",\"menu\":\"我的发布\",\"menuJump\":\"14\",\"tableName\":\"forum\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-paint\",\"buttons\":[\"查看\",\"修改\",\"删除\"],\"classname\":\"forumReport\",\"menu\":\"论坛举报\",\"menuJump\":\"列表\",\"tableName\":\"forum_report\"}],\"fontClass\":\"icon-common39\",\"menu\":\"社区互动\",\"unicode\":\"&#xeeba;\"}],\"frontMenu\":[{\"child\":[{\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\"],\"classname\":\"news\",\"fontClass\":\"icon-common44\",\"menu\":\"公告\",\"menuJump\":\"列表\",\"tableName\":\"news\",\"unicode\":\"&#xef28;\"}],\"fontClass\":\"icon-common44\",\"menu\":\"用药指导\",\"unicode\":\"&#xef28;\"},{\"child\":[{\"appFrontIcon\":\"cuIcon-brand\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"查看评论\"],\"classname\":\"forum\",\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"menuJump\":\"列表\",\"tableName\":\"forum\",\"unicode\":\"&#xedae;\"}],\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"unicode\":\"&#xedae;\"}],\"hasBackLogin\":\"否\",\"hasBackRegister\":\"否\",\"hasFrontLogin\":\"是\",\"hasFrontRegister\":\"是\",\"pathName\":\"yonghu\",\"roleName\":\"用户\",\"tableName\":\"yonghu\"},{\"backMenu\":[{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"血糖\",\"血压\",\"血脂\",\"首页总数\",\"首页统计\"],\"appFrontIcon\":\"cuIcon-clothes\",\"buttons\":[\"查看\",\"首页总数\",\"首页统计\"],\"classname\":\"gerenjiankangxinxi\",\"menu\":\"个人健康信息\",\"menuJump\":\"列表\",\"tableName\":\"gerenjiankangxinxi\"}],\"fontClass\":\"icon-common31\",\"menu\":\"健康指标管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-keyboard\",\"buttons\":[\"查看\"],\"classname\":\"tijianbaogaoshangchuan\",\"menu\":\"体检报告上传\",\"menuJump\":\"列表\",\"tableName\":\"tijianbaogaoshangchuan\"}],\"fontClass\":\"icon-common15\",\"menu\":\"体检报告上传管理\",\"unicode\":\"&#xedfc;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"导出\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"导出\"],\"classname\":\"jiankangbaogao\",\"menu\":\"健康报告\",\"menuJump\":\"列表\",\"tableName\":\"jiankangbaogao\"}],\"fontClass\":\"icon-common17\",\"menu\":\"健康报告管理\",\"unicode\":\"&#xedfe;\"},{\"child\":[{\"allButtons\":[\"查看\"],\"appFrontIcon\":\"cuIcon-pay\",\"buttons\":[\"查看\"],\"classname\":\"board\",\"menu\":\"看板\",\"tableName\":\"board\"}],\"menu\":\"看板管理\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"suifangjihua\",\"menu\":\"随访计划\",\"menuJump\":\"列表\",\"tableName\":\"suifangjihua\"}],\"fontClass\":\"icon-common31\",\"menu\":\"随访计划管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"姓名统计\",\"性别统计\",\"就诊科室统计\",\"吸烟统计\",\"饮酒史统计\",\"热力图展示\",\"导出\",\"导入\",\"首页总数\",\"首页统计\"],\"appFrontIcon\":\"cuIcon-send\",\"buttons\":[\"查看\",\"修改\",\"删除\",\"导出\",\"导入\",\"首页总数\",\"首页统计\"],\"classname\":\"jiankangshuju\",\"menu\":\"健康数据\",\"menuJump\":\"列表\",\"tableName\":\"jiankangshuju\"}],\"fontClass\":\"icon-common13\",\"menu\":\"健康数据管理\",\"unicode\":\"&#xedf7;\"}],\"frontMenu\":[{\"child\":[{\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\"],\"classname\":\"news\",\"fontClass\":\"icon-common44\",\"menu\":\"公告\",\"menuJump\":\"列表\",\"tableName\":\"news\",\"unicode\":\"&#xef28;\"}],\"fontClass\":\"icon-common44\",\"menu\":\"用药指导\",\"unicode\":\"&#xef28;\"},{\"child\":[{\"appFrontIcon\":\"cuIcon-brand\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"查看评论\"],\"classname\":\"forum\",\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"menuJump\":\"列表\",\"tableName\":\"forum\",\"unicode\":\"&#xedae;\"}],\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"unicode\":\"&#xedae;\"}],\"hasBackLogin\":\"是\",\"hasBackRegister\":\"是\",\"hasFrontLogin\":\"否\",\"hasFrontRegister\":\"否\",\"pathName\":\"yisheng\",\"roleName\":\"医生\",\"tableName\":\"yisheng\"},{\"backMenu\":[{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"姓名统计\",\"性别统计\",\"就诊科室统计\",\"吸烟统计\",\"饮酒史统计\",\"热力图展示\",\"导出\",\"导入\",\"首页总数\",\"首页统计\"],\"appFrontIcon\":\"cuIcon-send\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"导出\",\"导入\",\"首页总数\",\"首页统计\"],\"classname\":\"jiankangshuju\",\"menu\":\"健康数据\",\"menuJump\":\"列表\",\"tableName\":\"jiankangshuju\"}],\"fontClass\":\"icon-common13\",\"menu\":\"健康数据管理\",\"unicode\":\"&#xedf7;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-news\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"popupRemind\",\"menu\":\"弹窗提醒\",\"menuJump\":\"列表\",\"tableName\":\"popup_remind\"}],\"fontClass\":\"icon-common23\",\"menu\":\"弹窗提醒管理\",\"unicode\":\"&#xee05;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"血糖\",\"血压\",\"血脂\",\"首页总数\",\"首页统计\"],\"appFrontIcon\":\"cuIcon-clothes\",\"buttons\":[\"查看\",\"修改\",\"删除\",\"首页总数\",\"首页统计\"],\"classname\":\"gerenjiankangxinxi\",\"menu\":\"个人健康信息\",\"menuJump\":\"列表\",\"tableName\":\"gerenjiankangxinxi\"}],\"fontClass\":\"icon-common31\",\"menu\":\"健康指标管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-keyboard\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"tijianbaogaoshangchuan\",\"menu\":\"体检报告上传\",\"menuJump\":\"列表\",\"tableName\":\"tijianbaogaoshangchuan\"}],\"fontClass\":\"icon-common15\",\"menu\":\"体检报告上传管理\",\"unicode\":\"&#xedfc;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"导出\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\",\"修改\",\"删除\",\"导出\"],\"classname\":\"jiankangbaogao\",\"menu\":\"健康报告\",\"menuJump\":\"列表\",\"tableName\":\"jiankangbaogao\"}],\"fontClass\":\"icon-common17\",\"menu\":\"健康报告管理\",\"unicode\":\"&#xedfe;\"},{\"child\":[{\"allButtons\":[\"查看\",\"修改\"],\"appFrontIcon\":\"cuIcon-full\",\"buttons\":[\"查看\",\"修改\"],\"classname\":\"sensitiveWord\",\"menu\":\"敏感词\",\"menuJump\":\"列表\",\"tableName\":\"sensitive_word\"}],\"fontClass\":\"icon-common21\",\"menu\":\"敏感词管理\",\"unicode\":\"&#xee03;\"},{\"child\":[{\"allButtons\":[\"查看\"],\"appFrontIcon\":\"cuIcon-pay\",\"buttons\":[\"查看\"],\"classname\":\"board\",\"menu\":\"看板\",\"tableName\":\"board\"}],\"menu\":\"看板管理\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-wenzi\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"syslog\",\"menu\":\"操作日志\",\"menuJump\":\"列表\",\"tableName\":\"syslog\"}],\"fontClass\":\"icon-common42\",\"menu\":\"操作日志管理\",\"unicode\":\"&#xef24;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"suifangjihua\",\"menu\":\"随访计划\",\"menuJump\":\"列表\",\"tableName\":\"suifangjihua\"}],\"fontClass\":\"icon-common31\",\"menu\":\"随访计划管理\",\"unicode\":\"&#xee48;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-cardboard\",\"buttons\":[\"查看\",\"修改\",\"删除\"],\"classname\":\"config\",\"menu\":\"轮播图\",\"menuJump\":\"列表\",\"tableName\":\"config\"},{\"allButtons\":[\"菜单管理\"],\"appFrontIcon\":\"cuIcon-brand\",\"buttons\":[\"菜单管理\"],\"classname\":\"menu\",\"menu\":\"菜单\",\"menuJump\":\"列表\",\"tableName\":\"menu\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-paint\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"news\",\"menu\":\"公告\",\"menuJump\":\"列表\",\"tableName\":\"news\"}],\"fontClass\":\"icon-common42\",\"menu\":\"系统管理\",\"unicode\":\"&#xef24;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"查看评论\"],\"appFrontIcon\":\"cuIcon-wenzi\",\"buttons\":[\"查看\",\"修改\",\"删除\",\"查看评论\"],\"classname\":\"forum\",\"menu\":\"社区互动\",\"tableName\":\"forum\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-present\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"forumType\",\"menu\":\"论坛类型\",\"menuJump\":\"列表\",\"tableName\":\"forum_type\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-paint\",\"buttons\":[\"查看\",\"修改\",\"删除\"],\"classname\":\"forumReport\",\"menu\":\"论坛举报\",\"menuJump\":\"列表\",\"tableName\":\"forum_report\"}],\"fontClass\":\"icon-common39\",\"menu\":\"社区互动\",\"unicode\":\"&#xeeba;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-circle\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"classname\":\"chat\",\"menu\":\"AI客服\",\"menuJump\":\"列表\",\"tableName\":\"chat\"}],\"fontClass\":\"icon-common12\",\"menu\":\"AI客服管理\",\"unicode\":\"&#xedf4;\"},{\"child\":[{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"审核\",\"导出\"],\"appFrontIcon\":\"cuIcon-wenzi\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"审核\",\"导出\"],\"classname\":\"yonghu\",\"menu\":\"用户\",\"menuJump\":\"列表\",\"tableName\":\"yonghu\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\"],\"appFrontIcon\":\"cuIcon-vipcard\",\"buttons\":[\"查看\",\"修改\",\"新增\"],\"classname\":\"users\",\"menu\":\"管理员\",\"menuJump\":\"列表\",\"tableName\":\"users\"},{\"allButtons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"审核\"],\"appFrontIcon\":\"cuIcon-album\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"审核\"],\"classname\":\"yisheng\",\"menu\":\"医生\",\"menuJump\":\"列表\",\"tableName\":\"yisheng\"}],\"fontClass\":\"icon-user8\",\"menu\":\"用户管理\",\"unicode\":\"&#xef9e;\"}],\"frontMenu\":[{\"child\":[{\"appFrontIcon\":\"cuIcon-discover\",\"buttons\":[\"查看\"],\"classname\":\"news\",\"fontClass\":\"icon-common44\",\"menu\":\"公告\",\"menuJump\":\"列表\",\"tableName\":\"news\",\"unicode\":\"&#xef28;\"}],\"fontClass\":\"icon-common44\",\"menu\":\"用药指导\",\"unicode\":\"&#xef28;\"},{\"child\":[{\"appFrontIcon\":\"cuIcon-brand\",\"buttons\":[\"新增\",\"查看\",\"修改\",\"删除\",\"查看评论\"],\"classname\":\"forum\",\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"menuJump\":\"列表\",\"tableName\":\"forum\",\"unicode\":\"&#xedae;\"}],\"fontClass\":\"icon-common5\",\"menu\":\"社区互动\",\"unicode\":\"&#xedae;\"}],\"hasBackLogin\":\"是\",\"hasBackRegister\":\"否\",\"hasFrontLogin\":\"否\",\"hasFrontRegister\":\"否\",\"pathName\":\"users\",\"roleName\":\"管理员\",\"tableName\":\"users\"}]');
/*!40000 ALTER TABLE `menu` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `news`
--

DROP TABLE IF EXISTS `news`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `news` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `title` varchar(32) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '标题',
  `introduction` longtext COLLATE utf8mb4_unicode_ci COMMENT '简介',
  `picture` longtext COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '图片',
  `content` longtext COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '内容',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='公告';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `news`
--

LOCK TABLES `news` WRITE;
/*!40000 ALTER TABLE `news` DISABLE KEYS */;
INSERT INTO `news` VALUES (1,'2026-03-17 01:47:57','冬季皮肤护理','冬季护肤要做好保湿减少刺激','file/news_冬季皮肤护理1.jpg,file/news_冬季皮肤护理2.jpg,file/news_冬季皮肤护理3.jpg','冬季通过保湿和调整生活习惯可改善皮肤干燥粗糙问题'),(2,'2026-03-17 01:47:57','瑜伽呼吸练习','瑜伽呼吸要深慢匀专注呼吸节奏','file/news_瑜伽呼吸练习1.jpg,file/news_瑜伽呼吸练习2.jpg,file/news_瑜伽呼吸练习3.jpg','通过正确的瑜伽呼吸练习可放松身心提升专注力缓解焦虑'),(3,'2026-03-17 01:47:57','高血压运动建议','高血压运动要选有氧类型循序渐进','file/news_高血压运动建议1.jpg,file/news_高血压运动建议2.jpg,file/news_高血压运动建议3.jpg','高血压患者通过适度有氧运动可辅助控制血压改善心血管功能'),(4,'2026-03-17 01:47:57','家庭急救常识','家庭急救要懂方法分情况及时就医','file/news_家庭急救常识1.jpg,file/news_家庭急救常识2.jpg,file/news_家庭急救常识3.jpg','掌握基础家庭急救常识可在突发状况时采取正确处理措施'),(5,'2026-03-17 01:47:57','老年人心血管保护','保护心血管要控血脂稳血压规律作息','file/news_老年人心血管保护1.jpg,file/news_老年人心血管保护2.jpg,file/news_老年人心血管保护3.jpg','老年人通过饮食调理和规律作息可保护心血管降低患病风险'),(6,'2026-03-17 01:47:57','户外防晒技巧','户外防晒要涂防晒霜加物理遮挡','file/news_户外防晒技巧1.jpg,file/news_户外防晒技巧2.jpg,file/news_户外防晒技巧3.jpg','户外通过物理和化学防晒结合可有效阻挡紫外线保护皮肤'),(7,'2026-03-17 01:47:57','孕期铁元素补充','孕期补铁可防贫血促胎儿发育','file/news_孕期铁元素补充1.jpg,file/news_孕期铁元素补充2.jpg,file/news_孕期铁元素补充3.jpg','孕期补充铁元素可预防孕妇缺铁性贫血保障胎儿正常发育'),(8,'2026-03-17 01:47:57','快走的健身技巧','快走需保持身体直立步频适中持续锻炼','file/news_快走的健身技巧1.jpg,file/news_快走的健身技巧2.jpg,file/news_快走的健身技巧3.jpg','快走时保持正确姿势控制步频和时长能达到良好健身效果'),(9,'2026-03-17 01:47:57','减脂期饮食搭配','减脂饮食要控热量均衡营养','file/news_减脂期饮食搭配1.jpg,file/news_减脂期饮食搭配2.jpg,file/news_减脂期饮食搭配3.jpg','减脂期通过合理搭配蛋白质碳水和蔬菜可达到健康减脂效果'),(10,'2026-03-17 01:47:57','肩周炎康复训练','肩周炎训练要循序渐进做拉伸','file/news_肩周炎康复训练1.jpg,file/news_肩周炎康复训练2.jpg,file/news_肩周炎康复训练3.jpg','肩周炎患者通过针对性康复训练可缓解疼痛改善关节活动度');
/*!40000 ALTER TABLE `news` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `popup_remind`
--

DROP TABLE IF EXISTS `popup_remind`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `popup_remind` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `userid` bigint(20) NOT NULL COMMENT '发布人用户ID',
  `title` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '标题',
  `type` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT '私人' COMMENT '类型',
  `brief` longtext COLLATE utf8mb4_unicode_ci COMMENT '简介',
  `content` longtext COLLATE utf8mb4_unicode_ci COMMENT '内容',
  `remind_time` datetime DEFAULT NULL COMMENT '提醒时间',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='弹窗提醒';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `popup_remind`
--

LOCK TABLES `popup_remind` WRITE;
/*!40000 ALTER TABLE `popup_remind` DISABLE KEYS */;
/*!40000 ALTER TABLE `popup_remind` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sensitive_word`
--

DROP TABLE IF EXISTS `sensitive_word`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `sensitive_word` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `content` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT '神经病,妈的,弱智' COMMENT '内容',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='敏感词';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sensitive_word`
--

LOCK TABLES `sensitive_word` WRITE;
/*!40000 ALTER TABLE `sensitive_word` DISABLE KEYS */;
INSERT INTO `sensitive_word` VALUES (1,'2026-03-17 01:47:58','神经病,妈的,弱智');
/*!40000 ALTER TABLE `sensitive_word` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `suifangjihua`
--

DROP TABLE IF EXISTS `suifangjihua`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `suifangjihua` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `yonghuzhanghao` varchar(16) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '用户账号',
  `yonghuxingming` varchar(16) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '用户姓名',
  `xingbie` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '性别',
  `nianling` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '年龄',
  `jihuapinci` varchar(16) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '计划频次',
  `suifangmoshi` varchar(16) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '随访模式',
  `suifangneirong` longtext COLLATE utf8mb4_unicode_ci COMMENT '随访内容',
  `jihuashijian` date DEFAULT NULL COMMENT '计划时间',
  `fabushijian` date DEFAULT NULL COMMENT '发布时间',
  `zhanghao` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '账号',
  `xingming` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '姓名',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='随访计划';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `suifangjihua`
--

LOCK TABLES `suifangjihua` WRITE;
/*!40000 ALTER TABLE `suifangjihua` DISABLE KEYS */;
INSERT INTO `suifangjihua` VALUES (1,'2026-03-17 01:47:58','129','李若曦','女','35','每天一次','电话随访','电话随访，询问腹痛情况、用药情况','2026-03-17','2026-03-17','145','朱峰'),(2,'2026-03-17 01:47:58','128','罗子昂','男','28','每天两次','线上随访','门诊随访，伤口检查、肢体活动评估','2026-03-17','2026-03-17','735','吴海涛'),(3,'2026-03-17 01:47:58','123','马子轩','男','34','每天两次','线上随访','电话随访，询问胃部症状、饮食情况','2026-03-17','2026-03-17','689','林伟'),(4,'2026-03-17 01:47:58','125','郑舒然','女','25','每天两次','线上随访','线上随访，询问疼痛情况、理疗执行','2026-03-17','2026-03-17','291','闫芳'),(5,'2026-03-17 01:47:58','124','陈思远','男','38','每天一次','门诊随访','线上随访，询问症状、甲功结果','2026-03-17','2026-03-17','389','罗军'),(6,'2026-03-17 01:47:58','127','周婉清','女','55','每天两次','门诊随访','线上随访，查看血糖记录、饮食情况','2026-03-17','2026-03-17','256','沈丽'),(7,'2026-03-17 01:47:58','122','孙嘉树','男','29','每天两次','电话随访','电话随访，询问血压监测情况、用药依从性','2026-03-17','2026-03-17','234','周婷'),(8,'2026-03-17 01:47:58','132','赵雨婷','女','18','每天三次','电话随访','门诊随访，头颅CT、肌力评估','2026-03-17','2026-03-17','189','李淑敏'),(9,'2026-03-17 01:47:58','126','吴彦辰','男','32','每天两次','门诊随访','门诊随访，心电图、血脂检查','2026-03-17','2026-03-17','278','杨明'),(10,'2026-03-17 01:47:58','131','顾清颜','女','20','每天两次','线上随访','线上随访，询问发作情况、用药情况','2026-03-17','2026-03-17','791','宋佳');
/*!40000 ALTER TABLE `suifangjihua` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `syslog`
--

DROP TABLE IF EXISTS `syslog`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `syslog` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `username` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '用户名',
  `operation` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '用户操作',
  `method` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '请求方法',
  `params` longtext COLLATE utf8mb4_unicode_ci COMMENT '请求参数',
  `time` bigint(20) DEFAULT NULL COMMENT '请求时长(毫秒)',
  `ip` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT 'ip地址',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='操作日志';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `syslog`
--

LOCK TABLES `syslog` WRITE;
/*!40000 ALTER TABLE `syslog` DISABLE KEYS */;
/*!40000 ALTER TABLE `syslog` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tijianbaogaoshangchuan`
--

DROP TABLE IF EXISTS `tijianbaogaoshangchuan`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `tijianbaogaoshangchuan` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `yonghuzhanghao` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '用户账号',
  `tijiantupian` longtext COLLATE utf8mb4_unicode_ci COMMENT '体检图片',
  `tijianbaogao` longtext COLLATE utf8mb4_unicode_ci COMMENT '体检报告',
  `tijianshijian` date DEFAULT NULL COMMENT '体检时间',
  `shangchuanshijian` datetime DEFAULT NULL COMMENT '上传时间',
  `zhanghao` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '账号',
  `xingming` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '姓名',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='体检报告上传';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tijianbaogaoshangchuan`
--

LOCK TABLES `tijianbaogaoshangchuan` WRITE;
/*!40000 ALTER TABLE `tijianbaogaoshangchuan` DISABLE KEYS */;
INSERT INTO `tijianbaogaoshangchuan` VALUES (1,'2026-03-17 01:47:58','用户账号1','file/tijianbaogaoshangchuanTijiantupian1.jpg,file/tijianbaogaoshangchuanTijiantupian2.jpg,file/tijianbaogaoshangchuanTijiantupian3.jpg','','2026-03-17','2026-03-17 09:47:58','账号1','姓名1'),(2,'2026-03-17 01:47:58','用户账号2','file/tijianbaogaoshangchuanTijiantupian2.jpg,file/tijianbaogaoshangchuanTijiantupian3.jpg,file/tijianbaogaoshangchuanTijiantupian4.jpg','','2026-03-17','2026-03-17 09:47:58','账号2','姓名2'),(3,'2026-03-17 01:47:58','用户账号3','file/tijianbaogaoshangchuanTijiantupian3.jpg,file/tijianbaogaoshangchuanTijiantupian4.jpg,file/tijianbaogaoshangchuanTijiantupian5.jpg','','2026-03-17','2026-03-17 09:47:58','账号3','姓名3'),(4,'2026-03-17 01:47:58','用户账号4','file/tijianbaogaoshangchuanTijiantupian4.jpg,file/tijianbaogaoshangchuanTijiantupian5.jpg,file/tijianbaogaoshangchuanTijiantupian6.jpg','','2026-03-17','2026-03-17 09:47:58','账号4','姓名4'),(5,'2026-03-17 01:47:58','用户账号5','file/tijianbaogaoshangchuanTijiantupian5.jpg,file/tijianbaogaoshangchuanTijiantupian6.jpg,file/tijianbaogaoshangchuanTijiantupian7.jpg','','2026-03-17','2026-03-17 09:47:58','账号5','姓名5'),(6,'2026-03-17 01:47:58','用户账号6','file/tijianbaogaoshangchuanTijiantupian6.jpg,file/tijianbaogaoshangchuanTijiantupian7.jpg,file/tijianbaogaoshangchuanTijiantupian8.jpg','','2026-03-17','2026-03-17 09:47:58','账号6','姓名6'),(7,'2026-03-17 01:47:58','用户账号7','file/tijianbaogaoshangchuanTijiantupian7.jpg,file/tijianbaogaoshangchuanTijiantupian8.jpg,file/tijianbaogaoshangchuanTijiantupian9.jpg','','2026-03-17','2026-03-17 09:47:58','账号7','姓名7'),(8,'2026-03-17 01:47:58','用户账号8','file/tijianbaogaoshangchuanTijiantupian8.jpg,file/tijianbaogaoshangchuanTijiantupian9.jpg,file/tijianbaogaoshangchuanTijiantupian10.jpg','','2026-03-17','2026-03-17 09:47:58','账号8','姓名8'),(9,'2026-03-17 01:47:58','用户账号9','file/tijianbaogaoshangchuanTijiantupian9.jpg,file/tijianbaogaoshangchuanTijiantupian10.jpg,file/tijianbaogaoshangchuanTijiantupian11.jpg','','2026-03-17','2026-03-17 09:47:58','账号9','姓名9'),(10,'2026-03-17 01:47:58','用户账号10','file/tijianbaogaoshangchuanTijiantupian10.jpg,file/tijianbaogaoshangchuanTijiantupian11.jpg,file/tijianbaogaoshangchuanTijiantupian12.jpg','','2026-03-17','2026-03-17 09:47:58','账号10','姓名10');
/*!40000 ALTER TABLE `tijianbaogaoshangchuan` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `users` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `username` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '用户名',
  `password` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '密码',
  `role` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT '管理员' COMMENT '角色',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='管理员';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'2026-03-17 01:47:58','admin','admin','管理员');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `yisheng`
--

DROP TABLE IF EXISTS `yisheng`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `yisheng` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `zhanghao` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '账号',
  `mima` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '密码',
  `touxiang` longtext COLLATE utf8mb4_unicode_ci COMMENT '头像',
  `xingming` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '姓名',
  `xingbie` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '性别',
  `shoujihaoma` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '手机号码',
  `yishizheng` longtext COLLATE utf8mb4_unicode_ci COMMENT '医师证',
  `sfsh` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT '待审核' COMMENT '是否审核',
  `shhf` longtext COLLATE utf8mb4_unicode_ci COMMENT '回复内容',
  PRIMARY KEY (`id`),
  UNIQUE KEY `zhanghao` (`zhanghao`)
) ENGINE=InnoDB AUTO_INCREMENT=151 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='医生';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `yisheng`
--

LOCK TABLES `yisheng` WRITE;
/*!40000 ALTER TABLE `yisheng` DISABLE KEYS */;
INSERT INTO `yisheng` VALUES (141,'2026-03-17 01:47:58','账号1','e10adc3949ba59abbe56e057f20f883e','file/yishengTouxiang1.jpg','姓名1','男','19819881111','','是',''),(142,'2026-03-17 01:47:58','账号2','e10adc3949ba59abbe56e057f20f883e','file/yishengTouxiang2.jpg','姓名2','男','19819881112','','是',''),(143,'2026-03-17 01:47:58','账号3','e10adc3949ba59abbe56e057f20f883e','file/yishengTouxiang3.jpg','姓名3','男','19819881113','','是',''),(144,'2026-03-17 01:47:58','账号4','e10adc3949ba59abbe56e057f20f883e','file/yishengTouxiang4.jpg','姓名4','男','19819881114','','是',''),(145,'2026-03-17 01:47:58','账号5','e10adc3949ba59abbe56e057f20f883e','file/yishengTouxiang5.jpg','姓名5','男','19819881115','','是',''),(146,'2026-03-17 01:47:58','账号6','e10adc3949ba59abbe56e057f20f883e','file/yishengTouxiang6.jpg','姓名6','男','19819881116','','是',''),(147,'2026-03-17 01:47:58','账号7','e10adc3949ba59abbe56e057f20f883e','file/yishengTouxiang7.jpg','姓名7','男','19819881117','','是',''),(148,'2026-03-17 01:47:58','账号8','e10adc3949ba59abbe56e057f20f883e','file/yishengTouxiang8.jpg','姓名8','男','19819881118','','是',''),(149,'2026-03-17 01:47:58','账号9','e10adc3949ba59abbe56e057f20f883e','file/yishengTouxiang9.jpg','姓名9','男','19819881119','','是',''),(150,'2026-03-17 01:47:58','账号10','e10adc3949ba59abbe56e057f20f883e','file/yishengTouxiang10.jpg','姓名10','男','198198811110','','是','');
/*!40000 ALTER TABLE `yisheng` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `yonghu`
--

DROP TABLE IF EXISTS `yonghu`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `yonghu` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `yonghuzhanghao` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '用户账号',
  `mima` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '密码',
  `touxiang` longtext COLLATE utf8mb4_unicode_ci COMMENT '头像',
  `yonghuxingming` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '用户姓名',
  `xingbie` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '性别',
  `shoujihaoma` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '手机号码',
  `nianling` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '年龄',
  `jinjilianxiren` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '紧急联系人',
  `sfsh` varchar(200) COLLATE utf8mb4_unicode_ci DEFAULT '待审核' COMMENT '是否审核',
  `shhf` longtext COLLATE utf8mb4_unicode_ci COMMENT '回复内容',
  `max_password_wrong` int(11) NOT NULL DEFAULT '-1' COMMENT '最大密码输错次数',
  `is_locked` int(11) NOT NULL DEFAULT '0' COMMENT '用户锁定状态',
  PRIMARY KEY (`id`),
  UNIQUE KEY `yonghuzhanghao` (`yonghuzhanghao`)
) ENGINE=InnoDB AUTO_INCREMENT=141 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `yonghu`
--

LOCK TABLES `yonghu` WRITE;
/*!40000 ALTER TABLE `yonghu` DISABLE KEYS */;
INSERT INTO `yonghu` VALUES (131,'2026-03-17 01:47:58','用户账号1','e10adc3949ba59abbe56e057f20f883e','file/yonghuTouxiang1.jpg','用户姓名1','男','19819881111','年龄1','紧急联系人1','是','',1,0),(132,'2026-03-17 01:47:58','用户账号2','e10adc3949ba59abbe56e057f20f883e','file/yonghuTouxiang2.jpg','用户姓名2','男','19819881112','年龄2','紧急联系人2','是','',2,0),(133,'2026-03-17 01:47:58','用户账号3','e10adc3949ba59abbe56e057f20f883e','file/yonghuTouxiang3.jpg','用户姓名3','男','19819881113','年龄3','紧急联系人3','是','',3,0),(134,'2026-03-17 01:47:58','用户账号4','e10adc3949ba59abbe56e057f20f883e','file/yonghuTouxiang4.jpg','用户姓名4','男','19819881114','年龄4','紧急联系人4','是','',4,0),(135,'2026-03-17 01:47:58','用户账号5','e10adc3949ba59abbe56e057f20f883e','file/yonghuTouxiang5.jpg','用户姓名5','男','19819881115','年龄5','紧急联系人5','是','',5,0),(136,'2026-03-17 01:47:58','用户账号6','e10adc3949ba59abbe56e057f20f883e','file/yonghuTouxiang6.jpg','用户姓名6','男','19819881116','年龄6','紧急联系人6','是','',6,0),(137,'2026-03-17 01:47:58','用户账号7','e10adc3949ba59abbe56e057f20f883e','file/yonghuTouxiang7.jpg','用户姓名7','男','19819881117','年龄7','紧急联系人7','是','',7,0),(138,'2026-03-17 01:47:58','用户账号8','e10adc3949ba59abbe56e057f20f883e','file/yonghuTouxiang8.jpg','用户姓名8','男','19819881118','年龄8','紧急联系人8','是','',8,0),(139,'2026-03-17 01:47:58','用户账号9','e10adc3949ba59abbe56e057f20f883e','file/yonghuTouxiang9.jpg','用户姓名9','男','19819881119','年龄9','紧急联系人9','是','',9,0),(140,'2026-03-17 01:47:58','用户账号10','e10adc3949ba59abbe56e057f20f883e','file/yonghuTouxiang10.jpg','用户姓名10','男','198198811110','年龄10','紧急联系人10','是','',10,0);
/*!40000 ALTER TABLE `yonghu` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-04-02 11:42:45
