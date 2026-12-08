# Sistem Informasi Pemesanan Lapangan Olahraga (Polyglot Persistence)

Implementasi basis data hibrida menggunakan **MySQL** (`db_lapangan_olahraga`) dan **MongoDB** (`db_lapangan_olahraga_nosql`) yang diintegrasikan dengan **Python** untuk studi kasus penyewaan lapangan futsal dan badminton.

## Struktur File
- `config.py` : Modul koneksi aman ke MySQL dan MongoDB menggunakan *environment variables*.
- `main.py` : Program utama pengambilan dan penggabungan data transaksi (MySQL) dengan ulasan & log status (MongoDB).
- `test_pengujian.py` : Skrip pengujian 11 skenario fungsional CRUD dan integrasi.
- `requirements.txt` : Daftar pustaka Python (`mysql-connector-python`, `pymongo`, `python-dotenv`).
- `.env.example` : Template konfigurasi koneksi database.

## Cara Menjalankan
1. Salin `.env.example` menjadi `.env` dan sesuaikan kredensial lokal.
2. Instal dependensi: `pip install -r requirements.txt`
3. Jalankan program integrasi: `python main.py`
