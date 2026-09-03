# 🔍 Retail Transaction Clustering & Customer Segmentation Analytics

Analisis segmentasi pelanggan berbasis clustering pada dataset transaksi retail menggunakan metode K-Means, DBSCAN, dan Agglomerative Clustering.

---

## 📌 Deskripsi Proyek
Proyek ini merupakan bagian dari mata kuliah **Infrastruktur dan Platform Big Data** yang bertujuan untuk membangun pipeline analisis data end-to-end: mulai dari Exploratory Data Analysis (EDA), preprocessing, feature engineering, hingga pemodelan clustering. Fokus utama adalah melakukan **segmentasi pelanggan** berdasarkan pola transaksi retail untuk mengidentifikasi kelompok pelanggan dengan karakteristik serupa.

* **Dataset:** Retail Transactions Dataset (2.537 transaksi, 16 fitur)
* **Sumber Data:** [Google Drive](https://drive.google.com/uc?id=1gnLO9qvEPqv1uBt1928AcsCmdvzqjC5m)
* **Metode Analisis:** K-Means, DBSCAN, Agglomerative (Hierarchical) Clustering

---

## 📂 Struktur File

| File | Deskripsi |
| :--- | :--- |
| `B_IPBD_4.ipynb` | Notebook utama berisi seluruh pipeline: EDA, preprocessing, feature selection, modeling, evaluasi, dan ekspor model. |
| `Big Data_B_4.pdf` | Laporan dokumentasi lengkap proyek dalam format PDF. |
| `bigdata_B_4.pbix` | Dashboard interaktif Power BI untuk visualisasi hasil analisis dan insight. |
| `500.csv` | Dataset transaksi retail yang digunakan sebagai sumber data analisis. |

---

## 📊 Indikator & Variabel Data

| Kategori | Variabel | Deskripsi |
| :--- | :--- | :--- |
| **Identitas Transaksi** | `TransactionID`, `AccountID`, `MerchantID`, `DeviceID` | ID unik untuk setiap entitas dalam transaksi. |
| **Detail Transaksi** | `TransactionAmount`, `TransactionType`, `Channel` | Nominal transaksi, tipe (Debit/Credit), dan saluran (ATM/Online/Branch). |
| **Waktu** | `TransactionDate`, `PreviousTransactionDate` | Timestamp transaksi saat ini dan transaksi sebelumnya. |
| **Lokasi & Jaringan** | `Location`, `IP Address` | Kota lokasi transaksi dan alamat IP perangkat. |
| **Profil Pelanggan** | `CustomerAge`, `CustomerOccupation` | Usia dan pekerjaan pelanggan (Doctor, Student, Engineer, dll). |
| **Perilaku** | `TransactionDuration`, `LoginAttempts` | Durasi transaksi (detik) dan jumlah percobaan login. |
| **Keuangan** | `AccountBalance` | Saldo rekening pelanggan saat transaksi. |
| **Feature Engineering** | `TransactionAmount_binned`, `CustomerAge_binned` | Variabel hasil binning untuk mengelompokkan nominal transaksi dan usia ke dalam kategori. |

---

## 🧪 Metodologi & Pipeline Analisis

### 1. Exploratory Data Analysis (EDA)
- Statistik deskriptif dan identifikasi distribusi data
- Visualisasi korelasi antar fitur numerik (heatmap)
- Deteksi missing values dan duplikasi data

### 2. Preprocessing Data
- **Handling Missing Values:** Imputasi dengan median (numerik) dan modus (kategorikal)
- **Handling Duplicates:** Penghapusan data duplikat
- **Label Encoding:** Transformasi fitur kategorikal ke representasi numerik
- **MinMax Scaling:** Normalisasi fitur numerik ke rentang [0, 1]
- **Feature Binning:** Diskretisasi `TransactionAmount` dan `CustomerAge`

### 3. Feature Selection
- Variance Threshold
- Mutual Information
- Random Forest Feature Importance
- Recursive Feature Elimination (RFE)
- Sequential Feature Selection (Forward/Backward)
- LASSO Regularization

### 4. Clustering & Evaluasi
- **K-Means Clustering** — dengan Elbow Method & Silhouette Score untuk penentuan K optimal
- **DBSCAN** — clustering berbasis densitas
- **Agglomerative Clustering** — hierarchical clustering dengan dendrogram
- **Metrik Evaluasi:** Silhouette Score, Calinski-Harabasz Index, Davies-Bouldin Index


---

## 💡 Highlight Temuan

* **Jumlah Cluster Optimal:** Berdasarkan evaluasi Silhouette Score dan Elbow Method, model K-Means dengan **3 cluster** memberikan segmentasi paling optimal.
* **Profil Segmen Pelanggan:**
  - **Cluster 0 — Pelanggan Baru/Potensial:** Transaksi kecil, saldo rendah, frekuensi rendah.
  - **Cluster 1 — Pelanggan Aktif Menengah:** Transaksi reguler dengan nilai sedang, login stabil.
  - **Cluster 2 — Pelanggan Bernilai Tinggi:** Nominal transaksi besar, saldo tinggi, durasi transaksi lebih panjang.
* **Korelasi Fitur:** Tidak ditemukan korelasi kuat antar fitur numerik, mengindikasikan masing-masing fitur memberikan informasi unik untuk clustering.
* **Dominasi Tipe Transaksi:** Transaksi tipe Debit dan saluran Online mendominasi dataset, mencerminkan tren digital banking.

---

## 🛠️ Tech Stack

| Komponen | Teknologi |
| :--- | :--- |
| **Bahasa** | Python 3.11 |
| **Data Processing** | Pandas, NumPy |
| **Visualisasi** | Matplotlib, Seaborn |
| **Machine Learning** | Scikit-learn (KMeans, DBSCAN, AgglomerativeClustering) |
| **Feature Engineering** | LabelEncoder, MinMaxScaler, PCA |
| **Dashboard** | Microsoft Power BI |
| **Notebook** | Jupyter / Kaggle Notebook |
