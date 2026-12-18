from sqlalchemy import Column, Integer, String,DateTime, SmallInteger
from sqlalchemy.sql import func

from apps.database import Base

class Admin(Base):
    __tablename__ = 't_admin'
    id = Column(Integer, primary_key=True, autoincrement=True, comment='主键ID')
    username = Column(String(50), unique=True, nullable=False, comment="登录用户名")
    password = Column(String(100), nullable=False, comment="登录密码")
    real_name = Column(String(50), comment="真实姓名")
    phone = Column(String(20), comment="联系电话")
    status = Column(SmallInteger, default=1, comment="状态: 1-正常 0-禁用")
    create_time = Column(DateTime, server_default=func.now(), comment="创建时间")


