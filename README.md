# 🌿 PlantScan App

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flet](https://img.shields.io/badge/Flet-Framework-purple?logo=flutter&logoColor=white)](https://flet.dev/)
[![Platform](https://img.shields.io/badge/Platform-Android%20(64--bit)%20%7C%20Desktop%20%7C%20Web-green)]()
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📖 Tentang Proyek

**PlantScan App** adalah aplikasi seluler/lintas platform yang dirancang untuk membantu petani atau penghobi tanaman dalam mendeteksi kondisi kesehatan dan penyakit tanaman secara cepat dan akurat melalui pemindaian citra daun.

Dibangun sepenuhnya menggunakan bahasa pemrograman **Python** dengan antarmuka modern berbasis **Flet**, aplikasi ini mengintegrasikan pemrosesan citra dan model pembelajaran mesin **(*MobileNetV2*)** untuk memberikan diagnosis instan beserta rekomendasi penanganan yang komprehensif.

---

## ✨ Fitur Utama

* **Deteksi Multi-Tanaman:** Mendukung identifikasi kondisi dan penyakit untuk 4 komoditas tanaman utama:
  * 🍈 **Nangka** (*Jackfruit*)
  * 🍐 **Jambu** (*Guava*)
  * 🥭 **Mangga** (*Mango*)
  * 🫒 **Zaitun** (*Olive*)
* **Antarmuka Pemindaian Intuitif:** Dilengkapi fitur pengambilan gambar langsung melalui kamera atau unggah dari galeri perangkat.
* **Diagnosis Mendalam & Terstruktur:**
  * **Identifikasi Kondisi & Tingkat Prioritas:** Menampilkan status diagnosis (misalnya: *Rendah/Alami*, *Sedang*, atau *Tinggi*).
  * **Deskripsi Fisiologis:** Penjelasan ilmiah mengenai kondisi daun yang terdeteksi.
  * **Gejala Visual:** Rincian ciri fisik yang muncul pada daun.
  * **Penyebab Utama:** Analisis faktor pemicu (hama, jamur, bakteri, atau faktor lingkungan/fisiologis).
  * **Tindakan Pencegahan & Penanganan:** Panduan praktis untuk mengatasi dan mencegah penyebaran penyakit.

---

## 📱 Tangkapan Layar Aplikasi

| Halaman Beranda | Pemindaian Daun (Scanner) | Hasil Diagnosis |
| :---: | :---: | :---: |
| <img src="assets/images/image1.jpg" width="250" alt="Halaman Beranda"/> | <img src="assets/images/image2.jpg" width="250" alt="Pemindaian Daun"/> | <img src="assets/images/image3.jpg" width="250" alt="Hasil Diagnosis"/> |
| *Pemilihan kategori tanaman* | *Pengambilan citra daun* | *Detail diagnosis & pencegahan* |

*(Catatan: Pastikan Anda menyimpan gambar tangkapan layar pada folder `assets/data/` atau sesuaikan path gambar di atas dengan struktur repositori Anda).*

---

## 🛠️ Teknologi yang Digunakan

* **Bahasa Pemrograman:** [Python](https://www.python.org/)
* **UI Framework:** [Flet](https://flet.dev/) (Flutter untuk Python)
* **Machine Learning / Deep Learning:** MobileNetV2.onnx
* **Pengolahan Citra:** flet-camera

---

## 🚀 Instalasi & Cara Menjalankan (Mode Development)

Ikuti langkah-langkah berikut untuk menjalankan proyek ini di lingkungan lokal Anda:

### 1. Prasyarat
Pastikan Anda telah menginstal **Python 3.8** atau versi yang lebih baru di sistem Anda.

### 2. Kloning Repositori
```bash
git clone https://github.com/ans-eng/plantscan-app.git
cd plantscan-app
```

### 3. Buat Virtual Environment (Direkomendasikan)
```bash
# Untuk Windows
python -m venv venv
venv\Scripts\activate

# Untuk macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Instal Dependensi
```bash
pip install -r requirements.txt
```
*(Jika belum memiliki `requirements.txt`, pastikan minimal `flet`, `numpy`, `flet-camera`, `pillow`, dan library ML Anda sudah terinstal).*

### 5. Jalankan Aplikasi
```bash
flet run main.py
```

---

## 📦 Build ke Format Android APK

Aplikasi ini dapat dikompilasi menjadi file instalasi Android (`.apk`) secara mandiri menggunakan CLI bawaan Flet.

> ⚠️ **Catatan Penting Arsitektur Perangkat:**
> Karena penggunaan dependensi *Machine Learning* dan pemrosesan citra berbasis Python, kompilasi APK ini **hanya mendukung perangkat Android dengan arsitektur 64-bit (`arm64-v8a`)**. Perangkat Android lama dengan arsitektur 32-bit (`armeabi-v7a`) tidak didukung.

### Langkah-langkah Build APK:

#### 1. Persiapan Lingkungan Build
Pastikan sistem Anda sudah terinstal:
* **Flutter SDK** (versi stabil terbaru dan sudah terdaftar di sistem `PATH`).
* **Android Studio / Android SDK** beserta **Java Development Kit (JDK 17)**.
* Koneksi internet yang stabil (untuk mengunduh dependensi Gradle dan paket Python Android saat proses *build* pertama kali).

#### 2. Periksa Daftar Dependensi (`requirements.txt`)
Pastikan seluruh library Python yang digunakan (termasuk versi *runtime* ML seperti `tflite-runtime` atau `tensorflow`, `numpy`, `pillow`) sudah tercatat dengan rapi di dalam file `requirements.txt` pada direktori utama proyek, karena Flet akan membundel pustaka tersebut ke dalam APK.

#### 3. Konfigurasi Aset & Izin (Opsional)
Pastikan folder `assets/` (yang berisi ikon aplikasi, gambar, dan file model AI) berada di root proyek agar ikut terkemas saat proses *build*.

#### 4. Jalankan Perintah Build APK (Khusus 64-bit)
Buka terminal di direktori utama proyek, lalu jalankan perintah berikut untuk menargetkan arsitektur 64-bit (`arm64-v8a`):

```bash
flet build apk --arch arm64-v8a
```

*(Jika Anda ingin menyertakan informasi metadata aplikasi secara spesifik, gunakan opsi tambahan berikut):*
```bash
flet build apk \
  --arch arm64-v8a \
  --project "PlantScan App" \
  --org "com.namaanda.plantscan" \
  --build-version "1.0.0"
```

#### 5. Ambil File Hasil Build
Tunggu hingga proses kompilasi selesai (proses pertama kali biasanya memakan waktu beberapa menit). Setelah berhasil, file `.apk` siap instal dapat ditemukan di direktori:
```text
build/apk/app-release.apk
```

---

## 📂 Struktur Direktori

```text
plantScan_app/
├── assets/                 # Ikon, gambar prediksi, dan tangkapan layar
│   └── data/
│   └── icons/
│   └── images/
├── database/
├── models/                 # File model Machine Learning (.onnx)
├── services/                  # Fungsi bantuan (preprocessing gambar, database penyakit)
├── src/                  # Modul halaman UI (Beranda, kamera)
├── main.py                 # Entry point utama aplikasi Flet
├── pyproject.toml          # Konfigurasi metadata, dependensi, dll
├── requirements.txt        # Daftar pustaka Python yang dibutuhkan
├── README.md               # Dokumentasi proyek
└── state.py                # Menyimpan data global
```

---

## 🤝 Kontribusi

Kontribusi sangat terbuka untuk pengembangan aplikasi ini ke depannya (seperti penambahan jenis tanaman baru, peningkatan akurasi model, atau perbaikan UI/UX).

1. *Fork* repositori ini.
2. Buat *branch* fitur baru (`git checkout -b feature/FiturBaru`).
3. *Commit* perubahan Anda (`git commit -m 'Menambahkan fitur baru'`).
4. *Push* ke *branch* tersebut (`git push origin feature/FiturBaru`).
5. Buat *Pull Request*.

---

## 📄 Lisensi

Didistribusikan di bawah Lisensi MIT. Lihat `LICENSE` untuk informasi lebih lanjut.