# 🚀 PANDUAN CEPAT - Aplikasi To-Do List

## ⚡ Mulai Cepat dalam 30 Detik

### Langkah 1: Jalankan Aplikasi
```bash
cd /workspaces/APLIKASI-TO-DO-LIST_AHZA-XI-F2
python todolist_cli.py
```

### Langkah 2: Pilih Menu
Ketik angka sesuai menu yang ingin Anda lakukan:

| Angka | Menu | Deskripsi |
|-------|------|-----------|
| **1** | 📋 Tampilkan Semua Tugas | Lihat semua tugas Anda |
| **2** | ➕ Tambah Tugas Baru | Buat tugas baru |
| **3** | ✏️ Edit Tugas | Ubah tugas yang ada |
| **4** | 🗑️ Hapus Tugas | Hapus tugas |
| **5** | ✓ Tandai Selesai | Tandai tugas selesai/belum |
| **6** | 👁️ Lihat Detail | Lihat detail tugas lengkap |
| **7** | ➕ Tambah Sub-Tugas | Pecah tugas jadi sub-tugas |
| **8** | ☑️ Tandai Sub-Tugas | Tandai sub-tugas selesai |
| **9** | 🔔 Atur Pengingat | Set alarm/reminder |
| **10** | 📅 Tampilkan Kalender | Lihat jadwal 7 hari |
| **11** | 💾 Simpan Data | Simpan ke file |
| **12** | 📂 Muat Data | Muat dari file |
| **0** | ❌ Keluar | Keluar dari aplikasi |

## 📝 Contoh Praktis

### Contoh 1: Menambah Tugas Baru

```
Pilih menu (0-12): 2  ← Ketik 2 untuk tambah tugas

Judul tugas: Belajar Python  ← Input judul
Deskripsi (opsional): Belajar OOP dan Database  ← Input deskripsi
Prioritas:                   ← Pilih prioritas
  1. Rendah
  2. Sedang
  3. Tinggi
  4. Mendesak
Pilih prioritas (1-4) [default: 2]: 3  ← Ketik 3 untuk Tinggi
Tanggal jatuh tempo (YYYY-MM-DD) [opsional]: 2026-02-15  ← Input tanggal
```

### Contoh 2: Melihat Kalender

```
Pilih menu (0-12): 10  ← Ketik 10 untuk kalender

📅 KALENDER (7 HARI KE DEPAN)
============================================================
📌 MONDAY, 09 February 2026
   (Tidak ada tugas)

📌 TUESDAY, 10 February 2026
   ○ [Rendah] Olahraga

📌 WEDNESDAY, 11 February 2026
   (Tidak ada tugas)
...
```

### Contoh 3: Mengatur Pengingat

```
Pilih menu (0-12): 9  ← Ketik 9 untuk pengingat

📋 DAFTAR TUGAS
============================================================
1. ○ [Tinggi] Belajar Python  [0/2]
...

Nomor tugas untuk mengatur pengingat: 1  ← Pilih nomor tugas
Waktu pengingat (HH:MM) [contoh: 09:00]: 09:00  ← Input waktu
✅ Pengingat diatur untuk jam 09:00
```

## 🎯 Tips & Trik

### 💡 Tip 1: Format Tanggal
- Gunakan format: **YYYY-MM-DD** (tahun-bulan-hari)
- Contoh: `2026-02-15` untuk 15 Februari 2026
- Kosongkan jika tidak ingin menetapkan deadline

### 💡 Tip 2: Prioritas
- 🔴 **Mendesak**: Segera dikerjakan
- 🟠 **Tinggi**: Penting
- 🟡 **Sedang**: Normal
- 🟢 **Rendah**: Bisa ditunda

### 💡 Tip 3: Sub-Tugas
Gunakan untuk memecah proyek besar:
- Menu 7 → Tambah Sub-Tugas
- Menu 8 → Tandai Sub-Tugas Selesai

### 💡 Tip 4: Data Tersimpan Otomatis
- Data disimpan ke file `tasks.json` saat Anda keluar aplikasi
- Setiap kali membuka aplikasi, data akan dimuat otomatis
- Gunakan Menu 11 untuk simpan manual kapan saja

## 🔍 Simbol & Makna

| Simbol | Makna |
|--------|-------|
| `○` | Tugas belum selesai |
| `✓` | Tugas sudah selesai |
| `🔔` | Ada pengingat tersetting |
| `[0/2]` | 0 dari 2 sub-tugas selesai |
| `[Mendesak]` | Prioritas tugas |

## ❓ FAQ

**Q: Bagaimana cara menghapus semua tugas?**
A: Gunakan Menu 4 untuk menghapus tugas satu per satu.

**Q: Bisakah saya mengatur reminder?**
A: Ya! Gunakan Menu 9 untuk mengatur pengingat (alert popup).

**Q: Di mana data saya disimpan?**
A: Data disimpan di file `tasks.json` di folder aplikasi.

**Q: Bisakah saya backup data?**
A: Ya! Copy file `tasks.json` ke folder lain sebagai backup.

**Q: Bagaimana cara restore data dari backup?**
A: Copy file `tasks.json` backup ke folder aplikasi, lalu buka aplikasi dan pilih Menu 12 (Muat Data).

## 📞 Butuh Bantuan?

Jika ada masalah atau pertanyaan:
1. Baca README.md untuk dokumentasi lengkap
2. Periksa format input Anda
3. Coba quit (Menu 0) dan jalankan ulang aplikasi

---

**Selamat menggunakan! 🎉**
