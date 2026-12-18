from fastapi import  APIRouter, Depends
from sqlalchemy.orm import Session

from apps.database import get_db
from apps.schemas.auth import LoginRequest,ChangePasswordRequest
from apps.core.security import (
    authenticate_admin, authenticate_reader,
    create_access_token, get_current_user
)
from apps.core.response import success,fail
from apps.core.exceptions import BusinessException
from apps.models.admin import Admin
from apps.models.reader import Reader

router = APIRouter(prefix="/auth", tags=["认证管理"])

@router.post("/login", summary="用户登陆")
def login(req: LoginRequest, db: Session = Depends(get_db)):
    """
    用户登录接口
    支持管理员(admin)和读者(reader)两种角色登录
    """
    if req.role == "admin":
        user = authenticate_admin(db, req.username, req.password)
        if not user:
            return fail("用户名或密码错误")
        token = create_access_token({
            "user_id": user.id,
            "username": user.username,
            "role": "admin"
        })
        return success({
            "token": token,
            "role": "admin",
            "user_id": user.id,
            "username": user.username,
            "real_name": user.real_name,
        }, "登录成功")
    elif req.role == "reader":
        user = authenticate_reader(db, req.username, req.password)
        if not user:
            return fail("用户名或密码错误")
        token = create_access_token({
            "user_id": user.id,
            "username": user.username,
            "role": "reader",
        })
        return success({
            "token": token,
            "role": "reader",
            "user_id": user.id,
            "username": user.username,
            "real_name": user.real_name,
        }, "登录成功")

    return fail("无效的角色类型")


@router.get("/profile", summary="获取用户信息")
def get_profile(current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """获取当前登录用户的个人信息"""
    role = current_user["role"]
    user_id = current_user["user_id"]

    if role == "admin":
        user = db.query(Admin).filter(Admin.id == user_id).first()
        if not user:
            raise BusinessException("用户不存在")
        return success({
            "id": user.id,
            "username": user.username,
            "real_name": user.real_name,
            "phone": user.phone,
            "role": "admin",
        })
    user = db.query(Reader).filter(Reader.id == user_id).first()
    if not user:
        raise BusinessException("用户不存在")
    return success({
        "id": user.id,
        "username": user.username,
        "real_name": user.real_name,
        "card_no": user.card_no,
        "gender": user.gender,
        "phone": user.phone,
        "email": user.email,
        "max_borrow": user.max_borrow,
        "role": "reader",
    })

@router.post("/change-password", summary="修改密码")
def change_passwd(req:ChangePasswordRequest, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    修改当前登录用户的密码
    """
    role = current_user["role"]
    user_id = current_user["user_id"]
    if role == "admin":
        user = db.query(Admin).filter(Admin.id == user_id).first()
    else:
        user = db.query(Reader).filter(Reader.id == user_id).first()
    if not user:
        raise BusinessException("用户不存在")
    if user.password != req.old_password:
        return fail("原密码错误")
    user.password = req.new_password
    db.commit()
    return success(msg="密码修改成功")
