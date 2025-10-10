import requests
from bs4 import BeautifulSoup

class Crawler:
    def __init__(self, start_url):
        self.start_url = start_url
        self.visited = set()

    def crawl(self):
        # Placeholder for crawling logic
        print(f"Crawling: {self.start_url}")
        response = requests.get(self.start_url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            self.process_page(soup)
        else:
            print(f"Failed to retrieve {self.start_url}")

    def process_page(self, soup):
        # 페이지 제목 출력
        title = soup.title.string if soup.title else "No Title"
        print(f"Page Title: {title}")

        # 본문 텍스트 일부 출력 (예시)
        paragraphs = soup.find_all('p')
        for i, p in enumerate(paragraphs[:3]):  # 처음 3개 단락만 출력
            print(f"Paragraph {i+1}: {p.get_text(strip=True)}")

# Example usage
if __name__ == "__main__":
    url = "https://mapleland.gg/"
    crawler = Crawler(url)
    crawler.crawl()