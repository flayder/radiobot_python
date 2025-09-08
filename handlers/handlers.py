from aiogram import Dispatcher, types

from fun.edit import chat_key_commit, radio_commit, youtube_commit, my_music_commit, twitch_commit, chat_name_commit, \
    chat_admin_add_commit, m222_commit, add_balance_freekassa_commit, mailFreeChannels, mailAllChannels, \
    iptv_commit, top_radio, other_commit
from fun.view import textFreeChannels, textAllChannels
from handlers import start
from handlers.callback import callback
from handlers.text import text_handler


def return_handlers(dp: Dispatcher):
    dp.register_message_handler(start, state=["add_balance_freekassa", "m222", "chat_admin_add", "radio", "top_radio", "youtube", "youtube_live", "my_music", "twitch", "iptv", "other" ,"mailFreeChannels", "mailAllChannels", None], commands=['start'])
    dp.register_message_handler(textFreeChannels, commands=['sendFreeChannels'])
    dp.register_message_handler(textAllChannels, commands=['sendAllChannels'])
    dp.register_message_handler(text_handler, content_types=["text"])

    dp.register_callback_query_handler(callback, lambda call: call.data, state=["add_balance_freekassa", "m222", "chat_admin_add", "radio", "top_radio", "youtube", "youtube_live", "my_music", "twitch", "iptv", "other",  "mailFreeChannels", "mailAllChannels", None])
    dp.register_message_handler(chat_name_commit, state="chat_name", content_types=types.ContentTypes.ANY)
    dp.register_message_handler(chat_key_commit, state="chat_key", content_types=types.ContentTypes.ANY)
    # dp.register_message_handler(edit_old_chat_name, state="old_chat_name", content_types=types.ContentTypes.ANY)
    # dp.register_message_handler(edit_old_chat_key, state="old_chat_key", content_types=types.ContentTypes.ANY)

    dp.register_message_handler(add_balance_freekassa_commit, state="add_balance_freekassa", content_types=types.ContentTypes.ANY)

    dp.register_message_handler(m222_commit, state="m222", content_types=types.ContentTypes.ANY)

    dp.register_message_handler(mailFreeChannels, state="mailFreeChannels", content_types=types.ContentTypes.ANY)

    dp.register_message_handler(mailAllChannels, state="mailAllChannels", content_types=types.ContentTypes.ANY)

    dp.register_message_handler(chat_admin_add_commit, state="chat_admin_add", content_types=types.ContentTypes.ANY)

    dp.register_message_handler(radio_commit, state="radio", content_types=types.ContentTypes.ANY)
    dp.register_message_handler(top_radio, state="top_radio", content_types=types.ContentTypes.ANY)
    dp.register_message_handler(youtube_commit, state="youtube", content_types=types.ContentTypes.ANY)
    dp.register_message_handler(youtube_commit, state="youtube_live", content_types=types.ContentTypes.ANY)
    dp.register_message_handler(my_music_commit, state="my_music", content_types=types.ContentTypes.ANY)
    dp.register_message_handler(twitch_commit, state="twitch", content_types=types.ContentTypes.ANY)
    dp.register_message_handler(iptv_commit, state="iptv", content_types=types.ContentTypes.ANY)
    dp.register_message_handler(other_commit, state="other", content_types=types.ContentTypes.ANY)


