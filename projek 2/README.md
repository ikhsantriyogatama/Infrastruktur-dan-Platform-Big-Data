# 📊 Projek 3 — Analisis Data Penjualan Produk dengan Hadoop MapReduce

> **Mata Kuliah:** Infrastruktur dan Platform Big Data  
> **Semester:** 4  
> **Kelompok:** 017, 018, 039, 048

---

## 📝 Deskripsi Projek

Projek ini mengimplementasikan paradigma **MapReduce** untuk menganalisis dataset penjualan produk menggunakan **Hadoop Streaming**. Data penjualan yang berjumlah 278 transaksi diproses melalui tiga job MapReduce yang berbeda untuk menghasilkan insight bisnis berupa:

1. **Total jumlah produk terjual per kategori**
2. **Total penjualan (revenue) per kota**
3. **Rata-rata penjualan per kategori**

---

## 📂 Struktur File

```
017_018_039_048/
│
├── penjualan_produk.txt            # Dataset utama (278 transaksi)
│
├── mapper_kategori_produk.py       # Mapper: jumlah produk per kategori
├── reducer_kategori_produk.py      # Reducer: jumlah produk per kategori
├── hasil_kategori_produk.txt       # Output: jumlah produk per kategori
│
├── mapper_penjualan_kota.py        # Mapper: total penjualan per kota
├── reducer_penjualan_kota.py       # Reducer: total penjualan per kota
├── hasil_penjualan_kota.txt        # Output: total penjualan per kota
│
├── mapper_rata_kategori.py         # Mapper: rata-rata penjualan per kategori
├── reducer_rata_kategori.py        # Reducer: rata-rata penjualan per kategori
│
├── 017_018_039_048.pdf             # Laporan projek
└── README.md
```

---

## 📋 Format Dataset

File `penjualan_produk.txt` berisi data transaksi penjualan dengan format CSV:

```
tanggal,nama_pelanggan,kota,nama_produk,kategori,jumlah,harga_satuan
```

**Contoh data:**
```
2025-01-22,Casey,Surabaya,ProdukF,Fashion,5,400000
2025-01-29,Chris,Jakarta,ProdukA,Elektronik,2,250000
2025-01-07,Michael,Jakarta,ProdukJ,Kesehatan,5,80000
```

**Kolom:**
| No | Kolom | Deskripsi | Contoh |
|----|-------|-----------|--------|
| 1 | Tanggal | Tanggal transaksi | `2025-01-22` |
| 2 | Nama Pelanggan | Nama pembeli | `Casey` |
| 3 | Kota | Kota transaksi | `Surabaya` |
| 4 | Nama Produk | Identitas produk | `ProdukF` |
| 5 | Kategori | Kategori produk | `Fashion` |
| 6 | Jumlah | Jumlah unit dibeli | `5` |
| 7 | Harga Satuan | Harga per unit (Rp) | `400000` |

---

## ⚙️ Job MapReduce

### 1️⃣ Total Jumlah Produk Terjual per Kategori

| Komponen | File |
|----------|------|
| Mapper | `mapper_kategori_produk.py` |
| Reducer | `reducer_kategori_produk.py` |
| Output | `hasil_kategori_produk.txt` |

- **Mapper** — Membaca setiap baris, mengekstrak `kategori` dan `jumlah`, lalu menghasilkan pasangan `(kategori, jumlah)`.
- **Reducer** — Menjumlahkan seluruh `jumlah` untuk setiap `kategori`.

**Hasil:**
| Kategori | Total Jumlah Terjual |
|----------|---------------------|
| Elektronik | 314 |
| Fashion | 355 |
| Kesehatan | 247 |
| Perabot | 339 |
| Sembako | 396 |

---

### 2️⃣ Total Penjualan (Revenue) per Kota

| Komponen | File |
|----------|------|
| Mapper | `mapper_penjualan_kota.py` |
| Reducer | `reducer_penjualan_kota.py` |
| Output | `hasil_penjualan_kota.txt` |

- **Mapper** — Membaca setiap baris, menghitung `total = jumlah × harga_satuan`, lalu menghasilkan pasangan `(kota, total)`.
- **Reducer** — Menjumlahkan seluruh nilai `total` untuk setiap `kota`.

**Hasil:**
| Kota | Total Penjualan (Rp) |
|------|---------------------|
| Bandung | 28.275.000 |
| Jakarta | 48.305.000 |
| Makassar | 50.140.000 |
| Medan | 35.970.000 |
| Semarang | 32.230.000 |
| Surabaya | 42.735.000 |
| Yogyakarta | 40.270.000 |

---

### 3️⃣ Rata-rata Penjualan per Kategori

| Komponen | File |
|----------|------|
| Mapper | `mapper_rata_kategori.py` |
| Reducer | `reducer_rata_kategori.py` |

- **Mapper** — Membaca setiap baris, menghitung `total = jumlah × harga_satuan`, lalu menghasilkan triple `(kategori, total, 1)` sebagai penanda 1 transaksi.
- **Reducer** — Menjumlahkan `total` dan `count` per kategori, lalu menghitung `rata-rata = total_penjualan / jumlah_transaksi`.

---

## 🚀 Cara Menjalankan

### Prasyarat
- **Hadoop** sudah terinstall dan berjalan (HDFS & YARN aktif)
- **Python 3** tersedia di semua node

### Langkah Eksekusi

**1. Upload dataset ke HDFS:**
```bash
hdfs dfs -mkdir -p /input
hdfs dfs -put penjualan_produk.txt /input/
```

**2. Jalankan job MapReduce menggunakan Hadoop Streaming:**

```bash
# Job 1: Total jumlah produk per kategori
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -input /input/penjualan_produk.txt \
  -output /output/kategori_produk \
  -mapper mapper_kategori_produk.py \
  -reducer reducer_kategori_produk.py \
  -file mapper_kategori_produk.py \
  -file reducer_kategori_produk.py

# Job 2: Total penjualan per kota
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -input /input/penjualan_produk.txt \
  -output /output/penjualan_kota \
  -mapper mapper_penjualan_kota.py \
  -reducer reducer_penjualan_kota.py \
  -file mapper_penjualan_kota.py \
  -file reducer_penjualan_kota.py

# Job 3: Rata-rata penjualan per kategori
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -input /input/penjualan_produk.txt \
  -output /output/rata_kategori \
  -mapper mapper_rata_kategori.py \
  -reducer reducer_rata_kategori.py \
  -file mapper_rata_kategori.py \
  -file reducer_rata_kategori.py
```

**3. Lihat hasil output:**
```bash
hdfs dfs -cat /output/kategori_produk/part-00000
hdfs dfs -cat /output/penjualan_kota/part-00000
hdfs dfs -cat /output/rata_kategori/part-00000
```

### Simulasi Lokal (Tanpa Hadoop)

Untuk testing lokal tanpa cluster Hadoop:
```bash
cat penjualan_produk.txt | python3 mapper_kategori_produk.py | sort | python3 reducer_kategori_produk.py
cat penjualan_produk.txt | python3 mapper_penjualan_kota.py | sort | python3 reducer_penjualan_kota.py
cat penjualan_produk.txt | python3 mapper_rata_kategori.py | sort | python3 reducer_rata_kategori.py
```

---

## 🛠️ Teknologi yang Digunakan

| Teknologi | Keterangan |
|-----------|------------|
| **Hadoop** | Framework big data untuk komputasi terdistribusi |
| **Hadoop Streaming** | Memungkinkan MapReduce ditulis dalam bahasa non-Java (Python) |
| **Python 3** | Bahasa pemrograman untuk Mapper dan Reducer |
| **HDFS** | Hadoop Distributed File System untuk penyimpanan data |

---

## 📄 Laporan

Laporan lengkap projek tersedia pada file [`017_018_039_048.pdf`](017_018_039_048.pdf).

---

## 👥 Anggota Kelompok

| NIM | Anggota |
|-----|---------|
| 017 | Anggota 1 |
| 018 | Anggota 2 |
| 039 | Anggota 3 |
| 048 | Anggota 4 |

> *Silakan update nama anggota kelompok di tabel di atas.*
