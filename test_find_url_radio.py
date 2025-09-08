import asyncio
from fun.edit import find_url_radio

async def test_find_url_radio():
    url = "https://pcradio.ru/radio/avtoradio"
    name, audio = await find_url_radio(url)
    print(f"Name: {name}, Audio: {audio}")

if __name__ == '__main__':
    asyncio.run(test_find_url_radio())

# import requests
# html = requests.get("https://pcradio.ru/radio/avtoradio").text
# from bs4 import BeautifulSoup

# soup = BeautifulSoup(html, "html.parser")

# print(soup.find('div', class_="station-title"))