from datetime import datetime,timedelta
from typing import Optional

from fastapi import Depends,Header
from jose import jwt,JWTError
from sqlalchemy.orm import Session
from sqlalchemy.testing.pickleable import User

from apps.config import settings
from apps.database import get_db

from apps.models.admin import Admin
from apps.models.reader import Reader
from apps.core.exceptions import BusinessException
from apps.core.logging import logger


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    playload = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    playload.update({"exp": expire})
    return jwt.encode(playload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def decode_access_token(token:str)-> dict:
    try:
        playload = jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
        return playload
    except JWTError as e:
        logger.error(e)
        raise BusinessException("Token无效或已过期", 401)

def get_current_user(authorization: Optional[str] = Header(None), db: Session = Depends(get_db)):
    logger.info(authorization)
    if not authorization or not authorization.startswith("Bearer "):
        raise BusinessException("用户未登录或Token缺失", 401)
    token = authorization.replace("Bearer ", "")
    payload = decode_access_token(token)
    user_id = payload.get("user_id")
    role = payload.get("role")

    if not user_id or not role:
        raise BusinessException("Token信息不完整", 401)
    return {"user_id": user_id, "role": role, "username": payload.get("username")}


def require_admin(current_user: dict = Depends(get_current_user)):
    """
    要求管理员角色的依赖
    :param current_user: 当前登录用户
    """
    if current_user["role"] != "admin":
        raise BusinessException("需要管理员权限", 403)
    return current_user


def require_reader(current_user: dict = Depends(get_current_user)):
    """
    要求读者角色的依赖
    :param current_user: 当前登录用户
    """
    if current_user["role"] != "reader":
        raise BusinessException("需要读者权限", 403)
    return current_user

def authenticate_admin(db: Session, username: str, password: str) -> Optional[Admin]:
    """
    管理员登录认证（明文密码比对）
    :param db: 数据库 Session
    :param username: 用户名
    :param password: 密码
    :return: 管理员对象或 None
    """
    admin = db.query(Admin).filter(Admin.username == username, Admin.status == 1).first()
    if admin and admin.password == password:
        return admin
    return None

def authenticate_reader(db: Session, username: str, password: str) -> Optional[Reader]:
    """
    读者登录认证（明文密码比对）
    :param db: 数据库 Session
    :param username: 用户名
    :param password: 密码
    :return: 读者对象或 None
    """
    reader = db.query(Reader).filter(Reader.username == username, Reader.status == 1).first()
    if reader and reader.password == password:
        return reader
    return None



