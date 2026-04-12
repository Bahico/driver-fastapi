from config import INTERNAL_SECRET
from pydantic import BaseModel
from requests import post
from fastapi import FastAPI
from models import User
from config import DATABASE_URL
from tortoise.contrib.fastapi import register_tortoise
from typing import Optional

app = FastAPI()

class DataModel(BaseModel):
    id: Optional[int] = None
    last_name: Optional[str] = None
    type: Optional[int] = None
    telegram_id: Optional[int] = None
    username: Optional[str] = None
    chat_id: Optional[int] = None
    step: Optional[str] = None
    step_under: Optional[str] = None

@app.post("/user/{telegram_id}")
async def get_user(telegram_id: str, data: DataModel):
    user = await User.get_or_none(telegram_id=telegram_id)
    if not user:
        print(data.json())
        return post(f'http://django:8000/user/detail/{telegram_id}/', data=data.json(), headers={'Content-type': 'application/json', "X-INTERNAL-SECRET": INTERNAL_SECRET}).json()

    if not user.chat_id:
        user.chat_id = data.chat_id
        await user.save()
    
    if user.last_name != data.last_name or user.username != data.username:
        user.last_name = data.last_name
        user.username = data.username
        await user.save()

    return {
        "id": user.id,
        "chat_id": user.chat_id,
        "full_name": user.last_name,
        "username": user.username,
        "type": user.type,
        "step": user.step,
        "step_under": user.step_under,
        "phone_number": user.phone_number,
    }


# Tortoise ORM init
register_tortoise(
    app,
    db_url=DATABASE_URL,
    modules={"models": ["models"]},
    generate_schemas=False,    # Agar table yo'q bo'lsa True qilsa ham bo'ladi
    add_exception_handlers=True,
)
