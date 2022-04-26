import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time

class Crawler:
    def __init__(self, base_url, delay=1):
        self.base_url = base_url
        self.delay = delay
        self.visited = set()
        self.pages = []
    
    def fetch(self, url):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response.text
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    def parse(self, html):
        soup = BeautifulSoup(html, 'html.parser')
        title = soup.title.string if soup.title else ""
        links = [a.get('href') for a in soup.find_all('a', href=True)]
        return {'title': title, 'links': links}
    
    def crawl(self, url=None):
        if url is None:
            url = self.base_url
        
        if url in self.visited:
            return
        self.visited.add(url)
        
        html = self.fetch(url)
        if html:
            data = self.parse(html)
            self.pages.append({'url': url, 'title': data['title']})
            
            for link in data['links']:
                full_url = urljoin(url, link)
                if full_url.startswith(self.base_url):
                    time.sleep(self.delay)
                    self.crawl(full_url)
        
        return self.pages
