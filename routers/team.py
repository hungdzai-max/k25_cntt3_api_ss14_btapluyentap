from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import get_db
from schemas.team import TeamCreate, TeamResponse
import crud.team as crud

# Khai báo router với tiền tố /teams
router = APIRouter(prefix="/teams", tags=["Teams"])

# API 2: Lấy danh sách đội tuyển
@router.get("/", response_model=list[TeamResponse])
def read_teams(db: Session = Depends(get_db)):
    return crud.get_all_teams(db)

# API 3: Lấy chi tiết đội tuyển
@router.get("/{team_id}", response_model=TeamResponse)
def read_team(team_id: int, db: Session = Depends(get_db)):
    db_team = crud.get_team_by_id(db, team_id)
    if not db_team:
        raise HTTPException(status_code=404, detail="Khong tim thay doi tuyen nay!")
    return db_team

# API 4: Thêm đội tuyển mới
@router.post("/", response_model=TeamResponse)
def create_new_team(team: TeamCreate, db: Session = Depends(get_db)):
    return crud.create_team(db, team)

# API 5: Cập nhật đội tuyển
@router.put("/{team_id}", response_model=TeamResponse)
def update_existing_team(team_id: int, team: TeamCreate, db: Session = Depends(get_db)):
    updated_team = crud.update_team(db, team_id, team)
    if not updated_team:
        raise HTTPException(status_code=404, detail="Khong tim thay doi tuyen de cap nhat!")
    return updated_team

# API 6: Xóa đội tuyển
@router.delete("/{team_id}")
def delete_existing_team(team_id: int, db: Session = Depends(get_db)):
    success = crud.delete_team(db, team_id)
    if not success:
        raise HTTPException(status_code=404, detail="Khong tim thay doi tuyen de xoa!")
    return {"message": f"Da xoa thanh cong doi tuyen co ID {team_id}"}
