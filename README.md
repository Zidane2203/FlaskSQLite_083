# Perpustakaan Mini (Flask + SQLite)

Aplikasi web CRUD sederhana untuk mengelola daftar buku, dibuat dengan **Python Flask** dan
database **SQLite**. Dikembangkan dari modul praktikum Pertemuan 15 dengan beberapa peningkatan.

## Fitur
- Tampilkan daftar buku dalam bentuk kartu, buku terbaru di atas
- Tambah, ubah, dan hapus buku
- Pencarian berdasarkan judul atau penulis
- Validasi input (tidak boleh kosong, maksimal 100 karakter)
- Pesan notifikasi setelah setiap aksi
- Tampilan responsif (nyaman di laptop dan ponsel)
- Halaman 404 khusus

## Peningkatan dari modul
| Modul | Aplikasi ini |
|---|---|
| Hapus lewat link (method GET) | Hapus lewat tombol dengan method POST dan konfirmasi |
| Tidak ada validasi di server | Validasi di server dan di form |
| Pesan 404 berupa teks biasa | Halaman 404 bergaya sama dengan aplikasi |
| Tidak ada notifikasi | Pesan sukses dan gagal (flash message) |
| Tidak ada pencarian | Pencarian judul dan penulis |
| Template berdiri sendiri | Template turunan dari `base.html` |

## Struktur project
```
.
├── app.py
├── books.db            (dibuat otomatis saat aplikasi dijalankan)
├── static/
│   └── style.css
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── add.html
│   ├── edit.html
│   └── 404.html
├── requirements.txt
└── README.md
```

## Struktur tabel `books`
| Kolom | Tipe |
|---|---|
| id | INTEGER, PRIMARY KEY, AUTOINCREMENT |
| judul | VARCHAR(100), NOT NULL |
| penulis | VARCHAR(100), NOT NULL |

## Cara menjalankan
Membutuhkan Python 3.8 atau lebih baru.

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate      # Linux / macOS / Raspberry Pi
pip install flask
python app.py
```

Buka http://127.0.0.1:6001 di browser.
Dari perangkat lain dalam jaringan yang sama, buka `http://<IP-perangkat>:6001`
(lihat IP dengan `ipconfig` di Windows atau `hostname -I` di Linux).

## Daftar route
| Route | Method | Fungsi |
|---|---|---|
| `/` | GET | Daftar buku (opsional `?q=kata`) |
| `/add` | GET, POST | Form dan proses tambah buku |
| `/edit/<id>` | GET, POST | Form dan proses ubah buku |
| `/delete/<id>` | POST | Hapus buku |
