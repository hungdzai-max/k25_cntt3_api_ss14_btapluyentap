from sqlalchemy.orm import Session
from models.team import TeamModel
from schemas.team import TeamCreate

# 1. Lấy toàn bộ danh sách đội tuyển
def get_all_teams(db: Session):
    return db.query(TeamModel).all()

# 2. Lấy chi tiết đội tuyển bằng ID
def get_team_by_id(db: Session, team_id: int):
    return db.query(TeamModel).filter(TeamModel.id == team_id).first()

# 3. Thêm mới một đội tuyển
def create_team(db: Session, team_data: TeamCreate):
    db_team = TeamModel(
        country_name=team_data.country_name,
        coach_name=team_data.coach_name,
        group_name=team_data.group_name,
        points=team_data.points
    )
    db.add(db_team)       # Thêm vào phiên làm việc
    db.commit()          # Lưu chính thức vào MySQL
    db.refresh(db_team)  # Lấy lại dữ liệu mới nhất (bao gồm cả ID tự tăng) từ DB
    return db_team

# 4. Cập nhật thông tin đội tuyển
def update_team(db: Session, team_id: int, team_data: TeamCreate):
    db_team = get_team_by_id(db, team_id)
    if not db_team:
        return None  # Không tìm thấy để sửa
    
    db_team.country_name = team_data.country_name
    db_team.coach_name = team_data.coach_name
    db_team.group_name = team_data.group_name
    db_team.points = team_data.points
    
    db.commit()
    db.refresh(db_team)
    return db_team

# 5. Xóa đội tuyển
def delete_team(db: Session, team_id: int):
    db_team = get_team_by_id(db, team_id)
    if not db_team:
        return False  # Không tìm thấy để xóa
    db.delete(db_team)
    db.commit()
    return True
