"""
读者 Pydantic 模式
"""
from typing import Optional
from pydantic import BaseModel,Field

class ReaderCreate(BaseModel):
    """创建读者请求模型"""
    username: str = Field(..., max_length=50, description="登录用户名")
    password: str = Field("123456", description="登录密码")
    card_no: str = Field(..., max_length=30, description="借书证号")
    real_name: str = Field(..., max_length=50, description="真实姓名")
    gender: int = Field(1, description="性别: 1-男 2-女")
    phone: Optional[str] = Field(None, description="联系电话")
    email: Optional[str] = Field(None, description="电子邮箱")
    max_borrow: int = Field(5, ge=1, description="最大可借数量")
    status: int = Field(1, description="状态")


class ReaderUpdate(BaseModel):
    """更新读者请求模型"""
    card_no: Optional[str] = None
    real_name: Optional[str] = None
    gender: Optional[int] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    max_borrow: Optional[int] = None
    status: Optional[int] = None
    password: Optional[str] = None

class ReaderOut(BaseModel):
    """读者输出模型"""

    id: int
    username: str
    card_no: str
    real_name: str
    gender: int
    phone: Optional[str] = None
    email: Optional[str] = None
    max_borrow: int
    status: int
    create_time: Optional[str] = None

    class Config:
        from_attributes = True

