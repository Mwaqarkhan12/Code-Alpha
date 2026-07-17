from fastapi import FastAPI
from config.config import engine
from sqlmodel import SQLModel
from urlshorter.router import router as urlshorterrouter
from controlers.reg import router as usermanage
from event.routes import router as eventrouter
from Resturant_Management.endpoint.menuitem import router as menuitems
from Resturant_Management.endpoint.table import router as tablerouter
from Resturant_Management.endpoint.reservation import router as reserrouote
from Resturant_Management.endpoint.orderitem import router as orderitem
from Resturant_Management.endpoint.order import endpoint as orderroute
from job_board_platform.employer.routes import endpoint as employerroutes
from job_board_platform.candidate.routes import routes as candidateroute
from job_board_platform.job.routes import router as jobrouter
from job_board_platform.resume.routes import router as resumerouter
from job_board_platform.application.routes import router as approuter
from Resturant_Management.endpoint.user import router as userrouter

app = FastAPI()

@app.on_event("startup")
def create_tables():
    SQLModel.metadata.create_all(engine)


# app.include_router(router=urlshorterrouter)
# app.include_router(router=usermanage)
# app.include_router(router=eventrouter)
app.include_router(router=menuitems)
app.include_router(router=userrouter)
app.include_router(router=tablerouter)
app.include_router(router=reserrouote)
app.include_router(router=orderitem)
app.include_router(router=orderroute)
# app.include_router(router=employerroutes)
# app.include_router(router=candidateroute)
# app.include_router(router=jobrouter)
# app.include_router(router=resumerouter)
# app.include_router(router=approuter)