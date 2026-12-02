# DataMining — News Scraper

Kumpulan latihan web scraping berita dari Detik.com dan Liputan6.com menggunakan Python.

## Features

- Input kata kunci dan rentang tanggal.
- Pilihan scraping Detik, Liputan6, atau keduanya.
- Ekstraksi judul, tanggal publikasi, dan sumber berita.
- Ekspor hasil masing-masing media ke CSV.

## Run

```bash
cd dataMining
python -m pip install requests beautifulsoup4 pandas
python news_scraper.py
```

Program meminta kata kunci, tanggal awal dan akhir dalam format `DD/MM/YYYY`, serta sumber berita yang akan diproses.

## Files

- `dataMining/news_scraper.py` — entry point.
- `dataMining/detik_scraper.py` — scraper Detik.
- `dataMining/liputan6_scraper.py` — scraper Liputan6.
- `dataMining/DOKUMENTASI_PROGRAM.md` — dokumentasi rinci.
- `dataMining/hasilDetik.csv` dan `hasilLiputan6.csv` — hasil scraping yang tersimpan di repository.

Gunakan request secara wajar dan patuhi ketentuan akses masing-masing situs.
