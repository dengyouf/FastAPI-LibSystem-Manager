"""
借阅管理路由
提供借书、还书、续借、借阅记录查询接口
"""

from datetime import datetime, timedelta
from decimal import Decimal

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from apps.database import get_db
from apps.models.borrow import Borrow
from apps.models.book import Book
from apps.models.reader import Reader
from apps.schemas.borrow import BorrowCreate, ReaderBorrowCreate
from apps.core.security import require_admin, require_reader, get_current_user
from apps.core.exceptions import BusinessException
from apps.core.response import success, fail, page_result
from apps.config import settings
from apps.utils import  format_datetime, BORROW_STATUS_MAP


router = APIRouter(prefix="/borrow", tags=["借阅管理"])

def borrow_to_dict(record: Borrow) -> dict:
    """将借阅记录 ORM 对象转换为字典"""
    return {
        "id": record.id,
        "reader_id": record.reader_id,
        "reader_name": record.reader.real_name if record.reader else None,
        "card_no": record.reader.card_no if record.reader else None,
        "book_id": record.book_id,
        "book_title": record.book.title if record.book else None,
        "borrow_time": format_datetime(record.borrow_time),
        "due_time": format_datetime(record.due_time),
        "return_time": format_datetime(record.return_time),
        "renew_count": record.renew_count,
        "fine": float(record.fine) if record.fine else 0,
        "status": record.status,
        "status_text": BORROW_STATUS_MAP.get(record.status, "未知"),
    }


def get_reader_borrowing_count(db: Session, reader_id: int) -> int:
    return db.query(Borrow).filter(
        Borrow.reader_id == reader_id,
        Borrow.status.in_([1, 3])
    ).count()


def calculate_fine(due_time: datetime, return_time: datetime) -> Decimal:
    """
    计算超期罚款金额
    :param due_time: 应还时间
    :param return_time: 实际归还时间
    :return: 罚款金额
    """
    if return_time < due_time:
        return  Decimal("0.00")

    overdue_days = (return_time - due_time).days
    if overdue_days <= 0:
        return Decimal("0.00")
    return Decimal(str(round(overdue_days * settings.FINE_PER_DAY, 2)))


def update_overdue_status(db: Session):
    """批量更新超期状态：将已过期但未还的记录标记为超期"""
    now = datetime.now()
    records = db.query(Borrow).filter(
        Borrow.status.in_([1, 3]),
        Borrow.due_time < now,
    ).all()

    for record in records:
        record.status = 3
        overdue_days = (now - record.due_time).days
        record.fine = Decimal(str(round(overdue_days * settings.FINE_PER_DAY, 2)))

    if records:
        db.commit()



@router.post("/lend", summary="借书(管理员)")
def lend_book(
        req: BorrowCreate,
        db: Session = Depends(get_db),
        current_user: dict = Depends(require_admin),
):
    """
    管理员办理借书
    校验：读者状态、可借上限、图书库存
    """
    reader = db.query(Reader).filter(Reader.id == req.reader_id, Reader.status == 1).first()
    if not reader:
        return fail("读者不存在或已被禁用")

    book = db.query(Book).filter(Book.id == req.book_id).first()
    if not book:
        return fail("图书不存在")
    if book.stock_count <= 0:
        return fail("该图书库存不足，无法借阅")

    current_count = get_reader_borrowing_count(db, reader.id)
    if current_count >= reader.max_borrow:
        return fail(f"该读者已达借阅上限({reader.max_borrow}本)，无法继续借阅")

    now = datetime.now()
    due_time = now + timedelta(days=settings.BORROW_DAYS)

    record = Borrow(
        reader_id=reader.id,
        book_id=book.id,
        borrow_time=now,
        due_time=due_time,
        status=1
    )
    book.stock_count -= 1
    db.add(record)
    db.commit()

    return success(msg="借书成功")

@router.post("/reader-borrow", summary="读者自助借书")
def reader_borrow(
    req: ReaderBorrowCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_reader),
):
    """读者在线自助借书"""
    reader_id = current_user.get("user_id")
    reader = db.query(Reader).filter(Reader.id == reader_id,  Reader.status == 1).first()
    if not reader:
        return fail("读者状态异常")
    book = db.query(Book).filter(Book.id == req.book_id).first()
    if not book:
        return fail("图书不存在")
    if book.stock_count <= 0:
        return fail("该图书库存不足，无法借阅")
    current_count = get_reader_borrowing_count(db, reader.id)
    if current_count >= reader.max_borrow:
        return fail(f"您已达借阅上限({reader.max_borrow}本)，无法继续借阅")

    now = datetime.now()
    due_time = now + timedelta(days=settings.BORROW_DAYS)

    record = Borrow(
        reader_id=reader.id,
        book_id=book.id,
        borrow_time=now,
        due_time=due_time,
        status=1,
    )
    book.stock_count -= 1
    db.add(record)
    db.commit()
    return success(msg="借书成功")

@router.post("/return/{borrow_id}", summary="还书")
def return_book(
    borrow_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """
    办理还书
    管理员可还任意借阅，读者只能还自己的
    自动计算超期罚款并恢复库存
    """
    record = db.query(Borrow).filter(Borrow.id == borrow_id).first()
    if not record:
        raise BusinessException("借阅记录不存在")
    if record.status == 2:
        return fail("该借阅已归还")

    if current_user["role"] == "reader" and record.reader_id != current_user["user_id"]:
        raise BusinessException("无权操作此借阅记录", 403)

    now = datetime.now()
    fine = calculate_fine(record.due_time, now)
    record.return_time = now
    record.fine = fine
    record.status = 2

    book = db.query(Book).filter(Book.id == record.book_id).first()
    if book:
        book.stock_count += 1
    db.commit()
    msg = "还书成功"
    if fine > 0:
        msg = f"还书成功，超期罚款 {float(fine)} 元"
    from apps.core.logging import logger
    logger.info(fine)
    return success({"fine": float(fine), "msg": msg}, )

@router.post("/renew/{borrow_id}", summary="续借")
def renew_book(
        borrow_id: int,
        db: Session = Depends(get_db),
        current_user: dict = Depends(get_current_user),
):
    """
        续借图书，延长应还日期
        管理员和读者均可操作（读者只能续借自己的）
        """
    record = db.query(Borrow).filter(Borrow.id == borrow_id).first()
    if not record:
        raise BusinessException("借阅记录不存在")

    if record.status == 2:
        return fail("已归还的图书无法续借")

    if record.status == 3:
        return fail("超期图书请先归还后再借阅")

    if current_user["role"] == "reader" and record.reader_id != current_user["user_id"]:
        raise BusinessException("无权操作此借阅记录", 403)

    if record.renew_count >= settings.MAX_RENEW_COUNT:
        return fail(f"已达最大续借次数({settings.MAX_RENEW_COUNT}次)")

    record.due_time = record.due_time + timedelta(days=settings.RENEW_DAYS)
    record.renew_count += 1

    db.commit()
    return success({
        "due_time": format_datetime(record.due_time),
        "renew_count": record.renew_count,
    }, "续借成功")



@router.get("/my", summary="我的借阅记录")
def my_borrow(
        page: int = 1,
        page_size: int = 10,
        status: int = 0,
        db: Session = Depends(get_db),
        current_user: dict = Depends(require_reader),
):
    """读者查看自己的借阅记录"""
    update_overdue_status(db)

    reader_id = current_user["user_id"]
    query = db.query(Borrow).filter(Borrow.reader_id == reader_id)
    if status:
        query = query.filter(Borrow.status == status)
    total = query.count()
    items = query.order_by(Borrow.id.desc()).offset((page - 1) * page_size).limit(page_size).all()
    return page_result([borrow_to_dict(r) for r in items], total, page, page_size)




@router.get("/list", summary="借阅记录列表")
def list_borrows(
    page: int = 1,
    page_size: int = 10,
    keyword: str = "",
    status: int = 0,
    active_only: int = 0,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_admin),
):
    """分页查询全部借阅记录（管理员）"""
    update_overdue_status(db)
    query = db.query(Borrow)
    if active_only:
        query = query.filter(Borrow.status.in_([1, 3]))
    elif status:
        query = query.filter(Borrow.status == status)
    if keyword:
        query = query.join(Reader).join(Book).filter(
            (Reader.real_name.like(f"%{keyword}%")) |
            (Book.title.like(f"%{keyword}%")) |
            (Reader.card_no.like(f"%{keyword}%"))
        )
    total = query.count()
    items = query.order_by(Borrow.id.desc()).offset((page - 1) * page_size).limit(page_size).all()
    return page_result([borrow_to_dict(r) for r in items], total, page, page_size)
