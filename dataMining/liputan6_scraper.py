import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import re
import time

def scrape_liputan6(keyword, start_date, end_date):
    """
    Melakukan scraping berita dari Liputan6.com berdasarkan keyword dan rentang tanggal.
    """
    all_news = []
    current_date = end_date
    print("\nMemulai scraping Liputan6.com...")

    while current_date >= start_date:
        # Liputan6.com index uses DD+Mon+YYYY format for date parameter, e.g., 21+Oct+2025
        date_param = current_date.strftime("%d+%b+%Y") 
        print(f"Scraping Liputan6.com untuk tanggal: {current_date.strftime('%d/%m/%Y')}")

        for page in range(1, 6): # Cek hingga 5 halaman
            url = f"https://www.liputan6.com/news/indeks?date={date_param}&page={page}"
            print(f"  - Halaman {page} ({url})...")

            try:
                response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 '}, timeout=10)
                response.raise_for_status()
            except requests.exceptions.RequestException as e:
                print(f"Error koneksi saat mengakses {url}: {e}")
                break # Stop pagination for this date if connection fails

            soup = BeautifulSoup(response.text, 'html.parser')
            articles = soup.find_all('article', class_='articles--rows--item') # Main article container

            if not articles:
                print("  - Tidak ada artikel lagi di halaman ini atau halaman tidak ditemukan.")
                break # No more articles on this page, or page doesn't exist

            found_articles_on_page = False
            for article_item in articles:
                try:
                    title_span = article_item.find('span', class_='articles--rows--item__title-link-text')
                    if title_span:
                        title = title_span.get_text(strip=True)

                        if keyword.lower() in title.lower():
                            link_tag = article_item.find('a', class_='articles--rows--item__title-link')
                            date_time_tag = article_item.find('time', class_='articles--rows--item__time')
                            
                            if link_tag and 'href' in link_tag.attrs and date_time_tag and 'datetime' in date_time_tag.attrs:
                                # Extract date from datetime attribute (e.g., 2025-10-21T18:30:19+07:00)
                                datetime_str = date_time_tag['datetime']
                                # Parse to datetime object and format to DD/MM/YYYY
                                formatted_date = datetime.fromisoformat(datetime_str).strftime("%d/%m/%Y")

                                all_news.append({
                                    'news': title,
                                    'keyword': keyword,
                                    'media_date': formatted_date,
                                    'source': 'Liputan6.com'
                                })
                                found_articles_on_page = True
                except Exception as e:
                    print(f"Error parsing artikel Liputan6: {e}")
            
            if not found_articles_on_page and page > 1: # If no articles found on subsequent pages, stop
                print("  - Tidak ada berita baru ditemukan di halaman ini, menghentikan pencarian halaman.")
                break

            time.sleep(1) # Jeda antar halaman

        current_date -= timedelta(days=1)
        time.sleep(1) # Jeda antar tanggal

    return all_news
