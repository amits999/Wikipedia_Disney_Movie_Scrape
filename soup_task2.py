import requests
from bs4 import BeautifulSoup as bs
from rich import print, traceback

traceback.install()

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
}

movie_wiki_url = "https://en.wikipedia.org/wiki/List_of_Walt_Disney_Pictures_films"
response = requests.get(movie_wiki_url, headers=headers)

soup = bs(response.content, 'html.parser')

all_tables = soup.find_all('table', attrs={'class': 'wikitable sortable'})
print(len(all_tables))
movies_details = []
for table in all_tables:
    trows = table.find('tbody').find_all('tr')
    for tr in trows:
        movie_detail = {}
        tds = tr.find_all('td')
        for index, td in enumerate(tds):
            if index == 0:
                movie_detail['release_date'] = td.get_text().strip()
            if index == 1:
                movie_detail['Name'] = td.get_text().strip()
                link = td.find('a')
                if link:
                    movie_detail['link'] = link.get('href')
            if index == 2:
                movie_detail['Notes'] = td.get_text().strip()

        if movie_detail and 'link' in movie_detail:
            movies_details.append(movie_detail)

# print(movies_details)
movies_data = []
BASE_URL = 'https://en.wikipedia.org'
for detail in movies_details:
    movie_url = detail['link']
    movie_url = BASE_URL + movie_url
    print(movie_url)
    response = requests.get(movie_url, headers=headers)

    soup = bs(response.content, 'html.parser')
    table_content = soup.find('table', attrs={'class': 'infobox'})
    if not table_content:
        continue

    movie_info = {}
    rows = table_content.find_all('tr')
    if not rows:
        continue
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
                movie_info[key.get_text(" ", strip=True).replace('\xa0', ' ')] = value.get_text(" ",
                                                                                                strip=True).replace(
                    '\xa0', ' ')

    movies_data.append(movie_info)

import json
json.dump(movies_data, open('movies_data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=4)
print(len(movies_data))