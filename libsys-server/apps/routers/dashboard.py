from datetime import datetime, timedelta

from fastapi import  APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from sqlalchemy.testing.pickleable import User

from apps.database import get_db
from apps.models.book import Book
from apps.models.reader import  Reader
from apps.models.borrow import Borrow
from apps.models.category import Category
from apps.core.security import require_admin
from apps.core.response import  success

from dateutil.relativedelta import relativedelta

router = APIRouter(prefix="/dashboard", tags=["数据统计"])

@router.get("/stats", summary="统计概览")
def dashboard_stats( db: Session = Depends(get_db), current_user: dict = Depends(require_admin)):
    """
    获取首页统计卡片数据
    包含：图书总数、读者总数、在借数量、超期数量
    """
    book_count = db.query(Book).count()
    reader_count = db.query(Reader).filter(Reader.status == 1).count()
    borrowing_count = db.query(Borrow).filter(Borrow.status.in_([1, 3])).count()
    overdue_count = db.query(Borrow).filter(Borrow.status == 3).count()

    return success({
            "book_count": book_count,
            "reader_count": reader_count,
            "borrowing_count": borrowing_count,
            "overdue_count": overdue_count,
        })

@router.get("/category-chart", summary="分类图书统计")
def category_chart(
        db: Session = Depends(get_db),
        current_user: dict = Depends(require_admin),
):
    """
    获取各分类图书数量，用于饼图展示
    """
    results = (
        db.query(Category.name, func.count(Book.id).label("count"))
        .outerjoin(Book, Book.category_id == Category.id)
        .group_by(Category.id, Category.name)
        .order_by(Category.sort.asc())
        .all()
    )
    data = [{"name": r.name, "value": r.count} for r in results]
    return success(data)


@router.get("/borrow-trend", summary="借阅趋势")
def borrow_trend(
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_admin)
):
    now = datetime.now()
    months = []
    counts = []
    for i in range(11, -1, -1):
        target = now - relativedelta(months=i)
        y = target.year
        m = target.month
        label = f"{y}-{m:02d}"
        months.append(label)
        cnt = db.query(Borrow).filter(
            extract("year", Borrow.borrow_time) == y,
            extract("month", Borrow.borrow_time) == m
        ).count()
        counts.append(cnt)
    return success({"months": months, "counts": counts})



@router.get("/hot-books", summary="热门图书排行")
def hot_books(
        db: Session = Depends(get_db),
        current_user: dict = Depends(require_admin),
):
    """
    获取借阅次数 Top10 热门图书，用于柱状图展示
    """
    results = (
        db.query(Book.title, func.count(Borrow.id).label("borrow_count"))
        .join(Borrow, Borrow.book_id == Book.id)
        .group_by(Book.id, Book.title)
        .order_by(func.count(Borrow.id).desc())
        .limit(10)
        .all()
    )
    titles = [r.title for r in results]
    counts = [r.borrow_count for r in results]
    return success({"titles": titles, "counts": counts})