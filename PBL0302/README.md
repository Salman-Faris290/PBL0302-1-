# 🚗 Car Data CRUD — Flask + Peewee + SQLite

Aplikasi CRUD data mobil menggunakan **Flask** sebagai web framework, **Peewee ORM** sebagai ORM, dan **SQLite** (`carsweb.db`) sebagai database engine.

## 📁 Struktur Folder

```
car-crud-flask/
├── app.py               # Main Flask application
├── carsweb.db           # SQLite database (dari repo c003-monolith)
├── requirements.txt
├── templates/
│   ├── base.html        # Layout utama (Bootstrap 5)
│   ├── index.html       # Dashboard / Home
│   ├── create.html      # Form tambah mobil (CREATE)
│   ├── read.html        # Tabel daftar mobil (READ)
│   ├── update.html      # Form edit mobil (UPDATE)
│   └── detail.html      # Halaman detail mobil
└── README.md
```

## ⚙️ Instalasi & Menjalankan

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Jalankan aplikasi
python app.py
```

Akses di browser: **http://localhost:5010**

## 🔄 Fitur CRUD

| Operasi | Route | Method | Keterangan |
|---------|-------|--------|------------|
| **Create** | `/create` | GET/POST | Form tambah mobil baru |
| **Read** | `/read` | GET | Daftar semua mobil + search |
| **Update** | `/update/<id>` | GET/POST | Edit data mobil |
| **Delete** | `/delete/<id>` | POST | Hapus data mobil |
| **Detail** | `/detail/<id>` | GET | Detail satu mobil |

## 🗃️ Struktur Database

**Tabel: `tbcars`**

| Kolom | Tipe | Keterangan |
|-------|------|------------|
| `id` | INTEGER PK | Auto increment |
| `carname` | TEXT | Nama mobil |
| `carbrand` | TEXT | Merek mobil |
| `carmodel` | TEXT | Model/tipe |
| `carprice` | TEXT | Harga (juta) |

## 🛠️ Tech Stack

- **Framework**: Flask 3.x
- **ORM**: Peewee 3.x
- **Database**: SQLite (`carsweb.db`)
- **UI**: Bootstrap 5 + Bootstrap Icons
- **Source DB**: [hepidad/c003-monolith](https://github.com/hepidad/c003-monolith)
