# PRD: Dashboard Penjualan Fuspek

## 1. Overview

**Masalah.** Fuspek menjual produk di Tokopedia, Shopee, dan toko offline. Untuk mengetahui omzet bulan ini, pemilik harus membuka dua dashboard marketplace dan mencocokkannya dengan catatan toko. Pemilik mengulang rekap yang sama saat membandingkan penjualan antarbulan atau menyiapkan laporan pajak.

**Tujuan utama**

- Mencatat penjualan dari ketiga channel di satu tempat.
- Melihat omzet dan jumlah transaksi hari ini serta bulan ini begitu dashboard dibuka.
- Membandingkan tren omzet per channel dan mengunduh laporan untuk periode pilihan.

**Pengguna.** Hanya pemilik Fuspek yang dapat masuk dan mengelola data penjualan.

**Ukuran keberhasilan**

- Pemilik dapat mencocokkan seluruh transaksi harian dari ketiga channel dengan catatan di aplikasi.
- Setelah login, pemilik langsung melihat ringkasan hari ini dan bulan ini tanpa mengatur filter.
- Pemilik dapat mengunduh laporan periode pilihan tanpa menghitung ulang. Jumlah transaksi dan omzet di CSV sama dengan yang tampil di laporan.

**Keputusan terbuka.** Zona waktu toko menentukan kapan hari dan bulan berganti. Pemilik perlu mengonfirmasinya. Usulan awal: grafik menampilkan 30 hari terakhir saat dashboard dibuka.

## 2. Requirements

### Fungsional

- FR-01: Pemilik dapat mencatat satu transaksi secara manual. Aplikasi menghitung total dari jumlah barang dan harga satuan.
- FR-02: Pemilik dapat melihat, memfilter, mencari, mengedit, dan menghapus transaksi.
- FR-03: Dashboard menampilkan omzet, jumlah transaksi, dan rincian per channel untuk hari ini dan bulan ini.
- FR-04: Pemilik dapat memilih periode grafik dan membandingkan tren omzet tiap channel atau melihat totalnya.
- FR-05: Pemilik dapat membuat laporan untuk rentang tanggal pilihan, lengkap dengan ringkasan, rekap per channel, dan rincian transaksi.
- FR-06: Pemilik dapat mengunduh CSV yang mengikuti periode dan filter laporan aktif.

### Non-fungsional

- NFR-01: Pemilik dapat mencatat penjualan dan mengunduh laporan tanpa pelatihan. Uji kedua tugas ini tanpa panduan.
- NFR-02: Transaksi tersimpan di database. Setelah browser ditutup dan pemilik masuk kembali, transaksi tetap ada.
- NFR-03: Dengan data dan filter yang sama, omzet dan jumlah transaksi di dashboard, laporan, dan CSV harus sama. Periksa kembali setelah transaksi diedit atau dihapus.
- NFR-04: Akses membutuhkan sesi login yang valid. Tanpa sesi, permintaan halaman, data transaksi, dan unduhan CSV tidak boleh mengungkap data penjualan.
- NFR-05: Aplikasi dan database dapat dijalankan lewat Docker Compose. Uji dengan menjalankan kedua container, masuk, lalu menyimpan dan membaca satu transaksi.

### Di luar cakupan versi awal

- Sinkronisasi otomatis atau integrasi API Tokopedia dan Shopee.
- Stok, pembelian, utang piutang, dan akuntansi lengkap.
- Aplikasi mobile native, banyak pengguna, dan pembagian peran.

## 3. Core Features

### 3.1 Catat penjualan (FR-01)

Tanggal awal mengikuti hari ini. Pemilik memilih Tokopedia, Shopee, atau Toko Offline, lalu mengisi nama produk, jumlah, dan harga satuan. Catatan bersifat opsional.

Jumlah harus berupa bilangan bulat positif. Harga satuan boleh nol. Aplikasi menampilkan `jumlah × harga satuan` saat pemilik mengetik. Server memeriksa input dan menghitung ulang total sebelum menyimpan.

**Kriteria penerimaan.** Dua barang seharga Rp50.000 per unit menghasilkan satu transaksi senilai Rp100.000. Transaksi langsung masuk ke daftar, ringkasan, dan grafik untuk periode terkait. Jika jumlah nol atau channel belum dipilih, aplikasi menandai kolom yang perlu diperbaiki dan tidak menyimpan transaksi.

### 3.2 Kelola transaksi (FR-02)

Tabel menampilkan transaksi terbaru dengan kolom tanggal, channel, produk, jumlah, dan total. Pemilik dapat menggabungkan filter tanggal dan channel dengan pencarian nama produk. Setiap baris memiliki aksi edit dan hapus. Penghapusan memerlukan konfirmasi.

**Kriteria penerimaan.** Jika pemilik mengubah jumlah dari dua menjadi satu pada contoh 3.1, omzet berkurang Rp50.000 dan jumlah transaksi tetap. Membatalkan penghapusan mempertahankan data. Setelah penghapusan dikonfirmasi, transaksi keluar dari daftar dan semua rekap terkait.

### 3.3 Ringkasan dashboard (FR-03)

Bagian atas dashboard menampilkan Omzet Hari Ini, Omzet Bulan Ini, Jumlah Transaksi Hari Ini, dan Jumlah Transaksi Bulan Ini. Rincian di bawahnya menunjukkan kontribusi tiap channel.

**Kriteria penerimaan.** Transaksi bertanggal kemarin yang masih dalam bulan berjalan hanya menambah ringkasan bulanan. Untuk periode yang sama, jumlah omzet ketiga channel sama dengan omzet keseluruhan.

### 3.4 Grafik tren penjualan (FR-04)

Grafik area atau garis menampilkan omzet harian untuk 7 hari, 30 hari, bulan ini, atau rentang kustom. Pemilik dapat memilih satu seri total atau satu seri untuk masing-masing channel. Tooltip menampilkan omzet dan jumlah transaksi pada tanggal yang disorot.

**Kriteria penerimaan.** Saat pemilik beralih dari tampilan per channel ke total, nilai total pada setiap tanggal sama dengan jumlah nilai ketiga channel pada tanggal tersebut.

### 3.5 Laporan per periode (FR-05)

Pemilik memilih tanggal mulai dan selesai. Halaman menampilkan total omzet, jumlah transaksi, rata-rata nilai transaksi, rekap per channel dengan baris total, dan tabel rincian. Rata-rata dihitung dari omzet dibagi jumlah transaksi.

**Kriteria penerimaan.** Untuk contoh uji dengan dua transaksi dalam periode pilihan, Rp100.000 dari Shopee dan Rp50.000 dari Toko Offline, laporan menampilkan omzet Rp150.000, dua transaksi, dan rata-rata Rp75.000. Transaksi di luar periode tidak ikut dihitung.

**Usulan untuk periode kosong.** Tampilkan omzet dan jumlah transaksi nol, serta keterangan “Belum ada transaksi” sebagai pengganti rata-rata.

### 3.6 Unduh laporan CSV (FR-06)

Tombol **Unduh CSV** mengunduh satu file di browser. Setiap baris transaksi berisi tanggal, channel, produk, jumlah, harga satuan, dan total. Baris rekap berada di akhir file. Nama file memuat rentang tanggal, misalnya `laporan-penjualan-fuspek-2025-01-01_s.d.-2025-01-31.csv`.

**Kriteria penerimaan.** Dengan data uji pada 3.5, file memuat kedua transaksi dan rekap Rp150.000. Jika periode diubah sehingga hanya transaksi Shopee yang masuk, file berikutnya memuat satu transaksi dan rekap Rp100.000.

### 3.7 Fondasi yang digunakan kembali (NFR-02, NFR-04, NFR-05)

Menurut brief, Starter Next JS sudah menyediakan kerangka aplikasi, koneksi PostgreSQL, autentikasi, dan konfigurasi Docker. Pekerjaan baru mencakup data channel dan penjualan, halaman transaksi, ringkasan, grafik, laporan, dan ekspor.

**Kriteria penerimaan.** Pemilik dapat memakai login bawaan, menyimpan transaksi, dan membacanya kembali setelah membuka ulang aplikasi. Akses langsung ke CSV tanpa sesi tidak mengembalikan data.

## 4. User Flow

### A. Lihat kondisi penjualan (3.3, 3.4, 3.7)

1. Pemilik membuka aplikasi dan login.
2. Dashboard menampilkan empat angka ringkasan, rincian channel, dan grafik.
3. Pemilik memilih periode lalu beralih antara total dan tampilan per channel.
4. Pemilik menyorot tanggal untuk melihat omzet dan jumlah transaksi.

### B. Catat penjualan baru (3.1)

1. Pemilik memilih **+ Catat Penjualan** dan memeriksa tanggal.
2. Pemilik memilih channel, mengisi produk, jumlah, serta harga satuan, lalu memeriksa total.
3. Pemilik memilih **Simpan**. Jika input tidak valid, pemilik memperbaiki kolom yang ditandai lalu mencoba lagi.
4. Setelah berhasil, transaksi muncul di daftar dan masuk ke perhitungan periode terkait.

### C. Perbaiki catatan (3.2)

1. Pemilik membuka Transaksi dan mempersempit daftar berdasarkan tanggal, channel, atau nama produk.
2. Pemilik memperbaiki transaksi lewat **Edit**, atau memilih **Hapus** dan mengonfirmasi.
3. Pemilik memeriksa daftar dan rekap yang telah diperbarui.

### D. Buat dan unduh laporan (3.5, 3.6)

1. Pemilik membuka Laporan dan memilih periode, misalnya 1 sampai 31 Januari 2025.
2. Pemilik memeriksa total, rekap per channel, dan rincian transaksi.
3. Pemilik memilih **Unduh CSV**. Browser mengunduh file untuk periode dan filter yang sama.

## 5. Architecture

Aplikasi berjalan dalam dua container: aplikasi Next.js dan database PostgreSQL. Browser mengirim permintaan ke server aplikasi. Server memeriksa sesi pemilik sebelum membaca atau mengubah data.

| Komponen | Tanggung jawab | Hubungan |
| --- | --- | --- |
| Antarmuka | Dashboard, Transaksi, Laporan, form, dan grafik | Mengirim input dan filter ke server |
| Server aplikasi | Validasi, perhitungan, agregasi, dan pembuatan CSV | Memakai identitas dari sesi dan mengakses database |
| Autentikasi bawaan | Login dan pemeriksaan sesi | Menentukan akun pemilik untuk setiap permintaan |
| Database | Menyimpan akun, channel, dan transaksi | Menyediakan data untuk daftar dan rekap |

```mermaid
flowchart LR
    Owner[Pemilik] --> Browser[Browser]
    Browser --> App[Next.js dan Node.js]
    App --> Auth[Autentikasi bawaan]
    App --> DB[PostgreSQL]
```

### Alur ekspor CSV

Server memakai aturan kueri yang sama untuk laporan dan ekspor. Jika sesi sudah berakhir, server menolak unduhan. Pemilik perlu masuk kembali sebelum mengulang ekspor.

```mermaid
sequenceDiagram
    participant B as Browser
    participant S as Server aplikasi
    participant A as Autentikasi
    participant D as PostgreSQL
    B->>S: Unduh CSV dengan periode dan filter aktif
    S->>A: Periksa sesi
    A-->>S: Identitas pemilik untuk sesi valid
    S->>D: Ambil transaksi pemilik sesuai filter laporan
    D-->>S: Transaksi yang cocok
    S-->>B: File CSV berisi rincian dan rekap
```

## 6. Database Schema

Satu akun pemilik dapat memiliki banyak transaksi. Setiap transaksi terkait dengan satu channel.

```mermaid
erDiagram
    users ||--o{ sales : mencatat
    channels ||--o{ sales : mengelompokkan
```

### `users`: akun pemilik

Tabel berasal dari fondasi autentikasi. Cocokkan nama dan tipe kolom dengan skema aktual sebelum membuat relasi baru.

| Field | Tipe dan batasan | Kegunaan |
| --- | --- | --- |
| `id` | PK, tipe mengikuti template | Identitas pemilik |
| `name` | varchar | Nama pemilik atau toko |
| `email` | varchar, unik | Login |
| `password_hash` | varchar | Kredensial yang dikelola autentikasi |
| `created_at` | timestamp | Waktu pembuatan akun |

### `channels`: daftar channel penjualan

| Field | Tipe dan batasan | Kegunaan |
| --- | --- | --- |
| `id` | serial, PK | Identitas channel |
| `name` | varchar, unik | Nama yang tampil di aplikasi |
| `type` | varchar | Marketplace atau offline |
| `is_active` | boolean | Penanda channel yang masih dipakai |
| `created_at` | timestamp | Waktu pembuatan |

Data awal: Tokopedia dan Shopee bertipe `marketplace`, Toko Offline bertipe `offline`.

### `sales`: satu baris per transaksi

| Field | Tipe dan batasan | Kegunaan |
| --- | --- | --- |
| `id` | serial, PK | Identitas transaksi |
| `user_id` | FK ke `users.id`, tipe sama dengan kunci asal | Pemilik transaksi |
| `channel_id` | int, FK ke `channels.id` | Channel penjualan |
| `sale_date` | date | Dasar filter, grafik, dan laporan |
| `product_name` | varchar | Nama produk |
| `quantity` | int, lebih dari 0 | Jumlah barang |
| `unit_price` | numeric(12,2), minimal 0 | Harga satuan |
| `total_amount` | numeric(14,2) | `quantity × unit_price` |
| `note` | text, opsional | Catatan pemilik |
| `created_at` | timestamp | Waktu pencatatan |
| `updated_at` | timestamp | Waktu perubahan terakhir |

**Catatan desain**

- Semua rekap memakai `sale_date` sebagai tanggal penjualan. `created_at` hanya mencatat waktu input.
- Server menghitung ulang `total_amount` saat menyimpan atau mengedit transaksi. Omzet adalah jumlah `total_amount`. Jumlah transaksi adalah jumlah baris `sales` yang cocok dengan filter.
- Grafik mengelompokkan data berdasarkan `sale_date` dan, untuk tampilan per channel, `channel_id`.
- Usulan indeks untuk filter: `sales(sale_date)`, `sales(channel_id)`, dan `sales(user_id)`.

## 7. Tech Stack

Brief menetapkan Starter Next JS v0.1.0 dari NgodingPakeAI sebagai fondasi. Pilihan pustaka grafik dan nama alat akses data perlu dikonfirmasi saat memeriksa proyek.

| Lapisan | Teknologi | Peran | Status |
| --- | --- | --- | --- |
| Frontend | Next.js, React, TypeScript | Dashboard, Transaksi, dan Laporan | Tetap |
| Tampilan | Tailwind CSS dan shadcn/ui | Form, tabel, kartu, dan dialog | Tetap |
| Grafik | Pustaka grafik React | Grafik area atau garis | Recharts sebagai kandidat |
| Backend | Node.js dan route handler Next.js | Validasi, agregasi, dan ekspor CSV | Tetap |
| Database | PostgreSQL | Akun, channel, dan transaksi | Tetap |
| Akses data | ORM atau query builder bawaan | Migrasi, pengisian data awal, dan kueri | Gunakan yang sudah terpasang |
| Autentikasi | Modul bawaan template | Sesi pemilik | Gunakan kembali |
| Deployment | Docker Compose | Container aplikasi dan PostgreSQL | Gunakan kembali |

### Prinsip Implementasi

- Pertahankan stack dan login bawaan. Tambahkan tabel serta data awal melalui mekanisme migrasi dan seed proyek.
- Gunakan satu definisi filter dan perhitungan untuk tampilan laporan dan file CSV. Buat file di server setelah memeriksa sesi pemilik.
