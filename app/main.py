
from fastapi import FastAPI



from app.routers import auth, members

app = FastAPI()

app.include_router(auth.router)
app.include_router(members.router)






    

