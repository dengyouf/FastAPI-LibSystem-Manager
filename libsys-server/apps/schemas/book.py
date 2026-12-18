from typing import Optional
from decimal import Decimal
from pydantic import BaseModel, Field

class BookCreate(BaseModel):
    """创建图书请求模型"""
    isbn: Optional[str] = Field(None, description="ISBN编号")
    title: str = Field(..., max_length=200, description="书名")
    author: Optional[str] = Field(None, description="作者")
    publisher: Optional[str] = Field(None, description="出版社")
    category_id: Optional[int] = Field(None, description="分类ID")
    price: Optional[Decimal] = Field(0, description="定价")
    total_count: int = Field(1, ge=1, description="馆藏总量")
    stock_count: Optional[int] = Field(None, description="当前库存")
    location: Optional[str] = Field(None, description="馆藏位置")
    cover: Optional[str] = Field(None, description="封面路径")
    description: Optional[str] = Field(None, description="图书简介")

class BookUpdate(BaseModel):
    """更新图书请求模型"""
    isbn: Optional[str] = None
    title: Optional[str] = None
    author: Optional[str] = None
    publisher: Optional[str] = None
    category_id: Optional[int] = None
    price: Optional[Decimal] = None
    total_count: Optional[int] = None
    stock_count: Optional[int] = None
    location: Optional[str] = None
    cover: Optional[str] = None
    description: Optional[str] = None

class BookOut(BaseModel):
    """图书输出模型"""
    id: int
    isbn: Optional[str] = None
    title: str
    author: Optional[str] = None
    publisher: Optional[str] = None
    category_id: Optional[int] = None
    category_name: Optional[str] = None
    price: Optional[Decimal] = None
    total_count: int
    stock_count: int
    location: Optional[str] = None
    cover: Optional[str] = None
    description: Optional[str] = None
    create_time: Optional[str] = None

    class Config:
        from_attributes = True