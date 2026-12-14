from fastapi import APIRouter, Query
from core.guitar import Guitar

router = APIRouter()

@router.get("/guitar/{frets}")
def build_guitar(frets:int, tuning:list[str] = Query()):
    guitar = Guitar(frets, tuning)
    guitar.play()
    return guitar