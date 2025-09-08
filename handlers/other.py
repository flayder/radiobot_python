
from aiogram import types
from aiogram.dispatcher import FSMContext
from sqlalchemy.ext.asyncio import AsyncSession
from db.db import session_db
from db.models import Person
from config import chats_for_sub
from fun.checkforsub import *
@session_db
async def start(message: types.Message, session: AsyncSession, state: FSMContext):
    await state.finish()
    await start_message(message=message, session=session)







