from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Chuỗi kết nối đến MySQL. Hãy chắc chắn máy bạn đã bật MySQL (XAMPP/DBeaver) và tạo database tên worldcup_db nhé.
DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/worldcup_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
