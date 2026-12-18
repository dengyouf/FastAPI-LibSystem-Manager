from fastapi import APIRouter, Depends
from fastapi.params import Query
from sqlalchemy.orm import Session
from sqlalchemy.testing.pickleable import User

from apps.database import get_db
from apps.models.category import Category
from apps.schemas.category import CategoryCreate, CategoryUpdate,CategoryOut
from apps.core.security import require_admin, get_current_user
from apps.core.response import success,fail, page_result
from apps.core.exceptions import BusinessException

router = APIRouter(prefix="/category", tags=["图书分类"])


@router.post("/add", summary="新增分类")
def add_category(req: CategoryCreate, db: Session = Depends(get_db), current_user: User = Depends(require_admin)):
    """新增图书分类（管理员）"""
    exists = db.query(Category).filter(Category.name == req.name).first()
    if exists:
        return fail("分类名称已存在")
    category = Category(name=req.name, sort=req.sort, remark=req.remark)
    db.add(category)
    db.commit()
    return success(msg="添加成功")

@router.get("/list", summary="分类列表")
def list_categories(
        page: int = Query(1, ge=1),
        page_size: int = Query(10, ge=1, le=100),
        keyword: str = "",
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)):
    """分页查询图书分类列表，支持关键字搜索"""
    query = db.query(Category)
    if keyword:
        query = query.filter(Category.name.like(f"%{keyword}%"))
    total = query.count()
    items = query.order_by(Category.sort.asc(), Category.id.asc()).offset((page - 1) * page_size).limit(page_size).all()
    result =[ {
        "id": c.id, "name": c.name, "sort": c.sort, "remark": c.remark
    } for c in items]

    return page_result(result, total, page, page_size)

@router.get("/all", summary="全部分类")
def all_categories(
        db: Session = Depends(get_db),
        current_user: dict = Depends(get_current_user)
):
    """获取全部分类，用于下拉选择"""
    items = db.query(Category).order_by(Category.sort.asc()).all()
    return  success([{
        "id": c.id,
        "name": c.name
    } for c in items])

@router.put("/update/{category_id}", summary="修改分类")
def update_category(
        category_id: int,
        req: CategoryUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    """修改图书分类（管理员）"""
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise BusinessException("分类不存在")
    if req.name is not None:
        category.name = req.name
    if req.sort is not None:
        category.sort = req.sort
    if req.remark is not None:
        category.remark = req.remark
    db.commit()
    return success(msg="修改成功")


@router.delete("/delete/{category_id}", summary="删除分类")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_admin),
):
    """删除图书分类（管理员）"""
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise BusinessException("分类不存在")
    db.delete(category)
    db.commit()
    return success(msg="删除成功")
