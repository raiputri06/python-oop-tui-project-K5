# Rentify – Sistem Rental Kendaraan

Aplikasi **Text-based User Interface (TUI)** untuk mengelola penyewaan kendaraan berbasis Python. Rentify dibuat sebagai proyek Ujian Akhir Semester mata kuliah Pemrograman Berorientasi Objek (PBO).

Aplikasi ini membantu pengelolaan data kendaraan dan pelanggan, pembuatan penyewaan, perhitungan biaya sewa dan asuransi, serta proses pengembalian kendaraan. Data disimpan menggunakan SQLite sehingga aplikasi tidak memerlukan server database terpisah.

## Daftar Isi

- [Fitur Aplikasi](#fitur-aplikasi)
- [Teknologi yang Digunakan](#teknologi-yang-digunakan)
- [Struktur Proyek](#struktur-proyek)
- [Desain dan Hubungan Antar-Class](#desain-dan-hubungan-antar-class)
- [Penerapan Konsep OOP](#penerapan-konsep-oop)
- [Struktur Basis Data](#struktur-basis-data)
- [Instalasi dan Menjalankan Aplikasi](#instalasi-dan-menjalankan-aplikasi)
- [Menjalankan Pengujian](#menjalankan-pengujian)
- [Tampilan Aplikasi](#tampilan-aplikasi)
- [Pembagian Tugas Kelompok](#pembagian-tugas-kelompok)

## Fitur Aplikasi

### 1. Pengelolaan kendaraan

- Menambahkan data kendaraan.
- Menampilkan daftar kendaraan.
- Mengubah data kendaraan.
- Menghapus data kendaraan.
- Menampilkan dan mengelola status ketersediaan kendaraan.
- Mendukung jenis kendaraan Mobil, Motor, dan Van.

### 2. Pengelolaan pelanggan

- Menambahkan data pelanggan.
- Menampilkan daftar pelanggan.
- Mencari pelanggan.
- Melihat detail pelanggan.
- Mengubah data pelanggan.
- Menghapus data pelanggan.
- Memvalidasi nama dan nomor telepon pelanggan.

### 3. Pengelolaan penyewaan

- Menampilkan daftar penyewaan.
- Membuat penyewaan dengan memilih kendaraan dan pelanggan yang tersedia.
- Menghitung biaya sewa berdasarkan tarif harian dan lama penyewaan.
- Menghitung biaya asuransi untuk kendaraan yang mendukung asuransi.
- Menampilkan estimasi tagihan.
- Memproses pengembalian kendaraan.
- Menghitung denda keterlambatan berdasarkan jumlah hari terlambat dan tarif denda per hari.
- Memperbarui status penyewaan menjadi selesai setelah kendaraan dikembalikan.

## Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| SQLite (`sqlite3`) | Menyimpan data kendaraan, pelanggan, dan penyewaan |
| Rich | Membuat tampilan TUI berupa panel, tabel, dan input interaktif |
| `unittest` | Menjalankan pengujian unit |

## Struktur Proyek

```text
UAS/
├── docs/
│   ├── class-diagram.dot
│   └── class-diagram.png
├── rentify/
│   ├── __init__.py
│   ├── __main__.py
│   ├── database/
│   │   └── koneksi.py
│   ├── exceptions/
│   │   └── kesalahan.py
│   ├── models/
│   │   ├── asuransi_mixin.py
│   │   ├── kendaraan.py
│   │   ├── mobil.py
│   │   ├── motor.py
│   │   ├── van.py
│   │   ├── pelanggan.py
│   │   ├── penyewaan.py
│   │   └── tagihan.py
│   ├── repositories/
│   │   ├── kendaraan_repository.py
│   │   ├── pelanggan_repository.py
│   │   └── penyewaan_repository.py
│   ├── services/
│   │   ├── kendaraan_service.py
│   │   ├── pelanggan_service.py
│   │   └── penyewaan_service.py
│   └── views/
│       ├── kendaraan_view.py
│       ├── menu.py
│       ├── pelanggan_view.py
│       └── penyewaan_view.py
├── test_rentify.py
├── requirements.txt
├── .gitignore
└── README.md
```

**Keterangan setiap layer:**

- `models/`: mendefinisikan objek dan aturan data aplikasi, seperti kendaraan, pelanggan, penyewaan, dan tagihan.
- `views/`: menangani tampilan terminal, menu, tabel, serta input dari pengguna menggunakan Rich.
- `services/`: menangani alur dan aturan bisnis sebelum data diteruskan ke repository.
- `repositories/`: menangani operasi penyimpanan dan pengambilan data melalui query SQL.
- `database/`: mengatur koneksi SQLite dan inisialisasi tabel.
- `exceptions/`: menyediakan custom exception untuk kesalahan pada proses rental.
- `__main__.py`: menginisialisasi service dan view serta menjalankan menu utama aplikasi.

## Desain dan Hubungan Antar-Class

Aplikasi menggunakan pemisahan tanggung jawab menjadi beberapa layer. Secara umum, alur permintaan pengguna adalah:

```text
Pengguna
   │
   ▼
View (Rich TUI)
   │
   ▼
Service (aturan bisnis)
   │
   ▼
Repository (query SQL)
   │
   ▼
SQLite Database
```

Model digunakan oleh service dan repository untuk merepresentasikan data aplikasi. Custom exception digunakan untuk menyampaikan kesalahan atau kondisi yang tidak valid.

### Daftar class dan tanggung jawab

| Class | Tanggung jawab dan hubungan |
|---|---|
| `Kendaraan` | Abstract base class untuk jenis kendaraan. Menyimpan atribut umum dan mendefinisikan method abstrak `informasi_kendaraan()`. |
| `Mobil` | Turunan `Kendaraan` dan menggunakan `AsuransiMixin`; menyimpan jumlah kursi serta mengimplementasikan informasi kendaraan. |
| `Motor` | Turunan `Kendaraan`; menyimpan jenis motor serta mengimplementasikan informasi kendaraan. |
| `Van` | Turunan `Kendaraan` dan menggunakan `AsuransiMixin`; menyimpan kapasitas penumpang serta mengimplementasikan informasi kendaraan. |
| `AsuransiMixin` | Menyediakan perhitungan biaya asuransi sebesar 5% dari tarif harian dikalikan lama sewa. |
| `Pelanggan` | Merepresentasikan data pelanggan dan melakukan validasi nama serta nomor telepon. |
| `Penyewaan` | Menghubungkan objek pelanggan dan kendaraan, mengatur status penyewaan, serta menyimpan tagihan. |
| `Tagihan` | Menghitung total biaya sewa dan asuransi serta memformat nominal Rupiah. |
| `KoneksiDatabase` | Membuat koneksi SQLite dan memastikan tabel tersedia. |
| `KendaraanRepository` | Menyediakan operasi tambah, baca, cari, ubah, hapus, dan perubahan status kendaraan. |
| `PelangganRepository` | Menyediakan operasi tambah, baca, cari, ubah, dan hapus pelanggan. |
| `PenyewaanRepository` | Menyediakan operasi tambah, baca, cari, ubah, hapus, dan perubahan status penyewaan. |
| `KendaraanService` | Mengelola aturan bisnis pengelolaan kendaraan. |
| `PelangganService` | Mengelola aturan bisnis pengelolaan pelanggan dan pembuatan ID pelanggan. |
| `PenyewaanService` | Mengelola proses penyewaan, perhitungan tagihan, dan pengembalian kendaraan. |
| `KendaraanView` | Menampilkan menu dan mengelola input untuk fitur kendaraan. |
| `PelangganView` | Menampilkan menu dan mengelola input untuk fitur pelanggan. |
| `PenyewaanView` | Menampilkan menu penyewaan, estimasi tagihan, dan proses pengembalian. |

Diagram class tersedia pada file `docs/class-diagram.png`.

![Class Diagram Rentify](docs/class-diagram.png)

## Penerapan Konsep OOP

### 1. Encapsulation (Enkapsulasi)

Enkapsulasi diterapkan dengan membatasi akses langsung terhadap atribut objek. Contohnya, class `Kendaraan` menggunakan atribut seperti `__merek` dan `__tarif_harian`, kemudian menyediakan property untuk membaca dan mengubah nilainya. Setter melakukan validasi agar nilai yang disimpan sesuai aturan.

Class `Pelanggan`, `Penyewaan`, dan `Tagihan` juga menggunakan atribut private serta property untuk mengatur akses data.

### 2. Inheritance (Pewarisan)

Class `Mobil`, `Motor`, dan `Van` mewarisi atribut serta perilaku umum dari class `Kendaraan`. Dengan demikian, ketiga jenis kendaraan memiliki data dasar yang sama, tetapi dapat memiliki atribut khusus masing-masing.

`Mobil` dan `Van` juga menggunakan `AsuransiMixin` untuk memperoleh kemampuan menghitung biaya asuransi.

### 3. Polymorphism (Polimorfisme)

Polimorfisme diterapkan melalui method overriding pada method `informasi_kendaraan()`. Class `Mobil`, `Motor`, dan `Van` mengimplementasikan method tersebut dengan informasi yang berbeda sesuai jenis kendaraannya.

### 4. Abstraction (Abstraksi)

Class `Kendaraan` menggunakan `ABC` dan `@abstractmethod`. Method `informasi_kendaraan()` wajib diimplementasikan oleh class turunan sehingga class kendaraan memiliki kontrak perilaku yang sama.

## Struktur Basis Data

Rentify menggunakan SQLite dengan tiga tabel utama.

### 1. Tabel `kendaraan`

| Kolom | Tipe | Keterangan |
|---|---|---|
| `nomor_polisi` | TEXT | Primary key kendaraan |
| `merek` | TEXT | Merek kendaraan |
| `tarif_harian` | INTEGER | Tarif sewa per hari, harus lebih dari 0 |
| `jenis_kendaraan` | TEXT | Jenis kendaraan: Mobil, Motor, atau Van |
| `detail_jenis` | TEXT | Detail sesuai jenis kendaraan |
| `status` | TEXT | Status kendaraan: Tersedia atau Disewa |

### 2. Tabel `pelanggan`

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id_pelanggan` | TEXT | Primary key pelanggan |
| `nama` | TEXT | Nama pelanggan |
| `nomor_telepon` | TEXT | Nomor telepon pelanggan |

### 3. Tabel `penyewaan`

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id_penyewaan` | TEXT | Primary key penyewaan |
| `nomor_polisi` | TEXT | Foreign key ke `kendaraan.nomor_polisi` |
| `id_pelanggan` | TEXT | Foreign key ke `pelanggan.id_pelanggan` |
| `tanggal_sewa` | TEXT | Tanggal penyewaan |
| `tanggal_pengembalian` | TEXT | Tanggal pengembalian; dapat kosong |
| `lama_sewa` | INTEGER | Lama sewa dalam hari, harus lebih dari 0 |
| `biaya_sewa` | INTEGER | Biaya sewa |
| `biaya_asuransi` | INTEGER | Biaya asuransi |
| `total_biaya` | INTEGER | Total biaya penyewaan |
| `status` | TEXT | Status penyewaan: Aktif atau Selesai |

Relasi tabel:

- Satu kendaraan dapat tercatat pada beberapa data penyewaan dari waktu ke waktu.
- Satu pelanggan dapat memiliki beberapa data penyewaan.
- Setiap data penyewaan terhubung ke satu kendaraan dan satu pelanggan melalui foreign key.

Database `rentify.db` akan dibuat dan tabel akan diinisialisasi secara otomatis ketika aplikasi dijalankan apabila file database belum tersedia.

## Instalasi dan Menjalankan Aplikasi

### Persyaratan

- Python 3.10 atau lebih baru.
- pip.
- Terminal seperti Command Prompt, PowerShell, atau terminal Visual Studio Code.

### 1. Clone repository

```bash
git clone <URL_REPOSITORY_GITHUB>
cd <NAMA_FOLDER_REPOSITORY>
```

Ganti `<URL_REPOSITORY_GITHUB>` dengan URL repository kelompok.

### 2. Buat dan aktifkan virtual environment

Windows PowerShell atau Command Prompt:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS atau Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependency

```bash
pip install -r requirements.txt
```

SQLite (`sqlite3`) sudah termasuk dalam standard library Python sehingga tidak perlu di-install melalui pip.

### 4. Jalankan aplikasi

Jalankan perintah berikut dari folder utama repository, yaitu folder yang berisi folder `rentify`:

```bash
python -m rentify
```

Setelah dijalankan, menu utama Rentify akan ditampilkan pada terminal. Pilih menu sesuai fitur yang ingin digunakan. Pilih `0` untuk keluar dari aplikasi.

## Menjalankan Pengujian

Pengujian unit menggunakan module `unittest` bawaan Python. Jalankan dari folder utama repository:

```bash
python -m unittest -v
```

Pengujian yang tersedia mencakup pembuatan objek mobil, motor, dan van; data pelanggan; proses penyewaan dan pengembalian; perhitungan asuransi; perhitungan tagihan; validasi data; serta format Rupiah.

## Tampilan Aplikasi

Tambahkan screenshot aktual aplikasi pada bagian ini sebelum repository dikumpulkan. Simpan gambar di folder `docs/screenshots/`, kemudian sesuaikan nama file pada tautan gambar berikut.

### Menu utama

![Menu Utama Rentify](docs/screenshots/menu-utama.png)

### Pengelolaan kendaraan

![Menu Kendaraan Rentify](docs/screenshots/menu-kendaraan.png)

### Pengelolaan pelanggan

![Menu Pelanggan Rentify](docs/screenshots/menu-pelanggan.png)

### Proses penyewaan dan tagihan

![Proses Penyewaan Rentify](docs/screenshots/penyewaan.png)

### Pengembalian kendaraan

![Pengembalian Kendaraan Rentify](docs/screenshots/pengembalian.png)

> Catatan: gambar pada bagian ini merupakan lokasi yang perlu diisi dengan screenshot hasil aplikasi yang sebenarnya. Pastikan file gambar sudah ditambahkan ke repository agar tampil di GitHub.

## Pembagian Tugas Kelompok

Proyek Rentify dikerjakan oleh tiga anggota Kelompok 5. Pembagian tugas dilakukan berdasarkan layer dan tanggung jawab utama dalam pengembangan aplikasi sebagai berikut.

| No. | Nama Anggota | Jobdesk | Tanggung Jawab |
|---|---|---|---|
| 1 | **Ni Rai Putri Novianti** | **Database & Repository** | Membuat dan mengelola koneksi database SQLite; merancang serta menginisialisasi tabel dan relasi; mengembangkan repository kendaraan, pelanggan, dan penyewaan; mengimplementasikan operasi CRUD menggunakan parameterized query; serta menangani transaksi dan akses data. |
| 2 | **Devi** | **Model & OOP** | Mengembangkan class model kendaraan, pelanggan, penyewaan, dan tagihan; menyusun hubungan antar-class; menerapkan encapsulation, inheritance, polymorphism melalui method overriding, dan abstraction menggunakan ABC serta `@abstractmethod`; serta mendukung penerapan mixin dan validasi pada model. |
| 3 | **Citra** | **Service & TUI** | Mengembangkan service kendaraan, pelanggan, dan penyewaan untuk mengatur alur serta aturan bisnis; menghubungkan service dengan repository; membangun tampilan TUI menggunakan library Rich; serta mengelola menu, input, tabel, dan keluaran aplikasi. |

Setiap anggota bertanggung jawab terhadap bagian utama yang dikerjakan dan berkolaborasi dalam proses integrasi, pengujian, serta penyempurnaan aplikasi Rentify.

### Identitas Anggota

| Nama Anggota | NIM |
|---|---|
| Ni Rai Putri Novianti | 2501010008 |
| Devi | 2501010027|
| Citra | 2501010026 |

---

**Proyek UAS Pemrograman Berorientasi Objek**  
**Kelompok 5 – Kelas SI23C0702 PAGI1**
