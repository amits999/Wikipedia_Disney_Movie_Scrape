import sys

import requests
from bs4 import BeautifulSoup as bs
from pandas.io.formats.format import return_docstring
from rich import print, traceback

traceback.install()

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
}

movie_wiki_url = "https://en.wikipedia.org/wiki/Hexed_"
response = requests.get(movie_wiki_url, headers=headers)

soup = bs(response.content, 'html.parser')
table_content = soup.find('table', attrs={'class': 'infobox vevent'})
if not table_content:
    sys.exit(0)

movie_info = {}
rows = table_content.find_all('tr')
if not rows:
    sys.exit(0)

for row in rows:

    movie_title = row.find('th', attrs={'class': 'infobox-above summary'})
    if movie_title:
        movie_info['Movie Name'] = movie_title.string

    val_list = []
    key = row.find('th')
    value = row.find('td')
    if value:
        ul = value.find('ul')
        if ul:
            for li in ul.find_all('li'):
                val_list.append(li.get_text(strip=True).replace('\xa0', ' '))

    if key:
        if val_list:
            movie_info[key.get_text(" ", strip=True).replace('\xa0', ' ')] = val_list
        elif value:
            movie_info[key.get_text(" ", strip=True).replace('\xa0', ' ')] = value.get_text(" ", strip=True).replace('\xa0', ' ')

print(movie_info)
