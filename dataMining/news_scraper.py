
import pandas as pd
from datetime import datetime, timedelta
import sys

import detik_scraper
import liputan6_scraper

def get_user_input():
    """
    Menampilkan banner, meminta dan memvalidasi input dari pengguna.
    """
    print("=============================================")
    print("   Web Scraper Berita - Detik & Liputan6     ")
    print("=============================================")

    while True:
        keyword = input("Masukkan keyword berita yang ingin dicari: ").strip()
        if keyword:
            break
        print("Error: Keyword tidak boleh kosong.")

    while True:
        try:
            start_date_str = input("Masukkan tanggal mulai (DD/MM/YYYY): ").strip()
            end_date_str = input("Masukkan tanggal akhir (DD/MM/YYYY): ").strip()
            
            start_date = datetime.strptime(start_date_str, "%d/%m/%Y")
            end_date = datetime.strptime(end_date_str, "%d/%m/%Y")

            if start_date > end_date:
                print("Error: Tanggal mulai tidak boleh lebih besar dari tanggal akhir.")
            elif (end_date - start_date).days > 365:
                print("Error: Rentang tanggal tidak boleh lebih dari 1 tahun (365 hari).")
            else:
                break
        except ValueError:
            print("Error: Format tanggal salah. Harap gunakan format DD/MM/YYYY.")
    
    while True:
        print("\nWebsite yang akan di-scrape:")
        print("1. Detik.com")
        print("2. Liputan6.com")
        print("3. Keduanya")
        choice = input("Pilih (1/2/3): ").strip()
        if choice in ['1', '2', '3']:
            break
        print("Error: Pilihan tidak valid. Harap masukkan 1, 2, atau 3.")

    return keyword, start_date, end_date, choice

def main():
    """
    Fungsi utama untuk menjalankan keseluruhan program.
    """
    try:
        keyword, start_date, end_date, choice = get_user_input()
        
        detik_results = []
        liputan6_results = []

        if choice in ['1', '3']:
            detik_results = detik_scraper.scrape_detik(keyword, start_date, end_date)
            if detik_results:
                df_detik = pd.DataFrame(detik_results)
                df_detik.to_csv('hasilDetik.csv', index=False)
                print(f"\nSukses! {len(detik_results)} berita dari Detik.com disimpan ke hasilDetik.csv")
            else:
                print("\nInfo: Tidak ada berita yang cocok ditemukan di Detik.com untuk kriteria yang diberikan.")

        if choice in ['2', '3']:
            liputan6_results = liputan6_scraper.scrape_liputan6(keyword, start_date, end_date)
            if liputan6_results:
                df_liputan6 = pd.DataFrame(liputan6_results)
                df_liputan6.to_csv('hasilLiputan6.csv', index=False)
                print(f"\nSukses! {len(liputan6_results)} berita dari Liputan6.com disimpan ke hasilLiputan6.csv")
            else:
                print("\nInfo: Tidak ada berita yang cocok ditemukan di Liputan6.com untuk kriteria yang diberikan.")
        
        print("\nProses scraping selesai.")

    except KeyboardInterrupt:
        print("\nProses dibatalkan oleh pengguna. Keluar dari program.")
        sys.exit(0)
    except Exception as e:
        print(f"Terjadi error yang tidak terduga: {e}")

if __name__ == "__main__":
    main()
