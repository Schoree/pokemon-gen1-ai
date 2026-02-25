from pathlib import Path
from bs4 import BeautifulSoup

file_path = Path(f'C:\\Users\\Erik\\Desktop\\pkmn-battle-log\\html.txt')

with open(file_path, "r", encoding="utf-8") as f:
    print(f)
    soup = BeautifulSoup(f, "html.parser")
    print(soup)

# Find the first div with both classes: inner and message-log
div = soup.find("div", class_="inner message-log")

result = [tag.text for tag in div]
