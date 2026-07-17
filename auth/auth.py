from jose import jwt
import secrets
from datetime import datetime,  timedelta
from argon2 import PasswordHasher
from dotenv import load_dotenv
from os import getenv

load_dotenv()

SECRETS = getenv("SECRAT")              
ALGORTHEM = "HS256"

ph = PasswordHasher()

def veriypassword(password:str,hashpassword:str):
    return ph.verify(hashpassword, password)

def passwordHasher(password:str):
    return ph.hash(password)

def create_token(data:dict):
    payload = data.copy()
    exp = datetime.utcnow() + timedelta(minutes=30)
    payload.update({"exp":exp})
    return jwt.encode(payload, SECRETS, algorithm=ALGORTHEM)

def decode_token(tonen:str):
    return jwt.decode(tonen, SECRETS, algorithms=[ALGORTHEM])
    
