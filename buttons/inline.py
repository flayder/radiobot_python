from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import chats_for_sub, resource_format_smile, sponsored_musics


class Inline:


    @staticmethod
    def get_my_chats(chats: list, chat_admins: list):
        markup = InlineKeyboardMarkup()

        for chat in chats:
            markup.add(InlineKeyboardButton(text=chat.name, callback_data=f"chat__{chat.id}"))

        for chat in chat_admins:
            markup.add(InlineKeyboardButton(text=chat['name'], callback_data=f"chat__{chat['chat_id']}"))

        markup.add(InlineKeyboardButton(text="➕ Добавить Чат", callback_data=f"chat_add"))

        return markup

    @staticmethod
    def show_tariff(next_tariff: int, prev_tariff: int, current_tariff: int, back: str = 'menu'):

        markup = InlineKeyboardMarkup()
        markup.add(
            InlineKeyboardButton(text='⏪', callback_data=f"tariff__{prev_tariff}"),
            InlineKeyboardButton(text='⏩', callback_data=f"tariff__{next_tariff}"))
        markup.add(InlineKeyboardButton(text="❇ Выбрать этот тариф", callback_data=f"tariff_commit{current_tariff}"))
        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=back))

        return markup

    @staticmethod
    def get_chat(i_type: str, remains_day: int, remains_hours: int, remains_minutes: int):

        markup = InlineKeyboardMarkup()
        b1 = InlineKeyboardButton(text="🎥 Эфир", callback_data=f"chat_efir")
        b3 = InlineKeyboardButton(text="💤 Статус", callback_data=f"chat_status")
        tablo = InlineKeyboardButton(
            text=f"⏱ Осталось {remains_day} дней {remains_hours} часов {remains_minutes} минут",
            callback_data='-')
        b2 = InlineKeyboardButton(text="🔄 Сменить/Продлить тариф", callback_data=f"chat_editTariff")
        b4 = InlineKeyboardButton(text="👩‍💻 Администраторы", callback_data=f"chat_admins")

        markup.add(tablo)
        markup.add(b2) if i_type == 'owner' else ''
        markup.add(b4) if i_type == 'owner' else ''
        markup.add(b1, b3)
        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data="my_chats"))

        return markup

    @staticmethod
    def my_music(musics: list):
        markup = InlineKeyboardMarkup(row_width=2)

        for music in sponsored_musics:
            markup.add(InlineKeyboardButton(text=f"{resource_format_smile[music['type']]} {music['name']}", callback_data=f"music__{music['id']}"))

        for music in musics[:80]:
            markup.add(InlineKeyboardButton(text=f"{resource_format_smile[music['type']]} {music['name']}", callback_data=f"music__{musics.index(music)}"))

        markup.add(InlineKeyboardButton(text="➕ Добавить ресурс", callback_data=f"add_music"))

        return markup

    @staticmethod
    def add_music(is_sources_need=True):
        markup = InlineKeyboardMarkup(row_width=1)
        b1 = InlineKeyboardButton(text=f"{resource_format_smile['radio']}Радио", callback_data="radio")
        b2 = InlineKeyboardButton(text=f'{resource_format_smile["radio"]}Top-Radio', callback_data="top_radio")
        # b3 = InlineKeyboardButton(text=f"{resource_format_smile['youtube']}YouTube", callback_data="youtube")
        # b4 = InlineKeyboardButton(text=f"{resource_format_smile['youtube_live']}YouTube LIVE", callback_data="youtube_live")
        b5 = InlineKeyboardButton(text=f"{resource_format_smile['my_audio']}Моя музыка", callback_data="my_music")
        b6 = InlineKeyboardButton(text=f"{resource_format_smile['twitch']}Twitch", callback_data="twitch")
        b7 = InlineKeyboardButton(text=f"{resource_format_smile['iptv']}IpTV", callback_data="iptv")
        b8 = InlineKeyboardButton(text=f"{resource_format_smile['other']}Добавить свой поток", callback_data="other")
        b9 = InlineKeyboardButton(text="⬅ Назад", callback_data="my_audio")


        if is_sources_need:
            markup.add(b1, b2, b5, b6, b7, b8, b9)
        else:
            markup.add(
                InlineKeyboardButton(text="⬅ Назад", callback_data="add_music")
            )
        return markup

    @staticmethod
    def music_settings(sponsor=False):

        markup = InlineKeyboardMarkup()
        b1 = InlineKeyboardButton(text="Удалить", callback_data=f"delete_audio")
        b2 = InlineKeyboardButton(text="⬅ Назад", callback_data="my_audio")

        if sponsor:
            markup.add(b2)
        else:
            markup.add(b1, b2)

        return markup

    @staticmethod
    def back_to_library():

        markup = InlineKeyboardMarkup()
        b1 = InlineKeyboardButton(text="⬅ Назад", callback_data="my_audio")
        markup.add(b1)

        return markup

    @staticmethod
    def chat_efir(chat_index: int, regime: str):

        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(text=f"{'✅' if regime == 'SET' else ''} 🔩 Настраиваемый", callback_data=f"chat_regime_SET"),
                   InlineKeyboardButton(text="⚙", callback_data=f"chat_Settings_SET"))
        markup.add(InlineKeyboardButton(text=f"{'✅' if regime == 'CYCLE' else ''} ♾ Бесконечный", callback_data=f"chat_regime_CYCLE"),
                   InlineKeyboardButton(text="⚙", callback_data=f"chat_Settings_CYCLE"))

        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"chat__{chat_index}"))

        return markup

    @staticmethod
    def chat_Settings_CYCLE(musics: list):

        markup = InlineKeyboardMarkup()
        for music in musics:
            markup.add(InlineKeyboardButton(text=f"{resource_format_smile[music['type']]} {music['name']}", callback_data=f"chat_CYCLE_del_{musics.index(music)}"))

        markup.add(InlineKeyboardButton(text="➕ Добавить ресурс", callback_data=f"chat_CYCLE_add"))
        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"chat_efir"))

        return markup

    @staticmethod
    def chat_CYCLE_add(musics: list):

        markup = InlineKeyboardMarkup()

        for music in sponsored_musics:
            markup.add(InlineKeyboardButton(text=f"{resource_format_smile[music['type']]} {music['name']}", callback_data=f"chat_CYCLE_add_{music['id']}"))

        for music in musics:
            markup.add(InlineKeyboardButton(text=f"{resource_format_smile[music['type']]} {music['name']}", callback_data=f"chat_CYCLE_add_{musics.index(music)}"))

        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"chat_Settings_CYCLE"))

        return markup

    @staticmethod
    def chat_Settings_SET():

        markup = InlineKeyboardMarkup()
        for i in range(1, 25):
            markup.add(InlineKeyboardButton(text=f"{i}:00 по мск", callback_data=str(i)),
                       InlineKeyboardButton(text="⚙", callback_data=f"chat_Settings_SET_time_{i}"))

        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"chat_efir"))

        return markup

    @staticmethod
    def chat_Settings_SET_time(musics: list):

        markup = InlineKeyboardMarkup()
        for music in musics:
            markup.add(InlineKeyboardButton(text=f"{resource_format_smile[music['type']]} {music['name']}", callback_data=f"chat_Settings_SET_del_{musics.index(music)}"))

        markup.add(InlineKeyboardButton(text="➕ Добавить ресурс", callback_data=f"chat_Settings_SET_add"))
        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"chat_Settings_SET"))

        return markup

    @staticmethod
    def chat_Settings_SET_add(musics: list, time_index: int):

        markup = InlineKeyboardMarkup()

        for music in sponsored_musics:
            markup.add(InlineKeyboardButton(text=f"{resource_format_smile[music['type']]} {music['name']}", callback_data=f"chat_Settings_SET_add_{music['id']}"))

        for music in musics:
            markup.add(InlineKeyboardButton(text=f"{resource_format_smile[music['type']]} {music['name']}", callback_data=f"chat_Settings_SET_add_{musics.index(music)}"))

        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"chat_Settings_SET_time_{time_index}"))

        return markup


    @staticmethod
    def chat_admins(admins: list, chat_id: int):
        
        markup = InlineKeyboardMarkup(row_width=2)
        for admin in admins:
            markup.add(
                InlineKeyboardButton(text=admin['name'], callback_data='-'),
                InlineKeyboardButton(text='❌', callback_data=f"chat_admin_del_{admin['id']}")
            )

        markup.add(InlineKeyboardButton(text="➕ Добавить Админа", callback_data=f"chat_admin_add"))
        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"chat__{chat_id}"))

        return markup

    @staticmethod
    def chat_status(text_button: str, chat_id: int, admin: bool = False):

        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(text=text_button, callback_data=f"chat_run"))

        if admin:
            markup.add(InlineKeyboardButton(text="⛔ Удалить чат", callback_data=f"chat_delete"))

        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"chat__{chat_id}"))

        return markup

    @staticmethod
    def chat_delete():
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(text="⛔ Подтвердить Удаление", callback_data=f"chat_delete_commit"))
        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"chat_status"))

        return markup


    @staticmethod
    def my_profile():
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(text="Пополнить баланс FreeKassа", callback_data=f"add_balance_freekassa"))

        return markup


    @staticmethod
    def add_balance_freekassa():
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(text="Пополнить на 10$", callback_data=f"add_balance_freekassa_10"))
        markup.add(InlineKeyboardButton(text="Пополнить на 50$", callback_data=f"add_balance_freekassa_50"))
        markup.add(InlineKeyboardButton(text="Пополнить на 100$", callback_data=f"add_balance_freekassa_100"))
        markup.add(InlineKeyboardButton(text="Пополнить на 500$", callback_data=f"add_balance_freekassa_500"))
        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"my_profile"))

        return markup

    @staticmethod
    def add_balance_freekassa_(url: str, money: int):
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(text="Перейти", url=url))
        markup.add(InlineKeyboardButton(text="Я оплатил ✅", callback_data=f"freekassa_{money}_commit"))
        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"my_profile"))

        return markup

    @staticmethod
    def m222():
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(text="Подтвердить", callback_data=f"m222_commit"))

        return markup
    
    @staticmethod
    def mailFreeChannels():
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(text="Подтвердить", callback_data=f"mailFreeChannels_commit"))

        return markup
    
    @staticmethod
    def mailAllChannels():
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(text="Подтвердить", callback_data=f"mailAllChannels_commit"))

        return markup

    @staticmethod
    def add_balance_freekassa_commit(url: str, stars: str):
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(text="💶Freekassa", url=url))
        markup.add(InlineKeyboardButton(text="✨Telegram Stars", url=stars))
        markup.add(InlineKeyboardButton(text="⬅ Назад", callback_data=f"my_profile"))

        return markup


    @staticmethod
    def get_chats_for_subscribe():
        markup = InlineKeyboardMarkup()
        for i in chats_for_sub:
            markup.add(InlineKeyboardButton(text=i, url=f"t.me/{i[1:]}"))
        return markup
    

    @staticmethod
    def back_menu():
        
        markup = InlineKeyboardMarkup()
        for i in chats_for_sub:
            markup.add(InlineKeyboardButton(text="Меню", callback_data="menu"))
        return markup




