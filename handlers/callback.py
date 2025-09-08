from aiogram import types
from aiogram.dispatcher import FSMContext
from sqlalchemy.ext.asyncio import AsyncSession

from db.db import session_db
from fun.chats import chat_add, get_chat, get_my_chats
from fun.edit import chat_admin_del
from fun.view import *


@session_db
async def callback(call: types.CallbackQuery, state: FSMContext, session: AsyncSession):
    # print("ctfyvghj")
    chat_id = call.message.chat.id
    call_data = call.data
    message = call.message


    if call_data == "chat_add":
        await chat_add(message, state)
    if "chat__" in call_data:
        chatId = int(call_data.replace('chat__', ''))
        await get_chat(message, chatId, state, session)
    if call_data == 'my_chats':
        await get_my_chats(message, session, True)

    if call_data == 'chat_admins':
        await chat_admins(message, state, session)
    if call_data == 'chat_admin_add':
        await chat_admins_add(message, state, session)
    if 'chat_admin_del_' in call_data:
        await chat_admin_del(message, int(call_data.replace('chat_admin_del_', '')), state, session)

    if 'chat_editTariff' == call_data:
        await chat_editTariff(message, state, session)

    if call_data == 'chat_status':
        await chat_status(message, state, session)
    if call_data == 'chat_delete':
        await chat_delete(message)
    if call_data == 'chat_delete_commit':
        await chat_delete_commit(message, state, session)
    if call_data == 'chat_run':
        await chat_run(message, state, session)

    if call_data == 'add_balance_freekassa':
        await add_balance_freekassa(message, state)
    if call_data == 'my_profile':
        await my_profile(message, session, True)

    if call_data == 'm222_commit':
        await m222_start(message, state, session)

    if call.data == 'mailFreeChannels_commit':
        await mailFreeChannels_start(message, state, session)

    if call.data == 'mailAllChannels_commit':
        await mailAllChannels_start(message, state, session)

    if call_data == 'add_music':
        await state.finish()
        await add_music(message)
    if call_data == 'my_audio':
        await state.finish()
        await my_audio(message, session, True)
    if call_data == "radio":
        await radio(call.message, state=state)
    if call_data == "top_radio":
        await top_radio(call.message, state=state)
    if call_data == "youtube":
        await youtube(call.message, state=state)
    if call_data == "youtube_live":
        await youtube_live(call.message, state=state)
    if call_data == "twitch":
        await twitch(call.message, state=state)
    if call_data == "my_music":
        await my_music(call.message, session, state=state)
    if call_data == "iptv":
        await iptv(call.message, state=state)
    if "music__" in call_data:
        musId = call_data.replace('music__', '')
        await music_settings(message, musId, state=state)
    if call_data == "other":
        await other(message, state=state)
    if call_data == 'delete_audio':
        await delete_audio(message, state=state, session=session)

    if call_data == 'chat_efir':
        await chat_efir(message, state=state, session=session)
    if 'chat_regime_' in call_data:
        await chat_regime_edit(message, call_data.replace('chat_regime_', ''), state, session)
    if call_data == 'chat_Settings_CYCLE':
        await chat_Settings_CYCLE(message, state=state, session=session)
    if call_data == 'chat_CYCLE_add':
        await chat_CYCLE_add(message, session=session)
    if 'chat_CYCLE_add_' in call_data:
        await chat_CYCLE_add_(message, call_data.replace('chat_CYCLE_add_', ''), state=state, session=session)
    if 'chat_CYCLE_del_' in call_data:
        await chat_CYCLE_del_(message, int(call_data.replace('chat_CYCLE_del_', '')), state=state, session=session)

    if call_data == 'chat_Settings_SET':
        await chat_Settings_SET(message)
    if 'chat_Settings_SET_time_' in call_data:
        await chat_Settings_SET_time(message, int(call_data.replace('chat_Settings_SET_time_', '')), state=state, session=session)
    if call_data == 'chat_Settings_SET_add':
        await chat_Settings_SET_add(message, state=state, session=session)
    if 'chat_Settings_SET_add_' in call_data:
        await chat_Settings_SET_add_(message, call_data.replace('chat_Settings_SET_add_', ''), state=state, session=session)
    if 'chat_Settings_SET_del_' in call_data:
        await chat_Settings_SET_del_(message, int(call_data.replace('chat_Settings_SET_del_', '')), state=state, session=session)


    if 'tariff__' in call_data:
        num_tariff = int(call_data.replace('tariff__', ''))
        await show_tariff(message, tariff=num_tariff, edit=True, state=state, session=session)
    if 'tariff_commit' in call_data:
        num_tariff = int(call_data.replace('tariff_commit', ''))
        await commit_tariff(message, num_tariff, state=state, session=session)


    if call_data == 'menu':
        await state.finish()
        await menu(message, True)






