"""
工具函数模块
"""
from datetime import datetime


def format_datetime(dt) -> str:
    """
    格式化日期时间为 yyyy-MM-dd HH:mm:ss
    :param dt: datetime 对象
    :return: 格式化字符串
    """
    if dt is None:
        return None
    if isinstance(dt, str):
        return dt
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def format_date(dt) -> str:
    """
    格式化日期为 yyyy-MM-dd
    :param dt: datetime 对象
    :return: 格式化字符串
    """
    if dt is None:
        return None
    if isinstance(dt, str):
        return dt[:10]
    return dt.strftime("%Y-%m-%d")


BORROW_STATUS_MAP = {
    1: "借出",
    2: "已还",
    3: "超期",
}

GENDER_MAP = {
    1: "男",
    2: "女",
}
