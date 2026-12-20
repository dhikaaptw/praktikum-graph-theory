# Subsekuens Naik Terpanjang (LIS)

## Menjalankan program

Simpan **main.py** dan **lis.py** dalam folder yang sama. Di Mac ini, buka Terminal di folder proyek dan jalankan perintah berikut.

```sh
python3.14 main.py
```

Gunakan Python 3.14 dari MacPorts karena Tkinter pada Python bawaan Mac ini gagal membuka jendela. Jika perintah di atas tidak ditemukan, jalankan `/opt/local/bin/python3.14 main.py`. Semua modul berasal dari pustaka standar Python.

## Jendela Input LIS

- Ketik atau tempel deret bilangan bulat, misalnya `4 1 13 7 0 2 8 11 3`. Gunakan spasi, koma, titik koma, atau baris baru sebagai pemisah.
- Tekan Enter atau klik **Hitung** untuk membuka jendela **Hasil LIS**. Gunakan **Kosongkan** atau tekan Esc di kolom input untuk menghapus deret.
- Pilih **Contoh** untuk mengembalikan deret awal atau **Acak** untuk mencoba delapan angka lain.

## Jendela Hasil LIS

- Jendela ini menampilkan deret yang dihitung, subsekuens terpanjang, posisi asal setiap angka, dan pohon. Mengedit input tidak mengubah hasil sampai kamu menekan **Hitung** lagi.
- Arahkan kursor ke simpul untuk melihat posisi angka di deret asal. Klik simpul terdalam untuk menyorot jalur yang menuju simpul itu.
- Gunakan tombol **←** dan **→** untuk berpindah jalur. Setelah mengeklik pohon, tombol panah kiri dan kanan pada keyboard juga berfungsi.
- Gunakan **−** dan **+** untuk mengubah ukuran pohon. Klik persentase untuk kembali ke ukuran awal.
- Klik **Salin hasil** untuk menyalin deret, panjang LIS, nomor jalur, nilai, dan posisi asal.
- Klik **Ubah angka**, tekan Esc, atau tutup jendela hasil untuk kembali ke input. Tutup jendela input untuk keluar dari aplikasi.

## Demo

1. Pilih **Contoh** untuk memuat deret halaman 3, yaitu `4, 1, 13, 7, 0, 2, 8, 11, 3`. Klik **Hitung**.
2. Tunjukkan jalur hitam dari akar ke daun. Empat angka terpilih berada di posisi 1, 4, 7, dan 8. Akar kosong tidak ikut dihitung.
3. Gunakan tombol panah untuk membandingkan keempat jawaban dengan panjang maksimum 4.

| Jalur | Posisi asal | Angka terpilih |
| --- | --- | --- |
| 1 | 1, 4, 7, 8 | 4 → 7 → 8 → 11 |
| 2 | 2, 4, 7, 8 | 1 → 7 → 8 → 11 |
| 3 | 2, 6, 7, 8 | 1 → 2 → 8 → 11 |
| 4 | 5, 6, 7, 8 | 0 → 2 → 8 → 11 |

4. Coba `2, 2, 3` lalu tekan **Hitung**. Panjangnya 2. Ada dua jalur karena angka 2 dapat diambil dari posisi pertama atau kedua. Aturan naik ketat melarang langkah 2 → 2.
5. Coba `9, 6, 3`. Setiap angka berdiri sendiri sehingga panjang maksimum 1.

## Hubungan pohon dan algoritma

Setiap anak akar mewakili satu pilihan angka pertama. Dari posisi i, anak yang sah adalah posisi j dengan j > i dan nilai lebih besar. Setiap jalur dari akar mewakili satu subsekuens naik. Sebaliknya, setiap subsekuens naik dapat ditelusuri di pohon karena setiap langkahnya memenuhi kedua syarat tersebut. Jadi kedalaman maksimum sama dengan panjang LIS.

Beberapa cabang mencapai posisi yang sama. Contohnya, setelah memilih 4 → 7 atau 1 → 7, pilihan berikutnya sama, yaitu 8 atau 11. Fungsi `solve_lis` di **lis.py** menggunakan pemrograman dinamis agar perhitungan mulai dari angka 7 cukup dilakukan sekali.

- Proses posisi dari kanan ke kiri. Jika tidak ada anak, panjang terbaik dan jumlah jalur dari posisi itu masing-masing 1.
- Jika ada anak, panjang terbaik adalah 1 ditambah panjang terbaik maksimum dari anak. Jumlahkan banyaknya jalur hanya dari anak yang mencapai maksimum tersebut.
- Ambil panjang terbesar di semua posisi awal. Jumlahkan banyaknya jalur yang memiliki panjang itu.
- Fungsi `path_at(k)` menelusuri cabang optimal berdasarkan urutan posisi. Jumlah jalur setiap cabang memberi tahu berapa jawaban yang dapat dilewati sebelum mencapai jawaban ke-k. Indeks k dimulai dari 0.

Perhitungan membutuhkan O(n²) perbandingan dan O(n) entri tabel. Mengambil satu jalur memerlukan paling banyak satu pemindaian deret.

## Batas dan pengujian

Program menerima 1 hingga 1.000 bilangan bulat. Untuk deret naik sepanjang n, pohon lengkap memiliki 2ⁿ simpul termasuk akar. Jika jumlahnya melebihi 120, aplikasi menggambar jalur terpilih saja. Perhitungan LIS dan navigasi tetap mencakup semua jawaban.

Untuk menguji versi Python, jalankan perintah berikut.

```sh
python3.14 -m unittest -v
```
