"""
借阅 Pydantic 模式
"""
from typing import Optional
from decimal import Decimal
from pydantic import BaseModel, Field

class BorrowCreate(BaseModel):
    """借书请求模型"""
    reader_id: int = Field(..., description="读者ID")
    book_id: int = Field(..., description="图书ID")


class ReaderBorrowCreate(BaseModel):
    """读者自助借书请求模型"""
    book_id: int = Field(..., description="图书ID")

class BorrowOut(BaseModel):
    """借阅记录输出模型"""

    id: int
    reader_id: int
    reader_name: Optional[str] = None
    card_no: Optional[str] = None
    book_id: int
    book_title: Optional[str] = None
    borrow_time: Optional[str] = None
    due_time: Optional[str] = None
    return_time: Optional[str] = None
    renew_count: int = 0
    fine: Optional[Decimal] = None
    status: int
    status_text: Optional[str] = None
    class Config:
        from_attributes = True

