import asyncio
import os

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.exceptions import RequestValidationError

from apps.config import settings
from apps.core.exceptions import BusinessException, business_exception_handler, validation_exception_handler,global_exception_handler
from apps.routers import auth, category, book, upload, reader, borrow, dashboard

from apps.database import Base, engine
from apps.core.logging import logger
from contextlib import asynccontextmanager

# 初始化数据库
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动阶段：初始化数据库
    logger.info("===== 应用启动，初始化数据库 =====")
    try:
        await asyncio.to_thread(Base.metadata.create_all, bind=engine)
        logger.info("数据表校验/创建完成")
    except Exception as e:
        logger.error(f"数据库初始化失败：{e}")
        raise

    yield  # 这里是应用运行阶段

    # 关闭阶段
    logger.info("===== 应用关闭，释放资源 =====")
    engine.dispose()
# 创建 FastAPI 应用实例
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="基于 FastAPI 的图书馆管理系统后端 API",
    version="1.0.0",
    lifespan=lifespan
)

# 配置 CORS 跨域
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# 注册全局异常处理器
app.add_exception_handler(BusinessException, business_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)

# 确保上传目录存在并挂载静态文件服务
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
app.mount(settings.UPLOAD_URL_PREFIX, StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

# 注册路由
app.include_router(auth.router, prefix=settings.API_PREFIX)
app.include_router(category.router, prefix=settings.API_PREFIX)
app.include_router(book.router, prefix=settings.API_PREFIX)

app.include_router(upload.router, prefix=settings.API_PREFIX)

app.include_router(reader.router, prefix=settings.API_PREFIX)

app.include_router(borrow.router, prefix=settings.API_PREFIX)

app.include_router(dashboard.router, prefix=settings.API_PREFIX)
@app.get("/", summary="健康检查")
def root():
    """服务健康检查接口"""
    return {"code": 200, "msg": f"{settings.PROJECT_NAME} 后端服务运行中", "data": None}
