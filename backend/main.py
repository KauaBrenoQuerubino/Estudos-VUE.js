from fastapi import FastAPI
from controller import UsuarioController
from fastapi.middleware.cors import CORSMiddleware

from DataBase import initBD


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ou ["http://localhost:5173"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(UsuarioController.router)

