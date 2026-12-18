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

 Date: 17/12/2026 11:45:01
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for t_borrow
-- ----------------------------
DROP TABLE IF EXISTS `t_borrow`;
CREATE TABLE `t_borrow` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '主键ID',
  `reader_id` int NOT NULL COMMENT '读者ID',
  `book_id` int NOT NULL COMMENT '图书ID',
  `borrow_time` datetime NOT NULL COMMENT '借阅时间',
  `due_time` datetime NOT NULL COMMENT '应还时间',
  `return_time` datetime DEFAULT NULL COMMENT '实际归还时间',
  `renew_count` int DEFAULT '0' COMMENT '续借次数',
  `fine` decimal(10,2) DEFAULT '0.00' COMMENT '超期罚款金额',
  `status` tinyint DEFAULT '1' COMMENT '状态: 1-借出 2-已还 3-超期',
  PRIMARY KEY (`id`),
  KEY `idx_reader_id` (`reader_id`),
  KEY `idx_book_id` (`book_id`),
  KEY `idx_status` (`status`)
) ENGINE=InnoDB AUTO_INCREMENT=28 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='借阅记录表';

-- ----------------------------
-- Records of t_borrow
-- ----------------------------
BEGIN;
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (1, 1, 1, '2026-02-01 10:00:00', '2026-03-03 10:00:00', '2026-03-01 14:30:00', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (2, 1, 8, '2026-02-05 11:00:00', '2026-03-07 11:00:00', '2026-03-05 16:00:00', 1, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (3, 2, 3, '2026-02-10 09:00:00', '2026-03-12 09:00:00', '2026-03-10 10:00:00', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (4, 2, 12, '2026-02-15 14:00:00', '2026-03-17 14:00:00', '2026-03-20 09:00:00', 0, 1.50, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (5, 3, 13, '2026-03-01 10:00:00', '2026-04-01 10:00:00', '2026-03-28 15:00:00', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (6, 1, 2, '2026-05-01 10:00:00', '2026-06-01 10:00:00', NULL, 0, 8.00, 3);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (7, 1, 6, '2026-05-05 11:00:00', '2026-06-05 11:00:00', NULL, 1, 6.00, 3);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (8, 2, 7, '2026-05-10 09:00:00', '2026-06-10 09:00:00', NULL, 0, 3.50, 3);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (9, 4, 9, '2026-05-15 14:00:00', '2026-06-15 14:00:00', NULL, 0, 0.50, 3);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (10, 5, 16, '2026-05-20 10:00:00', '2026-06-20 10:00:00', NULL, 0, 88.50, 3);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (11, 3, 4, '2026-04-01 10:00:00', '2026-05-01 10:00:00', NULL, 0, 8.50, 3);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (12, 4, 11, '2026-04-10 09:00:00', '2026-05-10 09:00:00', NULL, 1, 12.00, 3);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (13, 1, 3, '2026-01-15 10:00:00', '2026-02-15 10:00:00', '2026-02-10 14:00:00', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (14, 2, 1, '2026-01-20 11:00:00', '2026-02-20 11:00:00', '2026-02-18 16:00:00', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (15, 3, 8, '2026-02-01 09:00:00', '2026-03-03 09:00:00', '2026-03-01 10:00:00', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (16, 4, 13, '2026-03-05 14:00:00', '2026-04-05 14:00:00', '2026-04-03 09:00:00', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (17, 5, 22, '2026-03-10 10:00:00', '2026-04-10 10:00:00', '2026-04-08 15:00:00', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (18, 1, 13, '2026-03-15 11:00:00', '2026-04-15 11:00:00', '2026-04-12 16:00:00', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (19, 2, 16, '2026-04-01 09:00:00', '2026-05-01 09:00:00', '2026-04-28 10:00:00', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (20, 1, 24, '2026-06-17 12:13:51', '2026-08-01 12:13:51', NULL, 1, 67.50, 3);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (21, 1, 23, '2026-06-17 12:14:29', '2026-07-17 12:14:29', '2026-06-17 12:16:34', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (22, 1, 7, '2026-06-17 12:14:35', '2026-07-17 12:14:35', '2026-06-17 12:16:20', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (23, 1, 24, '2026-06-18 09:35:22', '2026-07-18 09:35:22', '2026-06-18 09:36:51', 0, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (24, 1, 24, '2026-06-18 09:36:30', '2026-07-18 09:36:30', '2026-12-16 17:18:46', 0, 75.50, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (25, 1, 9, '2026-12-16 17:19:31', '2027-02-14 17:19:31', '2026-12-17 09:17:00', 2, 0.00, 2);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (26, 1, 18, '2026-12-17 09:15:40', '2027-01-16 09:15:40', NULL, 0, 0.00, 1);
INSERT INTO `t_borrow` (`id`, `reader_id`, `book_id`, `borrow_time`, `due_time`, `return_time`, `renew_count`, `fine`, `status`) VALUES (27, 1, 8, '2026-12-17 09:17:04', '2027-01-16 09:17:04', NULL, 0, 0.00, 1);
COMMIT;

SET FOREIGN_KEY_CHECKS = 1;
