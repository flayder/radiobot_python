from config import TOKEN
from aiogram import Bot
from create_bot import bot
import asyncio

# TOKEN = "6619074353:AAEF_zpBdHXmRRvCoth4CYB_qTPNlmB1dzg"

# bot = Bot(TOKEN)

async def is_bot_admin(chat_user_name: str):
    result = False
    try:
        member = await bot.get_chat_member(chat_user_name, TOKEN.split(":")[0])
        print(member)
        if member.status == "administrator":
            if member["can_manage_chat"] and member["can_invite_users"]:# and member["can_post_stories"] and member["can_edit_stories"] and member["can_delete_stories"]:
                if "can_post_messages" in member and "can_edit_messages" in member and "can_delete_messages" in member:
                    if member["can_post_messages"] and member["can_edit_messages"] and member["can_delete_messages"]:
                        result = True
                else:
                    result = True
    except Exception as er:
        print(er)
    print("is_bot_admin",result)
    return result

async def is_user_owner(chat_user_name: str, user_id):
    result = False
    try:
        member = await bot.get_chat_member(chat_user_name, user_id)
        # print(member)
        if member.status == "creator":
            result = True
    except Exception as er:
        print(er)
    # print("is_user_owner",result)
    return result

# async def get_chat_name(chat_user_name):
#     result = None
#     try:
#         chat = await bot.get_chat(chat_user_name)
#         if chat.username is not None:
#             result = chat.username
#         elif 
#             result = chat.title
#         print(chat.username, chat.title)
#     except Exception as er:
#         print(er)

async def is_retranslate_url_from_chat(chat_user_name, retranslate_url):
    result = False
    try:
        chat = await bot.get_chat(chat_user_name)
        # print(chat)
        if (retranslate_url.split("/")[-1].split(":")[0]) in str(chat.id):
            result = True
    except Exception as er:
        print(er)
    # print("is_retranslate_url_from_chat",result)
    return result

async def main():
    loop = asyncio.get_event_loop()    
    # loop.run_until_complete(await is_user_owner("-1002105536306", 680553152))
    
    loop.run_until_complete(await is_bot_admin("@r1e1w1q1"))
    # loop.run_until_complete(await is_bot_admin("-1002059614414"))
    # loop.run_until_complete(await is_bot_admin("-1002028218617"))
    # loop.run_until_complete(await is_bot_admin("-1002086896330"))

    # loop.run_until_complete(await get_chat_name("-1002105536306"))#, "rtmps://dc4-1.rtmp.t.me/s/2105536306:0W4vuZKH3vUeWDpOMuEW1Q"))
    # loop.run_until_complete(await get_chat_name("-1002029678668"))#, "rtmps://dc4-1.rtmp.t.me/s/2105536306:0W4vuZKH3vUeWDpOMuEW1Q"))
    # loop.close()
    await asyncio.sleep(10)

if __name__ == "__main__":
    asyncio.run(main())
    # is_bot_admin("bmapr")
