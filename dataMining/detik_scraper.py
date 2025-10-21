import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import time

def parse_indonesian_date(date_string):
    """
    Konversi tanggal format Indonesia (misal: Senin, 20 Okt 2025 11:23 WIB)
    ke format DD/MM/YYYY.
    """
    month_map = {
        'Jan': '01', 'Feb': '02', 'Mar': '03', 'Apr': '04', 'Mei': '05', 'Jun': '06',
        'Jul': '07', 'Agu': '08', 'Sep': '09', 'Okt': '10', 'Nov': '11', 'Des': '12'
    }
    try:
        parts = date_string.split()
        day = parts[1]
        month = month_map[parts[2]]
        year = parts[3]
        return f"{day.zfill(2)}/{month}/{year}"
    except (IndexError, KeyError):
        return None

def scrape_detik(keyword, start_date, end_date):
    """
    Melakukan scraping berita dari Detik.com berdasarkan keyword dan rentang tanggal.
    """
    all_news = []
    current_date = end_date
    print("\nMemulai scraping Detik.com...")

    while current_date >= start_date:
        date_str = current_date.strftime("%Y/%m/%d")
        url = f"https://news.detik.com/indeks?date={date_str}"
        print(f"Scraping Detik.com untuk tanggal: {current_date.strftime('%d/%m/%Y')}")

        try:
            response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 '}, timeout=10)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error koneksi saat mengakses {url}: {e}")
            current_date -= timedelta(days=1)
            time.sleep(2)
            continue

        soup = BeautifulSoup(response.text, 'html.parser')
        articles = soup.find_all('article', class_='list-content__item')

        for article in articles:
            try:
                title_tag = article.find('h3', class_='media__title')
                
                if title_tag and title_tag.find('a'):
                    title = title_tag.find('a').get_text(strip=True)
                    
                    if keyword.lower() in title.lower():
                        date_info_tag = article.find('div', class_='media__date')
                        
                        if date_info_tag and date_info_tag.find('span'):
                            date_string = date_info_tag.find('span')['title']
                            formatted_date = parse_indonesian_date(date_string)
                            
                            if formatted_date:
                                all_news.append({
                                    'news': title,
                                    'keyword': keyword,
                                    'media_date': formatted_date,
                                    'source': 'Detik.com'
                                })
            except Exception as e:
                print(f"Error parsing artikel Detik: {e}")

        current_date -= timedelta(days=1)
        time.sleep(1) # Jeda antar request tanggal
    
    return all_news
