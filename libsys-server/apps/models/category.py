from sqlalchemy import  Column, Integer, String

from apps.database import Base

class Category(Base):
    __tablename__ = 't_category'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), unique=True, nullable=False)
    sort = Column(Integer,default=0, nullable=False)
    remark = Column(String(255))