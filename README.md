# Image Processing & Matrix Viewer

Aplikasi Streamlit untuk tugas mandiri Pengolahan Citra Digital. Bandingkan gambar asli dengan hasil konversi biner, grayscale, dan RGB, lalu periksa nilai tiap piksel di tab **Matriks**.

[Contoh gambar](assets/contoh/) · [Rancangan dan teori](docs/rancangan.md) · [Pengujian](#pengujian)

## Menjalankan aplikasi

Dari folder proyek, buat lingkungan Python dan aktifkan sesuai sistem operasi.

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux dan macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Pasang dependensi lalu jalankan aplikasi.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Buka [localhost:8501](http://localhost:8501) atau alamat yang ditampilkan Streamlit. Unggah berkas JPG, JPEG, PNG, atau BMP. Untuk percobaan pertama, gunakan [gambar contoh PNG](assets/contoh/gambar2.png).

## Membaca hasil

| Tab | Yang bisa dicoba |
| --- | --- |
| Original | Cocokkan resolusi gambar dengan informasi berkas. |
| Biner | Geser ambang manual atau pilih Otsu. Piksel di atas ambang menjadi putih (255), sisanya hitam (0). |
| Grayscale | Bandingkan intensitas 8-bit (0–255) dan 16-bit (0–65.535). |
| RGB | Bandingkan kedalaman tiap kanal merah, hijau, dan biru. |
| Matriks | Pilih hasil konversi, ukuran cuplikan, dan tampilan RGB gabungan atau per kanal. |

Pratinjau layar memakai 8-bit. Untuk sumber 8-bit, nilai 16-bit diperoleh dengan mengalikan nilai awal dengan 257. Misalnya, 128 menjadi 32.896. Unduh PNG 16-bit untuk menyimpan nilai hasil konversi.

Cuplikan matriks dimulai dari kiri atas. Untuk gambar lebih dari 250.000 piksel, gunakan cuplikan atau unduh CSV lengkap. CSV biner dan grayscale berisi satu nilai per piksel tanpa judul kolom. CSV RGB memakai satu baris per piksel dengan kolom `y,x,R,G,B`.

## Pengujian

```sh
python -m unittest discover -s tests -v
```

[Tes konversi](tests/test_processing.py) berjalan tanpa membuka Streamlit. Kode antarmuka ada di [components](components/), pemrosesan citra di [modules](modules/), dan pengaturan tampilan matriks di [utils/helpers.py](utils/helpers.py).
