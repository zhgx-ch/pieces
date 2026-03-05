import requests
from bs4 import BeautifulSoup
import time

headers = {
    "User-Agent": "Mozilla/5.0"
}

def get_chapter(url):
    res = requests.get(url, headers=headers)
    res.encoding = res.apparent_encoding
    soup = BeautifulSoup(res.text, 'lxml')
    content = soup.find('div', id='content').get_text(separator='\n')
    return content

def main():
    catalog_url = 'http://www.xbiqugu.la/10/10566/'  # 替换为小说目录页
    res = requests.get(catalog_url, headers=headers)
    soup = BeautifulSoup(res.text, 'lxml')
    links = [a['href'] for a in soup.select('#list dd a')]

    with open('novel_2.txt', 'w', encoding='utf-8') as f:
        for link in links:
            chapter_url = 'http://www.xbiquge.la' + link
            f.write(get_chapter(chapter_url))
            f.write('\n\n')
            time.sleep(1)  # 避免被封

if __name__ == '__main__':
    main()