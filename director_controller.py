from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from services.director_service import DirectorService
from schemas.director_schema import DirectorResponse, DirectorCreate, DirectorUpdate

router = APIRouter(prefix="/api/directors", tags=["directors"])
@router.get("/", response_model=List[DirectorResponse])
def get_all_directors(db: Session = Depends(get_db)):
    director_service = DirectorService(db)
    return director_service.find_all()

@router.get("/{director_id}", response_model=DirectorResponse)
def get_director_by_id(director_id: int, db: Session = Depends(get_db)):
    director_service = DirectorService(db)
    director = director_service.find_by_id(director_id)
    if not director:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Режиссер с id {director_id} не найден"
        )
    return director

@router.post("/", response_model=DirectorResponse, status_code=status.HTTP_201_CREATED)
def create_director(director_create: DirectorCreate, db: Session = Depends(get_db)):
    director_service = DirectorService(db)
    return director_service.save(director_create)

@router.put("/{director_id}", response_model=DirectorResponse)
def update_director(director_id: int, director_update: DirectorUpdate, db: Session = Depends(get_db)):
    director_service = DirectorService(db)
    director = director_service.update(director_id, director_update)
    if not director:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Режиссер с id {director_id} не найден"
        )
    return director

@router.delete("/{director_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_director(director_id: int, db: Session = Depends(get_db)):
    director_service = DirectorService(db)
    if not director_service.delete_by_id(director_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Режиссер с id {director_id} не найден"
        )