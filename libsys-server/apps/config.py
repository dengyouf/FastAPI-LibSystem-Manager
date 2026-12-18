"""
系统配置文件
定义数据库连接、JWT、文件上传等全局配置项
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """系统配置类，集中管理所有配置项"""

    # 项目基本信息
    PROJECT_NAME: str = "Python图书馆管理系统"
    API_PREFIX: str = "/api"

    # MySQL 数据库配置 (端口3308, 密码123456)
    DB_HOST: str = "172.16.162.250"
    DB_PORT: int = 3306
    DB_USER: str = "root"
    DB_PASSWORD: str = "rootPwd"
    DB_NAME: str = "librarydb"

    # JWT 认证配置
    SECRET_KEY: str = "library-management-system-secret-key-2026"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # Token有效期24小时

    # 文件上传配置 - 统一保存到 D 盘 uploads8 目录
    # UPLOAD_DIR: str = "D:/uploads8"
    UPLOAD_DIR: str = "./uploads"
    UPLOAD_URL_PREFIX: str = "/uploads"

    # 借阅业务配置
    BORROW_DAYS: int = 15          # 默认借阅天数
    RENEW_DAYS: int = 15           # 续借延长天数
    MAX_RENEW_COUNT: int = 2       # 最大续借次数
    FINE_PER_DAY: float = 0.50     # 超期每天罚款金额(元)

    @property
    def SQLALCHEMY_DATABASE_URI(self) -> str:
        """生成 SQLAlchemy 数据库连接字符串"""
        return (
            f"mysql+pymysql://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}?charset=utf8mb4"
        )



# 全局配置实例
settings = Settings()
