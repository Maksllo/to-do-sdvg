from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from app.config import settings

app = FastAPI(
    title=settings.APP_NAME, 
    debug=settings.DEBUG, 
    description="To-Do с геймификацией для формирования привычек"
    )

@app.get("/", response_class=HTMLResponse)
async def root():
    return f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{settings.APP_NAME}</title>
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                max-width: 600px;
                margin: 50px auto;
                padding: 20px;
                text-align: center;
                background: #f5f5f7;
            }}
            .card {{
                background: white;
                padding: 30px;
                border-radius: 12px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }}
            h1 {{ color: #1d1d1f; margin-bottom: 10px; }}
            p {{ color: #6e6e73; }}
            .status {{ 
                margin-top: 20px; 
                padding: 10px; 
                background: #e8f5e9; 
                border-radius: 8px;
                color: #2e7d32;
                font-weight: 500;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>🚀 {settings.APP_NAME} — работает!</h1>
            <p>Твой персональный трекер привычек</p>
            <div class="status">
                ✅ Приложение запущено!
            </div>
            <p style="margin-top: 20px; font-size: 0.9em; color: #86868b;">
                Порт: {settings.APP_PORT}<br>
                Режим: {'Разработка 🔧' if settings.DEBUG else 'Продакшен 🚀'}
            </p>
        </div>
    </body>
    </html>
    """
@app.get("/health")
async def health():
    return {
        "status": "health",
        "app": settings.APP_NAME,
        "debug": settings.DEBUG
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",           # Где искать приложение: файл:переменная
        host=settings.APP_HOST,   # Хост из настроек
        port=settings.APP_PORT,   # Порт из настроек
        reload=settings.DEBUG,    # Авто-перезагрузка при изменении кода (только в debug)
    )
   