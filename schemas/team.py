from pydantic import BaseModel

# Khung dữ liệu cơ bản
class TeamBase(BaseModel):
    country_name: str
    coach_name: str
    group_name: str
    points: int

# Dùng khi Client gửi dữ liệu lên để Thêm/Sửa (Không cần gửi ID vì ID tự tăng)
class TeamCreate(TeamBase):
    pass

# Dùng khi API trả dữ liệu về cho Client (Cần có thêm ID từ database)
class TeamResponse(TeamBase):
    id: int

    class Config:
        from_attributes = True  # Dòng này cực kỳ quan trọng ở Session 12 để chuyển đổi ORM sang Model
