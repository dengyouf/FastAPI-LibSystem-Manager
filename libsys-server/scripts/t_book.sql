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

 Date: 15/12/2026 15:06:14
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for t_book
-- ----------------------------
DROP TABLE IF EXISTS `t_book`;
CREATE TABLE `t_book` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '主键ID',
  `isbn` varchar(30) DEFAULT NULL COMMENT 'ISBN编号',
  `title` varchar(200) NOT NULL COMMENT '书名',
  `author` varchar(100) DEFAULT NULL COMMENT '作者',
  `publisher` varchar(100) DEFAULT NULL COMMENT '出版社',
  `category_id` int DEFAULT NULL COMMENT '分类ID',
  `price` decimal(10,2) DEFAULT '0.00' COMMENT '定价',
  `total_count` int DEFAULT '1' COMMENT '馆藏总量',
  `stock_count` int DEFAULT '1' COMMENT '当前库存',
  `location` varchar(100) DEFAULT NULL COMMENT '馆藏位置',
  `cover` varchar(255) DEFAULT NULL COMMENT '封面图片路径',
  `description` text COMMENT '图书简介',
  `create_time` datetime DEFAULT CURRENT_TIMESTAMP COMMENT '入库时间',
  PRIMARY KEY (`id`),
  KEY `idx_category_id` (`category_id`),
  KEY `idx_title` (`title`)
) ENGINE=InnoDB AUTO_INCREMENT=26 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='图书表';

-- ----------------------------
-- Records of t_book
-- ----------------------------
BEGIN;
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (1, '9787111544937', 'Python编程：从入门到实践', 'Eric Matthes', '人民邮电出版社', 1, 89.00, 10, 8, 'A区-1架-01', '/uploads/2026/06/16f6183f58d74508a6d2b4aef08ee196.jpg', 'Python入门经典教材，适合零基础学习', '2026-01-10 09:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (2, '9787115428028', '流畅的Python', 'Luciano Ramalho', '人民邮电出版社', 1, 139.00, 5, 4, 'A区-1架-02', '/uploads/2026/06/2326d32c76244ff1a78a243b328a119d.jpg', '深入理解Python语言特性', '2026-01-10 09:30:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (3, '9787111213826', '算法导论', 'Thomas H. Cormen', '机械工业出版社', 1, 128.00, 8, 6, 'A区-1架-03', '/uploads/2026/06/deab9db0fd1240aeb13be5bfd8464edb.jpg', '计算机算法经典教材', '2026-01-10 10:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (4, '9787115420268', '深入理解计算机系统', 'Randal E. Bryant', '机械工业出版社', 1, 139.00, 6, 5, 'A区-1架-04', '/uploads/2026/06/7e7a3430b058447198eca7b63b71a6b7.jpg', '从程序员视角理解计算机系统', '2026-01-11 09:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (5, '9787115351531', 'JavaScript高级程序设计', 'Nicholas C. Zakas', '人民邮电出版社', 1, 99.00, 7, 7, 'A区-1架-05', '/uploads/2026/06/03cff978c9e248db9fa35adfc18bb809.jpg', '前端开发必读经典', '2026-01-11 10:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (6, '9787115545387', 'Vue.js设计与实现', '霍春阳', '人民邮电出版社', 1, 109.00, 5, 4, 'A区-1架-06', '/uploads/2026/06/d8f2d906b17e4ae68d54077e22528323.jpg', '深入Vue3框架原理', '2026-01-12 09:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (7, '9787111634357', 'FastAPI Web开发', 'Sebastián Ramírez', '机械工业出版社', 1, 79.00, 4, 3, 'A区-1架-07', '/uploads/2026/06/ead4b42b103b421ba852324384ee7939.jpg', '现代Python Web框架实战', '2026-01-12 10:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (8, '9787020002207', '红楼梦', '曹雪芹', '人民文学出版社', 2, 59.80, 15, 12, 'B区-2架-01', '/uploads/2026/06/6c059b959f454dc7a690d17e904329ab.jpg', '中国古典文学四大名著之一', '2026-01-13 09:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (9, '9787020008735', '三国演义', '罗贯中', '人民文学出版社', 2, 49.80, 12, 10, 'B区-2架-02', '/uploads/2026/06/aa26e18fc76b481789e04e0e050462b8.jpg', '中国古典文学四大名著之一', '2026-01-13 09:30:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (10, '9787020008742', '西游记', '吴承恩', '人民文学出版社', 2, 49.80, 12, 11, 'B区-2架-03', '/uploads/2026/06/b68fc8ba4c2a4799ab8f01ca6d18a8e1.jpg', '中国古典文学四大名著之一', '2026-01-13 10:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (11, '9787020008728', '水浒传', '施耐庵', '人民文学出版社', 2, 49.80, 10, 9, 'B区-2架-04', '/uploads/2026/06/3fd2c858333a42b28275e68090446998.jpg', '中国古典文学四大名著之一', '2026-01-14 09:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (12, '9787020123264', '活着', '余华', '作家出版社', 2, 35.00, 8, 6, 'B区-2架-05', '/uploads/2026/06/682c963ed32848f79f70c66eb096e575.jpg', '当代文学经典之作', '2026-01-14 10:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (13, '9787508647357', '人类简史', 'Yuval Noah Harari', '中信出版社', 3, 68.00, 10, 8, 'C区-3架-01', '/uploads/2026/06/c161cd6895b74063a0542f0f02ad73fb.jpg', '从认知革命到科学革命的人类历史', '2026-01-15 09:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (14, '9787508655444', '未来简史', 'Yuval Noah Harari', '中信出版社', 3, 68.00, 8, 7, 'C区-3架-02', '/uploads/2026/06/09ab1d03dabb433ea25849aeed60779b.jpg', '探讨人类未来的走向', '2026-01-15 09:30:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (15, '9787508647364', '今日简史', 'Yuval Noah Harari', '中信出版社', 3, 68.00, 6, 5, 'C区-3架-03', '/uploads/2026/06/f8c17e6634a246758387b0b6f9691dac.jpg', '当下最紧迫的议题', '2026-01-15 10:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (16, '9787508695914', '原则', 'Ray Dalio', '中信出版社', 4, 98.00, 6, 5, 'D区-4架-01', '/uploads/2026/06/251f760454fc4c9b962f939a45afbe67.jpg', '桥水基金创始人的生活和工作原则', '2026-01-16 09:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (17, '9787508684031', '穷查理宝典', 'Peter Kaufman', '中信出版社', 4, 88.00, 5, 4, 'D区-4架-02', '/uploads/2026/06/a4ef14da9b8f40efa69585031e82b963.jpg', '查理·芒格的智慧箴言录', '2026-01-16 09:30:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (18, '9787115351531', '经济学原理', 'N. Gregory Mankiw', '北京大学出版社', 4, 98.00, 8, 7, 'D区-4架-03', '/uploads/2026/06/08991fd1f2c24f118d89d2158fc02160.jpg', '经济学入门经典教材', '2026-01-16 10:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (19, '9787115351531', '时间简史', 'Stephen Hawking', '湖南科学技术出版社', 5, 45.00, 10, 9, 'E区-5架-01', '/uploads/2026/06/db1739830a964254a57bc9b81d73443a.jpg', '探索宇宙起源与本质', '2026-01-17 09:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (20, '9787115351531', '物种起源', 'Charles Darwin', '商务印书馆', 5, 38.00, 6, 5, 'E区-5架-02', '/uploads/2026/06/3dd605ffab714e84b7bbb65c8a77cdfd.jpg', '进化论奠基之作', '2026-01-17 09:30:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (21, '9787115351531', '设计中的设计', '原研哉', '广西师范大学出版社', 6, 48.00, 5, 4, 'F区-6架-01', '/uploads/2026/06/020659b213934afc8ce09dd52cf3eb61.jpg', '日本设计大师的设计哲学', '2026-01-18 09:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (23, '9787115351531', '被讨厌的勇气', '岸见一郎', '机械工业出版社', 7, 39.80, 10, 8, 'G区-7架-02', '/uploads/2026/06/7cbef44fd9a84871ae60bf8a62609e44.jpg', '阿德勒心理学通俗解读', '2026-01-19 09:00:00');
INSERT INTO `t_book` (`id`, `isbn`, `title`, `author`, `publisher`, `category_id`, `price`, `total_count`, `stock_count`, `location`, `cover`, `description`, `create_time`) VALUES (24, '9787115351531', '考研英语词汇', '朱伟', '群言出版社', 8, 49.80, 15, 11, 'H区-8架-01', '/uploads/2026/06/dded311840a44583a244f73118541680.jpg', '考研英语核心词汇', '2026-01-19 10:00:00');
COMMIT;

SET FOREIGN_KEY_CHECKS = 1;
