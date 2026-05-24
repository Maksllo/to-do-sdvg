from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from app.cofig import settings

app = FastAPI(
    title=settings.PROJECT_NAME, 
    debug=settings.DEBUG, 
    