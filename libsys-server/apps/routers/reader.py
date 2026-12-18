from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.testing.pickleable import User

from apps.database import get_db
from apps.models.reader import Reader
from apps.schemas.reader import ReaderCreate, ReaderUpdate
from apps.core.security import require_admin, get_current_user
from apps.core.response import success, fail, page_result
from apps.core.exceptions import BusinessException
from apps.utils import format_datetime

router = APIRouter(prefix="/reader", tags=["读者管理"])

def reader_to_dict(reader: Reader) -> dict:
    return {
        "id": reader.id,
        "username": reader.username,
        "card_no": reader.card_no,
        "real_name": reader.real_name,
        "gender": reader.gender,
        "phone": reader.phone,
        "email": reader.email,
        "max_borrow": reader.max_borrow,
        "status": reader.status,
        "create_time": format_datetime(reader.create_time),
    }

@router.post("/add", summary="新增读者")
def add_reader(
        req: ReaderCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(require_admin),
):
    """新增读者（管理员）"""
    if db.query(Reader).filter(Reader.username == req.username).first():
        return fail("用户名已存在")
    if db.query(Reader).filter(Reader.card_no == req.card_no).first():
        return fail("借书证号已存在")
    reader = Reader(**req.model_dump())
    db.add(reader)
    db.commit()
    return success(msg="添加成功")

@router.put("/update/{reader_id}", summary="修改读者")
def update_reader(
        reader_id: int,
        req: ReaderUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(require_admin),
):
    """修改读者信息（管理员）"""
    reader = db.query(Reader).filter(Reader.id == reader_id).first()
    if not reader:
        raise BusinessException("读者不存在")
    update_data = req.model_dump(exclude_unset=True)

    update_data = req.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(reader, key, value)
    db.commit()
    return success(msg="修改成功")

@router.delete("/delete/{reader_id}", summary="删除读者")
def delete_reader(
    reader_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_admin),
):
    """删除读者（管理员）"""
    reader = db.query(Reader).filter(Reader.id == reader_id).first()
    if not reader:
        raise BusinessException("读者不存在")
    db.delete(reader)
    db.commit()
    return success(msg="删除成功")



@router.get("/list", summary="读者列表")
def list_readers(
        page: int = 1,
        page_size: int = 10,
        keyword: str = None,
        db: Session = Depends(get_db),
        current_user: User = Depends(require_admin),
):
    """分页查询读者列表（管理员）"""
    query = db.query(Reader)
    if keyword:
        query = query.filter(
            Reader.username.like(f"%{keyword}%") |
            (Reader.username.like(f"%{keyword}%")) |
            (Reader.card_no.like(f"%{keyword}%"))
        )
    total = query.count()
    items = query.order_by(Reader.id.desc()).offset((page - 1) * page_size).limit(page_size).all()

    return page_result([reader_to_dict(r) for r in items], total, page, page_size)

@router.get("/all", summary="全部读者(下拉用)")
def all_readers(
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_admin),
):
    """获取全部正常状态的读者，用于借书下拉选择"""
    items = db.query(Reader).filter(Reader.status == 1).order_by(Reader.id.asc()).all()

    from apps.core.logging import logger
    logger.info([{
        "id": r.id,
        "real_name": r.real_name,
        "card_no": r.card_no,
        "max_borrow": r.max_borrow,
    } for r in items])
    return success([{
        "id": r.id,
        "real_name": r.real_name,
        "card_no": r.card_no,
        "max_borrow": r.max_borrow,
    } for r in items])