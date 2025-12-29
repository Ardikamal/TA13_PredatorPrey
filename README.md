# 📊 Predator–Prey Dynamics Dashboard

### **Simulasi Lotka–Volterra pada Business Dynamics Dataset (BDS)**

### **Dibuat oleh: Ardi Kamal Karima — NIM 301230023 — Kelas 5C S1 Teknik Informatika — Universitas Bale Bandung (UNIBBA)**

---

## 📁 Deskripsi Proyek

Project ini merupakan implementasi model *Predator–Prey* (Lotka–Volterra) untuk menganalisis dinamika interaksi antara:

* **Startup (kelahiran perusahaan)** → *mangsa (prey)*
* **Business closures (penutupan perusahaan)** → *predator*

Data yang digunakan adalah **Business Dynamics Statistics (BDS)** yang berisi jumlah perusahaan lahir dan tutup per tahun.

Proyek ini dibangun menggunakan:

* **Python (Jupyter Notebook)** untuk eksplorasi data & simulasi awal
* **Streamlit (VS Code)** untuk dashboard interaktif
* **Dapat dijalankan lokal atau di-deploy** melalui Streamlit Cloud

---

## 🎯 Tujuan

Dashboard ini dibuat untuk:

* Mensimulasikan dinamika sistem bisnis menggunakan model Lotka–Volterra
* Memberikan visualisasi interaktif terhadap data dan simulasi
* Mengeksplor parameter α, β, γ, δ
* Memprediksi tren startup–closure di masa depan
* Menyediakan insight dengan tampilan profesional bertema **Corporate Blue**

---

## 📦 Struktur Folder

```
├── app.py                      # Streamlit app utama
├── business_dynamics.csv       # Dataset (upload user)
├── README.md                   # Dokumentasi proyek
├── /assets
│   ├── logo.png                # Logo (opsional)
│   └── preview.png             # Screenshot dashboard
└── requirements.txt            # Dependensi
```

---

## ⚙️ Instalasi & Setup Lingkungan

### 1️⃣ Buat virtual environment (opsional)

```bash
python -m venv venv
```

Aktifkan:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

---

### 2️⃣ Install dependensi

Pastikan file `requirements.txt` berisi:

```
streamlit
pandas
numpy
scipy
matplotlib
altair
```

Lalu:

```bash
pip install -r requirements.txt
```

---

## ▶️ Cara Menjalankan Dashboard Streamlit

Jalankan:

```bash
streamlit run app.py
```

Aplikasi akan tampil di browser:

👉 [http://localhost:8501](http://localhost:8501)

---

## 🧠 Konsep Model Lotka–Volterra

Model memodelkan interaksi prey–predator:

```
dx/dt = αx − βxy      # Pertumbuhan startup
dy/dt = δxy − γy      # Penutupan perusahaan (closure)
```

Makna parameter:

| Parameter | Penjelasan                                 |
| --------- | ------------------------------------------ |
| α         | Laju pertumbuhan startup                   |
| β         | Tingkat tekanan/kompetisi oleh closure     |
| γ         | Laju penurunan closure                     |
| δ         | Pertumbuhan closure akibat naiknya startup |

Solver digunakan: **SciPy solve_ivp** untuk integrasi numerik ODE.

---

## 📊 Fitur Dashboard Corporate Blue

### ✔ Upload Dataset

Upload dataset Business Dynamics `.csv`.

### ✔ Visualisasi Data

* Grafik time-series startup & closure
* Statistik deskriptif
* Grafik responsif full width

### ✔ Simulasi Lotka–Volterra

Parameter interaktif:

* α pertumbuhan startup
* β tingkat predasi ekonomi
* γ penurunan closure
* δ pertumbuhan closure

Grafik otomatis update saat slider berubah.

### ✔ Phase Portrait (Ruang Fase)

Menampilkan hubungan startup vs closure dalam bentuk orbit sistem.

### ✔ Prediksi Masa Depan (1–30 tahun)

* Menggunakan hasil integrasi ODE
* Tersedia grafik prediksi
* Tabel prediksi lengkap

### ✔ Interpretasi Otomatis

Setiap prediksi menghasilkan:

* Tren startup naik/turun
* Tren closure naik/turun
* Tekanan ekosistem
* Identifikasi siklus
* Analisis ekonomi berbasis model

Contoh interpretasi:

> "Sistem menunjukkan pola osilasi yang konsisten. Pertumbuhan startup memicu kenaikan closure setelah jeda waktu tertentu, sesuai perilaku model Lotka–Volterra."

### ✔ Tampilan Corporate Blue

* Sidebar navy elegant
* Elemen UI putih bersih
* Typography profesional
* Tema elegan ala perusahaan

---

## 🧮 Contoh Fungsi Model (app.py)

```python
def lv(X, t, a, b, c, d):
    x, y = X
    return [a*x - b*x*y, -c*y + d*x*y]
```

Simulasi:

```python
t = np.linspace(0, len(years)-1, len(years))
sol = odeint(lv, [startup[0], shutdown[0]], t, args=(alpha, beta, gamma, delta))
```

Visualisasi:

```python
st.pyplot(fig)
```

---

## 🚀 Deployment ke Streamlit Cloud (opsional)

1. Upload project ke GitHub
2. Masuk ke [https://share.streamlit.io](https://share.streamlit.io)
3. Pilih repository & file `app.py`
4. Deploy

Akan muncul link aplikasi Anda secara publik.

---

## 👨‍🎓 Pembuat Proyek

**Ardi Kamal Karima**
**NIM:** 301230023
**Kelas:** 5C – S1 Teknik Informatika
**Universitas Bale Bandung (UNIBBA)**

Proyek ini dibuat sebagai **Tugas Akhir TA-13 Praktikum Pemodelan & Simulasi**.

---

## 📜 Lisensi

Bebas digunakan untuk keperluan akademik, penelitian, dan pengembangan.

---

Siap digunakan — tinggal COPY!
Kalau Ardi mau tambahan seperti:

✔ README + gambar preview
✔ README versi English
✔ Badge GitHub otomatis
✔ Dokumentasi API


