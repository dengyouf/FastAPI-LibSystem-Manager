"""
全局异常处理模块
"""
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from apps.core.logging import logger


class BusinessException(Exception):
    """业务异常类，用于抛出可预期的业务错误"""

    def __init__(self, msg: str = "业务异常", code: int = 400):
        self.msg = msg
        self.code = code


async def business_exception_handler(request: Request, exc: BusinessException):
    """处理业务异常，返回统一格式错误响应"""
    logger.error("处理业务异常，返回统一格式错误响应")
    return JSONResponse(
        status_code=200,
        content={"code": exc.code, "msg": exc.msg, "data": None},
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """处理请求参数校验异常"""

    logger.error("处理请求参数校验异常")
    errors = exc.errors()
    msg = errors[0].get("msg", "参数校验失败") if errors else "参数校验失败"
    return JSONResponse(
        status_code=200,
        content={"code": 422, "msg": msg, "data": None},
    )


async def global_exception_handler(request: Request, exc: Exception):
    """处理未捕获的全局异常"""
    logger.error("处理未捕获的全局异常")
    return JSONResponse(
        status_code=200,
        content={"code": 500, "msg": f"服务器内部错误: {str(exc)}", "data": None},
    )
