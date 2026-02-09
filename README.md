# 📋 Aplikasi To-Do List (Manajemen Tugas)

Aplikasi desktop yang lengkap untuk manajemen tugas harian dengan antarmuka yang user-friendly.

## ✨ Fitur Utama

### 1. **Manajemen Tugas (Task Management)**
- ✅ **Membuat Tugas Baru**: Tambahkan tugas dengan judul, deskripsi, prioritas, dan tanggal jatuh tempo
- ✏️ **Edit Tugas**: Ubah detail tugas kapan saja
- 🗑️ **Hapus Tugas**: Hapus tugas yang tidak lagi diperlukan
- ✓ **Tandai Selesai**: Double-click pada tugas untuk menandai sebagai selesai/belum selesai

### 2. **Pengingat & Notifikasi (Reminders & Notifications)**
- 🔔 **Atur Pengingat**: Tentukan waktu pengingat untuk setiap tugas
- 📬 **Notifikasi Otomatis**: Menerima notifikasi pada waktu yang telah ditentukan
- 💬 **Pesan Kustom**: Tentukan pesan pengingat yang ingin ditampilkan

### 3. **Skala Prioritas (Priority Levels)**
- 🔴 **Mendesak** (Urgent): Tugas paling penting
- 🟠 **Tinggi** (High): Tugas penting
- 🟡 **Sedang** (Medium): Tugas biasa
- 🟢 **Rendah** (Low): Tugas dapat ditunda

### 4. **Tenggat Waktu & Kalender (Due Dates & Calendar View)**
- 📅 **Atur Tanggal Jatuh Tempo**: Tetapkan deadline untuk setiap tugas
- 📊 **Tampilkan Kalender**: Visualisasi semua tugas dalam 7 hari ke depan
- 📍 **Sortir Otomatis**: Tugas diurutkan berdasarkan prioritas dan tanggal jatuh tempo

### 5. **Subtugas (Subtasks/Checklists)**
- ➕ **Tambah Sub-Tugas**: Pecah tugas besar menjadi langkah-langkah kecil
- ☑️ **Track Progress**: Lihat persentase progres penyelesaian
- 🎯 **Checklist**: Tandai sub-tugas sesuai penyelesaian

## 🚀 Cara Menjalankan

### Persyaratan
- Python 3.7 atau lebih tinggi
- Tkinter (untuk versi GUI, opsional)

### Instalasi & Menjalankan

**Ada dua versi aplikasi yang tersedia:**

#### 1️⃣ **Versi CLI (Command Line Interface)** - Direkomendasikan untuk Dev Container
Versi ini bekerja di terminal/console tanpa memerlukan display server.

```bash
cd APLIKASI-TO-DO-LIST_AHZA-XI-F2
python todolist_cli.py
```

**Keuntungan CLI:**
- ✅ Berjalan tanpa memerlukan GUI/Display server
- ✅ Cocok untuk dev container, SSH, VPS
- ✅ Interface interaktif yang user-friendly
- ✅ Semua fitur tersedia dalam format menu

#### 2️⃣ **Versi GUI (Graphical User Interface)** - Untuk Desktop
Versi ini memiliki antarmuka grafis yang lebih canggih.

```bash
cd APLIKASI-TO-DO-LIST_AHZA-XI-F2
python todolist.py
```

**Keuntungan GUI:**
- 🎨 Antarmuka visual yang menarik
- 🖱️ Mudah digunakan dengan mouse/trackpad
- 📊 Layout yang terorganisir dengan panel kiri dan kanan
- 💅 Desain modern dengan warna dan emoji

**Catatan:** Versi GUI memerlukan display server. Jika Anda menggunakan dev container atau mencoba menjalankan via SSH, gunakan **Versi CLI** sebagai gantinya.

## 📖 Panduan Penggunaan

### 🖥️ Panduan untuk Versi CLI

Aplikasi CLI memiliki menu interaktif yang mudah digunakan:

```
1. 📋 Tampilkan Semua Tugas
2. ➕ Tambah Tugas Baru
3. ✏️  Edit Tugas
4. 🗑️  Hapus Tugas
5. ✓ Tandai Tugas Selesai/Belum Selesai
6. 👁️  Lihat Detail Tugas
7. ➕ Tambah Sub-Tugas
8. ☑️  Tandai Sub-Tugas Selesai
9. 🔔 Atur Pengingat
10. 📅 Tampilkan Kalender
11. 💾 Simpan Data
12. 📂 Muat Data
0. ❌ Keluar
```

Cukup ketik nomor menu yang ingin Anda pilih dan tekan Enter.

**Contoh penggunaan:**
1. Ketik `2` untuk menambah tugas baru
2. Masukkan judul tugas
3. Masukkan deskripsi (opsional)
4. Pilih prioritas (1-4)
5. Ketik tanggal jatuh tempo dalam format YYYY-MM-DD
6. Tugas baru Anda sudah terbuat!

### 🎨 Panduan untuk Versi GUI
1. Klik tombol **"+ Tugas Baru"**
2. Isi form dengan: Judul, Deskripsi, Prioritas, Tanggal jatuh tempo
3. Klik **"Simpan"**

### Mengedit Tugas
1. Pilih tugas dari daftar
2. Klik tombol **"✏️ Edit"**
3. Ubah detail tugas, klik **"Simpan"**

### Menghapus Tugas
1. Pilih tugas, klik **"🗑️ Hapus"**
2. Konfirmasi penghapusan

### Menandai Selesai
- Double-click pada tugas untuk toggle status

### Menambah Sub-Tugas
1. Pilih tugas, klik **"➕ Tambah Sub-Tugas"**
2. Masukkan judul, klik **"Simpan"**

### Mengatur Pengingat
1. Pilih tugas, klik **"🔔 Atur Pengingat"**
2. Tentukan waktu (HH:MM), klik **"Simpan"**

### Melihat Kalender
1. Klik **"📅 Tampilkan Kalender"** untuk melihat 7 hari ke depan

### Simpan & Muat
- **"💾 Simpan"**: Menyimpan tugas ke file `tasks.json`
- **"📂 Muat"**: Memuat tugas dari file

## � Struktur File

```
APLIKASI-TO-DO-LIST_AHZA-XI-F2/
├── todolist.py              # Aplikasi GUI (versi desktop)
├── todolist_cli.py          # Aplikasi CLI (versi command line)
├── tasks.json              # File penyimpanan data (dibuat otomatis)
└── README.md               # Dokumentasi
```

## �🛠️ Teknologi yang Digunakan

- **Python 3.7+**: Bahasa pemrograman utama
- **Tkinter**: Library GUI untuk antarmuka desktop
- **JSON**: Format penyimpanan data
- **Threading**: Untuk fitur pengingat otomatis

---

**Dibuat dengan ❤️ untuk memudahkan manajemen tugas harian Anda**