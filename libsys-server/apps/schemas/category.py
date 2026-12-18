from typing import Optional
from pydantic import BaseModel,Field

class CategoryCreate(BaseModel):
    """创建分类请求模型"""
    name: str = Field(..., max_length=50)
    sort: int = Field(0, ge=0, le=100)
    remark: Optional[str] = Field(None, max_length=200)

class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=50)
    sort: Optional[int] = Field(None, ge=0, le=100)
    remark: Optional[str] = Field(None, max_length=200)

class CategoryOut(BaseModel):
    id: int
    name: str
    sort: int
    remark: Optional[str] = None

    class Config:
        from_attributes = True
