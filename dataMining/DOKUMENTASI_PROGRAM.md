# Dokumentasi Program Web Scraper Berita

## 1. Judul Program
Web Scraper Berita (Detik.com & Liputan6.com)

## 2. Deskripsi
Program Python ini dirancang untuk melakukan web scraping berita dari situs Detik.com dan Liputan6.com. Pengguna dapat memasukkan kata kunci serta rentang tanggal (mulai dan akhir) untuk memfilter berita yang diinginkan. Hasil scraping akan disimpan dalam format CSV terpisah untuk setiap media.

## 3. Fitur dan Spesifikasi Program
*   **Input Pengguna:**
    *   Meminta kata kunci untuk filter berita.
    *   Meminta tanggal mulai dan tanggal akhir dengan format DD/MM/YYYY.
    *   Validasi input tanggal (tidak kosong, format benar, tanggal mulai <= tanggal akhir, rentang maksimal 1 tahun).
    *   Memungkinkan pengguna memilih media yang akan di-scrape (Detik.com, Liputan6.com, atau Keduanya).
*   **Scraping Detik.com:**
    *   Mengambil judul berita, tanggal terbit, dan sumber berita.
    *   Memfilter berita yang judulnya mengandung kata kunci (case-insensitive).
    *   Menyimpan hasil ke `hasilDetik.csv`.
*   **Scraping Liputan6.com:**
    *   Mengambil judul berita, tanggal terbit, dan sumber berita.
    *   Memfilter berita yang judulnya mengandung kata kunci (case-insensitive).
    *   Menyimpan hasil ke `hasilLiputan6.csv`.
*   **Penyimpanan Hasil:**
    *   Menggunakan library `pandas` untuk menyimpan data ke file CSV.
    *   Setiap media memiliki file CSV terpisah (`hasilDetik.csv` dan `hasilLiputan6.csv`).
    *   Jika tidak ada berita yang cocok, akan menampilkan pesan informasi.
*   **Error Handling & Delay:**
    *   Menangani error koneksi (`requests.exceptions.RequestException`).
    *   Menangani error parsing HTML tanpa menghentikan seluruh proses.
    *   Menggunakan `time.sleep()` untuk jeda antar request guna menghindari overload server.
    *   Menangani `KeyboardInterrupt` untuk pembatalan program yang aman oleh pengguna.

## 4. Struktur File Program
Program ini terdiri dari tiga file Python untuk modularitas:

*   **`news_scraper.py` (Main Entry Point):**
    *   Berisi fungsi `get_user_input()` untuk interaksi dengan pengguna.
    *   Berisi fungsi `main()` yang mengorkestrasi proses scraping.
    *   Mengimpor fungsi scraping dari `detik_scraper.py` dan `liputan6_scraper.py`.

*   **`detik_scraper.py`:**
    *   Berisi fungsi `parse_indonesian_date()` untuk mengonversi format tanggal Indonesia.
    *   Berisi fungsi `scrape_detik()` yang spesifik untuk scraping Detik.com.

*   **`liputan6_scraper.py`:**
    *   Berisi fungsi `scrape_liputan6()` yang spesifik untuk scraping Liputan6.com.

## 5. Cara Menggunakan Program
1.  **Pastikan Python Terinstal:** Program ini membutuhkan Python 3.x.
2.  **Instal Dependencies:** Buka terminal atau command prompt, navigasi ke direktori tempat file-file ini disimpan, lalu jalankan perintah berikut untuk menginstal library yang dibutuhkan:
    ```bash
    pip install requests beautifulsoup4 pandas
    ```
3.  **Jalankan Program:** Dari terminal atau command prompt, jalankan file utama:
    ```bash
    python news_scraper.py
    ```
4.  **Ikuti Petunjuk:** Program akan meminta Anda untuk memasukkan kata kunci, tanggal mulai, tanggal akhir, dan pilihan media yang akan di-scrape.

## 6. Input Pengguna
*   **Kata Kunci:** Teks bebas untuk memfilter judul berita.
*   **Tanggal Mulai (DD/MM/YYYY):** Contoh: `01/01/2025`.
*   **Tanggal Akhir (DD/MM/YYYY):** Contoh: `31/01/2025`.
*   **Pilihan Media:**
    *   `1` untuk Detik.com
    *   `2` untuk Liputan6.com
    *   `3` untuk Keduanya

## 7. Output
Program akan menghasilkan satu atau dua file CSV di direktori yang sama, tergantung pilihan media Anda:
*   **`hasilDetik.csv`:** Berisi berita dari Detik.com.
*   **`hasilLiputan6.csv`:** Berisi berita dari Liputan6.com.

Setiap file CSV akan memiliki kolom:
*   `news`: Judul berita.
*   `keyword`: Kata kunci yang dimasukkan pengguna.
*   `media_date`: Tanggal terbit berita dalam format DD/MM/YYYY.
*   `source`: Sumber berita (misalnya, "Detik.com" atau "Liputan6.com").

## 8. Dependencies (Library Python)
*   `requests`
*   `beautifulsoup4` (bs4)
*   `pandas`
*   `datetime` (bawaan Python)
*   `re` (bawaan Python)
*   `time` (bawaan Python)
*   `sys` (bawaan Python)

## 9. Catatan Penting
*   **Penimpaan File CSV:** Jika Anda menjalankan program lebih dari sekali, file CSV yang sudah ada (`hasilDetik.csv`, `hasilLiputan6.csv`) akan **ditimpa** dengan data hasil scraping terbaru. Data lama akan hilang.
*   **Batasan Scraping:** Web scraping harus dilakukan secara bertanggung jawab. Penggunaan `time.sleep()` bertujuan untuk mengurangi beban pada server situs web. Penggunaan yang berlebihan atau tidak etis dapat menyebabkan IP Anda diblokir oleh situs web.
*   **Perubahan Struktur Situs:** Struktur HTML situs web dapat berubah sewaktu-waktu, yang dapat menyebabkan scraper tidak berfungsi dengan benar. Jika ini terjadi, selektor HTML di dalam fungsi `scrape_detik()` atau `scrape_liputan6()` perlu diperbarui.