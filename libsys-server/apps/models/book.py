from sqlalchemy import  Column, Integer, String, DateTime,  Numeric, Text, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from apps.database import Base

class Book(Base):
    """图书实体类"""
    __tablename__ = 't_book'

    id = Column(Integer, primary_key=True, autoincrement=True, comment="主键ID")
    isbn = Column(String(30), comment="ISBN编号")
    title = Column(String(200), nullable=False, comment="书名")
    author = Column(String(100), comment="作者")
    publisher = Column(String(100), comment="出版社")
    category_id = Column(Integer, ForeignKey("t_category.id"), comment="分类ID")
    price = Column(Numeric(10, 2), default=0.00, comment="定价")
    total_count = Column(Integer, default=1, comment="馆藏总量")
    stock_count = Column(Integer, default=1, comment="当前库存")
    location = Column(String(100), comment="馆藏位置")
    cover = Column(String(255), comment="封面图片路径")
    description = Column(Text, comment="图书简介")
    create_time = Column(DateTime, server_default=func.now(), comment="入库时间")

    # 关联分类
    category = relationship("Category",lazy="joined")