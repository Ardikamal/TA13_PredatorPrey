📊 Predator–Prey Dynamics Dashboard
Simulasi Lotka–Volterra pada Business Dynamics Dataset (BDS)
Dibuat oleh: Ardi Kamal Karima — NIM 301230023 — Kelas 5C S1 Teknik Informatika — Universitas Bale Bandung (UNIBBA)

📁 Deskripsi Proyek
Project ini merupakan implementasi model Predator–Prey (Lotka–Volterra) untuk menganalisis dinamika interaksi antara:
Startup (kelahiran perusahaan) → mangsa (prey)
Business closures (penutupan perusahaan) → predator
Data yang digunakan adalah Business Dynamics Statistics (BDS) yang berisi jumlah perusahaan lahir dan tutup per tahun.

Proyek ini dibangun menggunakan:
Python (Jupyter Notebook) untuk eksplorasi data dan simulasi awal
Streamlit (VS Code) untuk membuat dashboard interaktif
Deployed secara lokal / Streamlit Cloud

🎯 Tujuan
Dashboard ini dibuat untuk:
Mensimulasikan dinamika sistem bisnis menggunakan model Lotka–Volterra
Memberikan visualisasi interaktif terhadap data dan hasil prediksi
Menyediakan alat eksplorasi parameter α, β, γ, δ
Memprediksi tren startup–closure di masa depan
Menyediakan insight bagi pengguna dengan interface bertema profesional (Corporate Blue)

📦 Struktur Folder
├── app.py                      # Streamlit app utama
├── business_dynamics.csv       # Dataset BDS (upload user)
├── README.md                   # Dokumentasi proyek
├── /assets
│   ├── logo.png                # Logo (opsional)
│   └── preview.png             # Preview dashboard
└── requirements.txt            # Dependensi

⚙️ Instalasi & Setup Lingkungan
1️⃣ Buat virtual environment (opsional tapi disarankan)
python -m venv venv
Aktifkan:
Windows
venv\Scripts\activate
MacOS/Linux
source venv/bin/activate
2️⃣ Install dependensi
Pastikan file requirements.txt berisi:
streamlit
pandas
numpy
scipy
matplotlib
altair
Lalu install:
pip install -r requirements.txt
▶️ Menjalankan Aplikasi Streamlit
Di dalam folder project, jalankan:
streamlit run app.py
🧠 Cara Kerja Model Lotka–Volterra
Model ini menggambarkan interaksi:
dx/dt = αx − βxy      # Populasi startup
dy/dt = δxy − γy      # Populasi closure

Parameter:
Parameter	Arti
α	Laju pertumbuhan startup
β	Dampak closure terhadap pengurangan startup
γ	Laju penurunan closure
δ	Dampak startup terhadap peningkatan closure

Simulasi dilakukan menggunakan scipy.integrate.solve_ivp.
📈 Fitur Dashboard
✔ Upload dataset .csv
Pengguna dapat mengunggah dataset BDS (startup vs closure).
✔ Visualisasi Dinamis
Grafik time-series
Grafik phase portrait
Statistik deskriptif
✔ Simulasi Model Lotka–Volterra
Parameter dapat diubah melalui slider
Output grafik berubah secara real-time
✔ Prediksi Masa Depan
Simulasi prediksi n tahun ke depan
Teks interpretasi otomatis setelah prediksi
✔ Tampilan Corporate Blue
UI menggunakan tema profesional biru:
Sidebar gelap
Konten putih bersih
Typography rapi
Layout responsif

🧮 Contoh Penggunaan Model (Pada app.py)
sol = solve_ivp(
    lotka_volterra, 
    [0, pred_years], 
    [x0, y0], 
    args=(alpha, beta, delta, gamma),
    dense_output=True
)

Grafik ditampilkan dengan:
st.pyplot(fig)

📝 Penjelasan Prediksi (otomatis di dashboard)
Setiap kali prediksi dijalankan, dashboard akan menampilkan:
Tren kenaikan/penurunan startup
Dampak terhadap closure
Interpretasi stabilitas sistem
Analisis konvergensi / divergensi siklus
Insight ekonomi berdasarkan parameter

Contoh output interpretasi:
“Model memprediksi bahwa populasi startup akan meningkat pada 5 tahun pertama kemudian diikuti peningkatan closure. Sistem masih menunjukkan pola osilasi sehingga pasar berada dalam kondisi dinamis, bukan stabil.”

🚀 Deploy ke Streamlit Cloud (opsional)
Push project ke GitHub
Masuk ke https://share.streamlit.io
Hubungkan repository
Pilih file app.py
Deploy
Aplikasi akan tersedia online dalam beberapa menit.

👨‍🎓 Informasi Pembuat
Ardi Kamal Karima
NIM 301230023
Kelas 5C – S1 Teknik Informatika
Universitas Bale Bandung (UNIBBA)
Proyek ini dibuat sebagai bagian dari Tugas Praktikum TA-13.

📜 Lisensi
Project ini dibuat untuk keperluan akademik dan bebas digunakan untuk pembelajaran.
