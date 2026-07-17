from fastapi import FastAPI, HTTPException, status
from fastapi.responses import RedirectResponse
from models.schemas import Urlshorter
from models.model import URL
from sqlmodel import Session, select
import string
import random


def urlshorter(url_shorter: Urlshorter, session:Session):
    char = string.ascii_letters + string.digits
    letter = "".join(random.choice(char) for _ in range(6))

    try:
        exsisting_url = session.exec(select(URL).where(URL.short_url == letter)).first()
        if exsisting_url:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="This URL already exsist")
        
        newUrl = URL(original_url=url_shorter.original_url, short_url=letter)
        print(newUrl)
        session.add(newUrl)
        session.commit()
        session.refresh(newUrl)
        return newUrl

    except Exception as e:
        return e
    

def geturl(url:str, session:Session):
    try:
        exsisting_url = session.exec(select(URL).where(URL.short_url == url)).first()

        if not exsisting_url:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,  detail="No short URL found")
        
        return RedirectResponse(url=exsisting_url.original_url)


    except Exception as e:
        return e