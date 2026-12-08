# Belajar Web Scraping dengan Python & BeautifulSoup

Proyek latihan web scraping menggunakan Python untuk mengambil data berita dari HTML statis, memprosesnya dengan `BeautifulSoup` dan `pandas`, lalu menyimpannya secara bertahap ke file Excel (`.xlsx`).

Fokus utama proyek ini adalah **Scraping Berita Kompas Nasional (`main.py` + `exel.py`)** dengan mekanisme *pagination* dan penyimpanan bertahap (*batching/append*) ke Excel.

---

## Struktur Proyek

```text
scrapping 1/
├── main.py                      # Scraper berita Kompas Nasional (batch + append Excel)
├── exel.py                      # Helper untuk menyimpan & append data ke file Excel
├── Panduan-Beautiful-Soup.pdf   # Referensi belajar BeautifulSoup
├── .gitignore                   # Daftar file/folder yang diabaikan oleh Git
└── README.md                    # Dokumentasi proyek
```

---

## Teknologi & Library

| Library | Kegunaan |
|---|---|
| `requests` | Mengirim HTTP `GET` request dan menjaga sesi dengan `requests.Session()` |
| `beautifulsoup4` | Parsing dokumen HTML dan mencari elemen menggunakan CSS selector |
| `lxml` | Parser HTML berkecepatan tinggi yang digunakan oleh BeautifulSoup |
| `pandas` | Mengubah data `list of dict` menjadi `DataFrame` sebelum diekspor |
| `openpyxl` | Engine untuk menulis dan melakukan *append* pada file `.xlsx` |

---

## Penjelasan Detail Setiap Script

### 1. `main.py` — Scraper Berita Kompas Nasional
- **Target URL**: `https://nasional.kompas.com/`
- **Konfigurasi utama**:
  - `MAX_ARTICLES = 30` — Batas maksimal artikel yang diambil.
  - `BATCH_SIZE = 20` — Data disimpan ke Excel setiap terkumpul 20 artikel.
  - `headers` — Mengirim `User-Agent: Mozilla/5.0` dan `timeout=15` detik.
- **Alur kerja**:
  1. Membuka halaman menggunakan `session.get(...)` dan memeriksa status HTTP dengan `response.raise_for_status()`.
  2. Mem-parsing HTML dengan `BeautifulSoup(response.text, "lxml")`.
  3. Mengambil setiap elemen berita pada `.articleItem`, lalu mengekstrak:
     - **Judul**: `h2.articleTitle`
     - **Tanggal**: `.articlePost-date`
     - **Kategori**: `.articlePost-subtitle`
     - **Link**: `.article-link` (atribut `href`)
  4. Memasukkan data ke `batch`. Setiap mencapai `BATCH_SIZE` (20 data), `save_to_excel(batch)` dipanggil lalu `batch` dikosongkan (`batch.clear()`).
  5. Mencari tautan halaman berikutnya lewat selector `.paging a[rel~="next"]`, menggabungkannya dengan `urljoin()`, lalu memberi jeda `time.sleep(1)` detik sebelum lanjut ke halaman berikutnya.
  6. Setelah loop selesai, sisa data yang masih ada di `batch` tetap disimpan ke Excel.
- **Output (`data-umum.xlsx`)**:
  Kolom yang dihasilkan: `id`, `judul`, `tanggal`, `kategori`, `link`.

### 2. `exel.py` — Helper Penyimpanan Excel (`save_to_excel`)
- Menyediakan fungsi `save_to_excel(data, filename="data-umum.xlsx")`.
- **Cara kerja**:
  - Jika `data` kosong, fungsi langsung berhenti (`return`).
  - Jika file `filename` **belum ada**, data langsung ditulis sebagai file Excel baru pada `Sheet1` lengkap dengan header kolom.
  - Jika file `filename` **sudah ada**, fungsi membuka file dengan `pd.ExcelWriter(..., engine="openpyxl", mode="a", if_sheet_exists="overlay")`, membaca posisi baris terakhir (`max_row`), lalu menambahkan baris baru di bawah data lama tanpa header (`header=False`) agar isi sebelumnya tidak tertimpa.

---

## Cara Instalasi & Menjalankan

### 1. Clone atau masuk ke folder proyek
```powershell
cd "d:\Coding\python\belajar scrapping\scrapping 1"
```

### 2. Buat & aktifkan Virtual Environment (opsional jika belum ada)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install semua dependency
```powershell
pip install requests beautifulsoup4 lxml pandas openpyxl
```

### 4. Jalankan script scraping
Jalankan perintah berikut (output tersimpan ke `data-umum.xlsx`):
```powershell
python main.py
```

---

## Kustomisasi Cepat

- **Mengubah jumlah data yang diambil**:
  Edit nilai `MAX_ARTICLES` di `main.py`.
- **Mengubah ukuran batch penyimpanan**:
  Edit `BATCH_SIZE` di `main.py` (misalnya `10`, `20`, atau `50`).
- **Mengubah nama file output Excel**:
  Panggil `save_to_excel(batch, filename="nama-file.xlsx")` di `main.py` atau ubah parameter default `filename` di `exel.py`.

---

## Catatan & Troubleshooting

- **Mode *Append* pada `data-umum.xlsx`**: Karena `exel.py` menambahkan baris baru di bawah data lama, menjalankan `main.py` berulang kali akan menggabungkan hasil scraping baru ke file yang sama. Hapus `data-umum.xlsx` terlebih dahulu jika ingin memulai dari file kosong.
- **File tidak bisa ditulis (`PermissionError`)**: Pastikan `data-umum.xlsx` sedang tidak terbuka di Microsoft Excel saat script dijalankan.
- **Hasil scraping kosong (`[]`)**: Struktur HTML website target mungkin berubah atau kontennya dimuat via JavaScript. Periksa ulang selector menggunakan **Inspect Element (F12)** di browser.
- **Etika scraping**: Selalu gunakan jeda antar request (`time.sleep`) dan patuhi aturan `robots.txt` website target.
