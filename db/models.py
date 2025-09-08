from __future__ import annotations

from datetime import datetime, timedelta

from sqlalchemy import Column, BigInteger, String, INTEGER, ForeignKey, select, \
    delete, JSON, Boolean, update
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import relationship

from db.db import SqlAlchemyBase, session_db


class Person(SqlAlchemyBase):
    __tablename__ = "users"

    id = Column(BigInteger, primary_key=True)
    user_id = Column(BigInteger, unique=True)
    name = Column(String)
    username = Column(String)
    subscribe = Column(String, default="00:00 00-00-0000")
    chats = relationship("Chats", back_populates="person", lazy="selectin")
    money = Column(INTEGER, default=0)
    musics = Column(ARRAY(JSON), default=[])
    free_change = Column(INTEGER, default=10)
    chats_admins = Column(ARRAY(BigInteger), default=[])

    @classmethod
    async def register(cls, user_id: int, name: str, username: str, session: AsyncSession):

        if await cls.is_register(user_id, session):
            return

        date = (datetime.today() + timedelta(days=-1)).strftime('%H:%M %d-%m-%Y')

        person = cls(user_id=user_id, name=name, username=f'@{username}', subscribe=date)

        # Добавляем объекты в сессию
        session.add(person)

        # Сохраняем изменения в базе данных
        await session.commit()

    @classmethod
    async def is_register(cls, user_id: int, session: AsyncSession):
        if not session.is_active:
            try:
                await session.begin()
            except Exception as e:
                print(e)
        result = await session.execute(select(Person).filter_by(user_id=user_id))
        ourUser = result.first()
        if ourUser:
            return True
        else:
            return False

    @classmethod
    async def obj(cls, user_id, session):
        if not session.is_active:
            try:
                await session.begin()
            except Exception as e:
                print(e)
        _ = await session.execute(select(cls).where(cls.user_id == user_id))
        return _.scalar()

    @classmethod
    async def get_all_user_ids(cls, session: AsyncSession):
        if not session.is_active:
            try:
                await session.begin()
            except Exception as e:
                print(e)

        result = await session.execute(select(cls.user_id))
        user_ids = [row[0] for row in result.fetchall()]

        return user_ids

    @classmethod
    async def get_all_users(cls, session: AsyncSession):
        if not session.is_active:
            try:
                await session.begin()
            except Exception as e:
                print(e)

        result = await session.execute(select(cls))
        users = result.scalars().all()

        return users


class Chats(SqlAlchemyBase):
    __tablename__ = "chats"

    id = Column(BigInteger, primary_key=True, unique=True, autoincrement=True)
    type = Column(String, default='CYCLE')
    name = Column(String)
    person_id = Column(BigInteger, ForeignKey("users.user_id"))
    person = relationship("Person", back_populates="chats")
    key = Column(String)
    cycle = Column(ARRAY(JSON), default=[])
    custom = Column(JSON)
    time = Column(String)
    price_month = Column(INTEGER)
    tariff = Column(INTEGER, default=0)
    chat_admins = Column(ARRAY(BigInteger), default=[])
    on = Column(Boolean, default=False)
    pid = Column(INTEGER, default=0)

    @classmethod
    async def register(cls, user_id: int, tariff: int, name: str, key: str, days: int, price_month: int,
                       session: AsyncSession):

        if await cls.is_register(key, session):
            return

        date = (datetime.today() + timedelta(days=days)).strftime('%H:%M %d-%m-%Y')

        custom = {}

        # Делаем список до 24
        for i in range(1, 25):
            custom[str(i)] = []

        chat = cls(person_id=user_id, tariff=tariff, time=date, name=name, custom=custom, key=key,
                   price_month=price_month)

        # Добавляем объекты в сессию
        session.add(chat)

        # Сохраняем изменения в базе данных
        await session.commit()

    @classmethod
    async def is_register(cls, key: str, session: AsyncSession):
        if not session.is_active:
            try:
                await session.begin()
            except Exception as e:
                print(e)
        result = await session.execute(select(cls).filter_by(key=key))
        ourUser = result.first()
        if ourUser:
            return True
        else:
            return False

    @classmethod
    async def delete_chat(cls, chat_id: int, session: AsyncSession):
        if not session.is_active:
            try:
                await session.begin()
            except Exception as e:
                print(e)
        stmt = delete(cls).where(cls.id == chat_id)
        await session.execute(stmt)
        await session.commit()

    @classmethod
    async def obj(cls, chat_id: int, session):
        if not session.is_active:
            try:
                await session.begin()
            except Exception as e:
                print(e)
        _ = await session.execute(select(cls).where(cls.id == chat_id))
        return _.scalar()

    @classmethod
    @session_db
    async def obj_no_session(cls, chat_id: int, session: AsyncSession):
        if not session.is_active:
            try:
                await session.begin()
            except Exception as e:
                print(e)
        _ = await session.execute(select(cls).where(cls.id == chat_id))
        return _.scalar()

    @classmethod
    async def get_all_chats(cls, session: AsyncSession):
        if not session.is_active:
            try:
                await session.begin()
            except Exception as e:
                print(e)

        result = await session.execute(select(cls))
        users = result.scalars().all()

        return users

    @classmethod
    @session_db
    async def update_subscribe_type(cls, session: AsyncSession):
        if not session.is_active:
            try:
                await session.begin()
            except Exception as e:
                print(e)

        await session.execute(update(cls).values(on=False))

        await session.commit()

    @classmethod
    async def get_key_check_reuse(cls, chat_key_id: int | str, session: AsyncSession) -> bool:

        """
        Проверяет ключ трансляции на идентичность
        чтобы пользователь не смог сменить ключ и транслировать в том же чате

        где взять chat_key_id: rtmps://dc4-1.rtmp.t.me/s/    >>>1991620176<<<   :E8l-QQmcN6TdAl0y-WEFgA

        """

        if not session.is_active:
            try:
                await session.begin()
            except Exception as e:
                print(e)

        result = await session.execute(select(cls))
        chats = result.scalars().all()

        for chat in chats:
            if str(chat_key_id) in chat.key:
                return True

        return False
