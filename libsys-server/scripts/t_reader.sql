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

 Date: 16/12/2026 17:10:38
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for t_reader
-- ----------------------------
DROP TABLE IF EXISTS `t_reader`;
CREATE TABLE `t_reader` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '主键ID',
  `username` varchar(50) NOT NULL COMMENT '登录用户名',
  `password` varchar(100) NOT NULL COMMENT '登录密码(明文)',
  `card_no` varchar(30) NOT NULL COMMENT '借书证号',
  `real_name` varchar(50) NOT NULL COMMENT '真实姓名',
  `gender` tinyint DEFAULT '1' COMMENT '性别: 1-男 2-女',
  `phone` varchar(20) DEFAULT NULL COMMENT '联系电话',
  `email` varchar(100) DEFAULT NULL COMMENT '电子邮箱',
  `max_borrow` int DEFAULT '5' COMMENT '最大可借数量',
  `status` tinyint DEFAULT '1' COMMENT '状态: 1-正常 0-禁用',
  `create_time` datetime DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_username` (`username`),
  UNIQUE KEY `uk_card_no` (`card_no`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='读者表';

-- ----------------------------
-- Records of t_reader
-- ----------------------------
BEGIN;
INSERT INTO `t_reader` (`id`, `username`, `password`, `card_no`, `real_name`, `gender`, `phone`, `email`, `max_borrow`, `status`, `create_time`) VALUES (1, 'reader01', '123456', 'R20260001', '张三', 1, '13800000011', 'zhangsan@example.com', 5, 1, '2026-01-05 10:00:00');
INSERT INTO `t_reader` (`id`, `username`, `password`, `card_no`, `real_name`, `gender`, `phone`, `email`, `max_borrow`, `status`, `create_time`) VALUES (2, 'reader02', '123456', 'R20260002', '李四', 2, '13800000012', 'lisi@example.com', 5, 1, '2026-01-06 10:00:00');
INSERT INTO `t_reader` (`id`, `username`, `password`, `card_no`, `real_name`, `gender`, `phone`, `email`, `max_borrow`, `status`, `create_time`) VALUES (3, 'reader03', '123456', 'R20260003', '王五', 1, '13800000013', 'wangwu@example.com', 3, 1, '2026-01-07 10:00:00');
INSERT INTO `t_reader` (`id`, `username`, `password`, `card_no`, `real_name`, `gender`, `phone`, `email`, `max_borrow`, `status`, `create_time`) VALUES (4, 'reader04', '123456', 'R20260004', '赵六', 2, '13800000014', 'zhaoliu@example.com', 5, 1, '2026-01-08 10:00:00');
INSERT INTO `t_reader` (`id`, `username`, `password`, `card_no`, `real_name`, `gender`, `phone`, `email`, `max_borrow`, `status`, `create_time`) VALUES (5, 'reader05', '123456', 'R20260005', '陈七', 1, '13800000015', 'chenqi@example.com', 5, 1, '2026-01-09 10:00:00');
COMMIT;

SET FOREIGN_KEY_CHECKS = 1;
