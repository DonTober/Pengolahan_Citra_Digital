# Pengolahan Citra Digital
# Implementasi Perbaikan Citra Digital Menggunakan Metode Median Filter

---

## Tentang Project
Project ini dibuat sebagai bagian dari tugas mata kuliah Pengolahan Citra Digital.  
Fokus utama dari project ini adalah mengimplementasikan teknik perbaikan citra digital menggunakan metode median filter untuk mengurangi noise dan meningkatkan kualitas visual gambar.

---

## Tujuan
- Memahami konsep dasar noise pada citra digital  
- Mengimplementasikan metode perbaikan citra  
- Mengamati perubahan kualitas citra sebelum dan sesudah proses  

---

## Landasan Teori

### 1. Citra Digital
Citra digital merupakan representasi gambar dalam bentuk data numerik yang dapat diolah menggunakan komputer.

---

### 2. Noise pada Citra
Noise adalah gangguan yang menyebabkan kualitas citra menurun.

Pada project ini digunakan:
- Salt & Pepper Noise  

---

### 3. Metode Perbaikan Citra

#### 🔹 Median Filter (Spatial Domain)
Median filter adalah metode yang bekerja dengan mengganti nilai piksel dengan nilai median dari piksel di sekitarnya.

Kelebihan:
- Efektif mengurangi noise salt & pepper  
- Tidak terlalu merusak detail gambar  

Kekurangan:
- Tidak selalu optimal untuk semua jenis noise  

---

## Implementasi

Tools yang digunakan:
- Python  
- OpenCV  
- NumPy  
- Matplotlib  
- scikit-image  

Alur proses:
1. Membaca citra dari folder `assets`  
2. Menambahkan noise (salt & pepper)  
3. Menerapkan median filter  
4. Menyimpan dan menampilkan hasil  

---

## Hasil

| Original | Noise | Hasil |
|---------|-------|-------|
| ![](assets/foto.png) | ![](assets/noise.jpg) | ![](assets/hasil.jpg) |

---

## Analisis
- Noise berhasil ditambahkan pada citra menggunakan metode salt & pepper  
- Median filter mampu mengurangi noise secara efektif  
- Detail gambar masih cukup terjaga setelah proses filtering  
- Metode ini sederhana namun cukup baik untuk perbaikan citra dasar  

---

## Kesimpulan
Perbaikan citra digital dapat dilakukan dengan metode sederhana seperti median filter.

Kesimpulan dari project ini:
- Median filter efektif untuk noise salt & pepper  
- Metode ini mudah diimplementasikan  
- Cocok digunakan untuk perbaikan citra dasar  

---

## Penutup
Terima kasih telah melihat project ini.  
Semoga project ini dapat memberikan manfaat dan menjadi langkah awal dalam memahami pengolahan citra digital.