"""
借阅记录 ORM 模型
对应数据库表 t_borrow
"""

from sqlalchemy import Column, Integer, String, DateTime, Numeric, SmallInteger, ForeignKey
from sqlalchemy.orm import relationship

from apps.database import Base

class Borrow(Base):
    """借阅记录实体类"""

    __tablename__ = "t_borrow"

    id = Column(Integer, primary_key=True, autoincrement=True, comment="主键ID")
    #
    reader_id = Column(Integer, ForeignKey("t_reader.id"), nullable=False, comment="读者ID")
    book_id = Column(Integer, ForeignKey("t_book.id"), nullable=False, comment="图书ID")
    borrow_time = Column(DateTime, nullable=False, comment="借阅时间")
    due_time = Column(DateTime, nullable=False, comment="应还时间")
    return_time = Column(DateTime, comment="实际归还时间")
    renew_count = Column(Integer, default=0, comment="续借次数")
    fine = Column(Numeric(10, 2), default=0.00, comment="超期罚款金额")
    status = Column(SmallInteger, default=1, comment="状态: 1-借出 2-已还 3-超期")

    # 关联读者和图书
    reader = relationship("Reader", lazy="joined")
    book = relationship("Book", lazy="joined")




