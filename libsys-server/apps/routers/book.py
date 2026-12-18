import logging

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.testing.pickleable import User

from apps.database import get_db
from apps.models.book import Book
from apps.schemas.book import BookCreate, BookUpdate, BookOut

from apps.core.security import get_current_user,require_admin
from apps.core.response import success, fail, page_result
from apps.core.exceptions import BusinessException

from apps.utils import format_datetime

from apps.core.logging import logger


router = APIRouter(prefix='/book', tags=["图书管理"])

def book_to_dict(book: Book) -> dict:
    """将图书 ORM 对象转换为字典"""
    return {
        "id": book.id,
        "isbn": book.isbn,
        "title": book.title,
        "author": book.author,
        "publisher": book.publisher,
        "category_id": book.category_id,
        "category_name": book.category.name if book.category else None,
        "price": float(book.price) if book.price else 0,
        "total_count": book.total_count,
        "stock_count": book.stock_count,
        "location": book.location,
        "cover": book.cover,
        "description": book.description,
        "create_time": format_datetime(book.create_time),
    }

@router.post("/add", summary="新增图书")
def add_book(req: BookCreate, db: Session = Depends(get_db), current_user: dict = Depends(require_admin)):
    """新增图书（管理员）"""
    stock = req.stock_count  if req.stock_count is not None else req.total_count
    logging.Logger.info(req)
    book = Book(
        isbn=req.isbn,
        title=req.title,
        author=req.author,
        publisher=req.publisher,
        category_id=req.category_id,
        price=req.price,
        total_count=req.total_count,
        stock_count=stock,
        location=req.location,
        cover=req.cover,
        description=req.description,
    )
    db.add(book)
    db.commit()
    return success(msg="添加成功", data=book_to_dict(book))

@router.put("/update/{book_id}", summary="修改图书")
def update_book(book_id: int, req: BookUpdate, db: Session = Depends(get_db), current_user: dict = Depends(require_admin)):
    """修改图书信息（管理员）"""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise BusinessException("图书不存在")
    update_data = req.model_dump(exclude_unset=True)
    logger.info(update_data)
    for key, value in update_data.items():
        setattr(book, key, value)
    db.commit()
    return success(msg="修改成功")


@router.delete("/delete/{book_id}", summary="删除图书")
def delete_book(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_admin),
):
    """删除图书（管理员）"""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise BusinessException("图书不存在")
    db.delete(book)
    db.commit()
    return success(msg="删除成功")

@router.get("/detail/{book_id}", summary="图书详情")
def book_detail(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """获取图书详细信息"""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise BusinessException("图书不存在")
    return success(book_to_dict(book))

@router.get("/list", summary="图书列表")
def list_books(
    page: int = 1,
    page_size: int = 4,
    keyword: str = "",
    category_id: int = 0, #表示不分类
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """分页查询图书列表，支持关键字和分类筛选"""
    query = db.query(Book)

    if keyword:
        query = query.filter(
            (Book.title.like(f"%{keyword}%")) |
            (Book.author.like(f"%{keyword}%")) |
            (Book.isbn.like(f"%{keyword}%"))
        )
    if category_id:
        query = query.filter(Book.category_id == category_id)
    total = query.count()
    items = query.order_by(Book.id.desc()).offset((page - 1) * page_size).limit(page_size).all()

    return page_result([book_to_dict(b) for b in items], total, page, page_size)

