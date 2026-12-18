/*
 Navicat Premium Dump SQL

 Source Server         : 172.16.162.250
 Source Server Type    : MySQL
 Source Server Version : 80032 (8.0.32)
 Source Host           : 172.16.162.250:3306
 Source Schema         : db_library

 Target Server Type    : MySQL
 Target Server Version : 80032 (8.0.32)
 File Encoding         : 65001

 Date: 15/12/2026 10:16:42
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for t_category
-- ----------------------------
DROP TABLE IF EXISTS `t_category`;
CREATE TABLE `t_category` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '主键ID',
  `name` varchar(50) NOT NULL COMMENT '分类名称',
  `sort` int DEFAULT '0' COMMENT '排序号',
  `remark` varchar(200) DEFAULT NULL COMMENT '备注说明',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='图书分类表';

-- ----------------------------
-- Records of t_category
-- ----------------------------
BEGIN;
INSERT INTO `t_category` (`id`, `name`, `sort`, `remark`) VALUES (1, '计算机科学', 1, '编程、算法、人工智能等');
INSERT INTO `t_category` (`id`, `name`, `sort`, `remark`) VALUES (2, '文学小说', 2, '中外文学经典与当代小说');
INSERT INTO `t_category` (`id`, `name`, `sort`, `remark`) VALUES (3, '历史传记', 3, '历史事件与人物传记');
INSERT INTO `t_category` (`id`, `name`, `sort`, `remark`) VALUES (4, '经济管理', 4, '经济学、管理学、金融');
INSERT INTO `t_category` (`id`, `name`, `sort`, `remark`) VALUES (5, '自然科学', 5, '物理、化学、生物等');
INSERT INTO `t_category` (`id`, `name`, `sort`, `remark`) VALUES (6, '艺术设计', 6, '美术、设计、摄影');
INSERT INTO `t_category` (`id`, `name`, `sort`, `remark`) VALUES (7, '哲学心理', 7, '哲学思想与心理学');
INSERT INTO `t_category` (`id`, `name`, `sort`, `remark`) VALUES (8, '教育考试', 8, '教材与考试辅导');
COMMIT;

SET FOREIGN_KEY_CHECKS = 1;
