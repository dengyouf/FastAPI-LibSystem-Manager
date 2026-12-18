import sys
from loguru import logger

logger.remove()  # 移除默认的日志处理器
logger.add(
  # 输出到控制台
  sys.stdout,
  # 日志级别为INFO及以上
  level="INFO",
  # 日志输出格式 时间 | 日志级别 | 模块名:行号-日志信息
  format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
)
logger.add(
    "logs/app_{time:YYYY-MM-DD}.log",  # 日志文件路径
    rotation="00:00",  # 每天00：00轮转日志文件
    retention="7 days",  # 保留最近7天的日志文件
    level="INFO",  # 日志级别为INFO及以上
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",  # 日志输出格式
    enqueue=True,  # 启用异步日志
    backtrace=True,  # 启用堆栈追踪
    diagnose=True,  # 启用诊断信息
    encoding="utf-8",
)

if __name__ == "__main__":
    logger.info("日志配置已完成")