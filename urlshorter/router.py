from fastapi import APIRouter, Depends
from sqlmodel import Session
from config.config import get_session
from .urlshorter import urlshorter, geturl
from models.schemas import Urlshorter

router = APIRouter(prefix="/url", tags=["URL SHORTER"])


@router.post("/shorter")
def short_url(shorturl: Urlshorter, session: Session = Depends(get_session)):
    result = urlshorter(shorturl, session)
    return result

@router.get("/{url}")
def getUrl(url:str, session:Session = Depends(get_session)):
    result = geturl(url, session)
    return result
