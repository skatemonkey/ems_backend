from fastapi import FastAPI

from api.database import Base, engine
from api.routes.staff_routes import router as staff_router
from api.routes.shift_routes import router as shift_router
from api.routes.shift_type_routes import router as shift_type_router

app = FastAPI()

# create tables
Base.metadata.create_all(bind=engine)

# include routes
app.include_router(staff_router)
app.include_router(shift_router)
app.include_router(shift_type_router)


@app.get("/")
def root():
    return {"message": "EMS backend running"}
