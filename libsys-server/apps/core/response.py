"""
统一响应格式模块
所有 API 接口返回统一结构的 JSON 数据
"""
from typing import Any, Optional


def success(data: Any = None, msg: str = "操作成功") -> dict:
    """
    成功响应
    :param data: 返回的数据
    :param msg: 提示信息
    :return: 统一格式的响应字典
    """
    return {"code": 200, "msg": msg, "data": data}


def fail(msg: str = "操作失败", code: int = 400, data: Any = None) -> dict:
    """
    失败响应
    :param msg: 错误提示信息
    :param code: 错误码
    :param data: 附加数据
    :return: 统一格式的响应字典
    """
    return {"code": code, "msg": msg, "data": data}


def page_result(items: list, total: int, page: int, page_size: int) -> dict:
    """
    分页结果响应
    :param items: 当前页数据列表
    :param total: 总记录数
    :param page: 当前页码
    :param page_size: 每页条数
    :return: 分页格式的响应字典
    """
    return success({
        "list": items,
        "total": total,
        "page": page,
        "page_size": page_size,
    })
