from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import database
from CRUD import objetos_create, objetos_get, obtetos_update, objetos_delete

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def on_startup():
    await database.startup()

@app.on_event("shutdown")
async def on_shutdown():
    await database.shutdown()

app.include_router(objetos_get.Router)
app.include_router(objetos_create.Router)
app.include_router(objetos_delete.Router)
app.include_router(obtetos_update.Router)
