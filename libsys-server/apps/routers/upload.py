import logging
import os
import uuid
from datetime import datetime
from fastapi import APIRouter, Depends, UploadFile, File

from apps.config import settings
from apps.core.security import get_current_user
from apps.core.response import success, fail

router = APIRouter(prefix="/upload", tags=["文件上传"])

@router.post("/file", summary="上传文件")
async def upload_file(
        file: UploadFile = File(...),
        current_user: dict = Depends(get_current_user),
):

    """
    上传文件（图书封面等）
    文件保存到 /uploads/年/月/ 目录下
    """
    if not file.filename:
        return fail("请选择文件")

    # 允许的图片格式
    allowed_ext = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"}
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in allowed_ext:
            return fail("仅支持 jpg/png/gif/webp/bmp 格式的图片")
            # 按年月分目录存储
    now = datetime.now()
    sub_dir = os.path.join(settings.UPLOAD_DIR, str(now.year), f"{now.month:02d}")
    os.makedirs(sub_dir, exist_ok=True)
    # 生成唯一文件名
    new_filename = f"{uuid.uuid4().hex}{ext}"
    file_path = os.path.join(sub_dir, new_filename)

    # 写入文件
    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)

    # 返回可访问的 URL 路径
    url_path = f"{settings.UPLOAD_URL_PREFIX}/{now.year}/{now.month:02d}/{new_filename}"
    from apps.core.logging import logger
    logger.info(url_path)
    return success({"url": url_path, "filename": new_filename}, "上传成功")


