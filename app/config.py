"""
Конфигурация приложения.
Читает переменные из .env и валидирует их через Pydantic.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Класс настроек приложения.
    
    Наследуемся от BaseSettings, чтобы автоматически читать переменные окружения.
    """
    
    # Название приложения (для заголовков, логов)
    APP_NAME: str = "Habit Todo"
    
    # Хост и порт, на которых будет работать приложение
    APP_HOST: str = "0.0.0.0"  # 0.0.0.0 = слушать все сетевые интерфейсы
    APP_PORT: int = 8000
    
    # Путь к базе данных (SQLite)
    # sqlite+aiosqlite:// = использовать асинхронный драйвер aiosqlite
    # ./data/habit.db = файл базы данных в папке data
    DATABASE_URL: str = "sqlite+aiosqlite:///./data/habit.db"
    
    # Время для напоминания о якорной задаче (формат ЧЧ:ММ)
    ANCHOR_TASK_TIME: str = "09:00"
    
    # Режим отладки: в разработке = True, на продакшене = False
    DEBUG: bool = True
    
    # Настройка: откуда читать переменные окружения
    model_config = SettingsConfigDict(
        env_file=".env",           # Искать файл .env в корне проекта
        env_file_encoding="utf-8", # Кодировка файла
        extra="ignore"             # Игнорировать неизвестные переменные (не падать с ошибкой)
    )


# Создаём глобальный экземпляр настроек — чтобы импортировать в любом месте
settings = Settings()