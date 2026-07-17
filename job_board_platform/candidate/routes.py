from fastapi import APIRouter, Depends
from sqlmodel import Session
from ..schemas import CandidateCreate, CandidateUpdate
from ..models import Candidate
from config.config import get_session
from .services import create_candidate, delete_candidate, update_candidate, get_candidate

routes = APIRouter(prefix="/candidate", tags=["CANDIDATES"])


@routes.post("/create")
def candidate_create(candidate: CandidateCreate, session:Session = Depends(get_session)):
    result = create_candidate(candidate, session)
    return result

@routes.put("/update")
def candidateupdate(id:int, updateCandidate: CandidateUpdate, session:Session = Depends(get_session)):
    result = update_candidate(id, updateCandidate, session)
    return result

@routes.delete("/delete")
def deleteCandidate(id:int, session:Session = Depends(get_session)):
    result = delete_candidate(id, session)
    return result

@routes.get("/view")
def view_candidate(id:int, session:Session = Depends(get_session)):
    result =  get_candidate(id, session)
    return result