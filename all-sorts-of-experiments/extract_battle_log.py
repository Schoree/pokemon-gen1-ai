from pathlib import Path
from bs4 import BeautifulSoup

file_path = Path(f'C:\\Users\\Nutzer\\PycharmProjects\\pokemon-gen1-ai\\sample_html\\arx_md vs. Schorero - Showdown!.htm')

with open(file_path, "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

# Find the first div with both classes: inner and message-log
div = soup.find("div", class_="inner message-log")

result = [tag.text for tag in div]
for rr in result:
    print (rr)

# separate by turns:
turn_events = []
for line in result:
    if line[0:3] == 'Turn':
        turn_events = []
    elif line:
        turn_events.append(line)

