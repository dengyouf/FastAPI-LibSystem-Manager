from sqlalchemy import Column,Integer,String,DateTime,SmallInteger
from sqlalchemy.sql import func

from apps.database import Base

class Reader(Base):
    """读者实体类"""
    __tablename__ = "t_reader"

    id = Column(Integer, primary_key=True, autoincrement=True, comment="主键ID")
    username = Column(String(50), unique=True, nullable=False, comment="登录用户名")
    password = Column(String(100), nullable=False, comment="登录密码")
    card_no = Column(String(30), unique=True, nullable=False, comment="借书证号")
    real_name = Column(String(50), nullable=False, comment="真实姓名")
    gender = Column(SmallInteger, default=1, comment="性别: 1-男 2-女")
    phone = Column(String(20), comment="联系电话")
    email = Column(String(100), comment="电子邮箱")
    max_borrow = Column(Integer, default=5, comment="最大可借数量")
    status = Column(SmallInteger, default=1, comment="状态: 1-正常 0-禁用")
    create_time = Column(DateTime, server_default=func.now(), comment="创建时间")
