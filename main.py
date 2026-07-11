from fastapi import FastAPI
from config.database import Base, engine
from models.team import TeamModel
from routers.team import router as team_router  # <--- THÊM DÒNG NÀY

Base.metadata.create_all(bind=engine)

app = FastAPI(title="World Cup API")

# Đăng ký các API quản lý đội tuyển vào hệ thống
app.include_router(team_router)  # <--- THÊM DÒNG NÀY

@app.get("/")
def root():
    return {"message": "Server FastAPI dang chay rat on dinh!"}
