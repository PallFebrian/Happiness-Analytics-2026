# Happiness Analytics 2026

Dashboard penelitian UAS Statistik semester 5 — Kelompok 6, Universitas Esa Unggul.

**Pertanyaan penelitian:** Benarkah negara yang lebih kaya cenderung lebih bahagia?

Penelitian ini menganalisis hubungan GDP per kapita PPP (harga konstan 2021, dolar internasional) rata-rata 2023–2025 dengan skor evaluasi kehidupan tiga tahun pada World Happiness Report 2026 (baris tahun 2025).

## Analisis Hubungan GDP per Kapita dan Tingkat Kebahagiaan Negara Berdasarkan World Happiness Report 2026

Pipeline integrasi berhasil dijalankan dua kali pada 20 Desember 2026 di laptop anggota. Hasil: 147 baris HTML, 147 cocok, 0 mismatch; 143 negara dianalisis dan 4 dikeluarkan. Pearson 0.6922, Spearman 0.8010, Pearson log GDP 0.7910; semua p < 0.05. Jalankan ulang pipeline bila sumber berubah. Gallup HTML divalidasi terhadap Excel resmi berdasarkan negara, rank dan skor (toleransi 0.0011); presisi Excel dipertahankan. GDP PPP 2023–2025 wajib lengkap dan positif. Arsip GDP lokal bertanggal 2026-12-16; status revisi 2025 belum terverifikasi.

## Fitur dashboard

- Overview dan ringkasan penelitian
- Data Collection dan dokumentasi sumber
- Data Cleaning dan eksplorasi dataset
- Statistik deskriptif, histogram dan scatter plot interaktif
- Korelasi, uji hipotesis dan kesimpulan
- Unduhan data dan tampilan light/dark bergaya Fluent Design

## Instalasi dan menjalankan web (Windows)

Pastikan Git dan Python tersedia. Gunakan versi Python yang didukung seluruh dependensi.

```powershell
git clone https://github.com/PallFebrian/Happiness-Analytics-2026.git
cd Happiness-Analytics-2026
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements_web.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Buka http://localhost:8501. Jika Streamlit meminta email, kosongkan lalu tekan Enter. Untuk menghentikan server, tekan Ctrl+C. Dashboard membaca hasil analisis yang disimpan di folder `data/clean` dan `output`.

## Menjalankan ulang analisis

```powershell
.\.venv\Scripts\python.exe run_project.py
```

Pipeline mengambil Excel WHR, scraping tabel Gallup (adaptasi Hanum), memvalidasi keduanya, lalu memproses GDP. Pipeline berikutnya membaca atau mengunduh arsip CSV World Bank, menyelaraskan nama negara, memilih observasi dengan GDP lengkap selama tiga tahun, menghitung statistik dan menghasilkan grafik. Koneksi internet diperlukan jika mengunduh data. Hasil dapat berubah apabila sumber diperbarui.

## Struktur project

```text
Happiness-Analytics-2026/
├── app.py
├── appearance.py
├── .streamlit/config.toml
├── scrape_happiness.py
├── scrape_tabel_happiness.py
├── validate_happiness.py
├── scrape_gdp.py
├── clean_data.py
├── analisis_statistik.py
├── visualisasi.py
├── run_project.py
├── requirements.txt
├── requirements_web.txt
├── data/
│   ├── raw/
│   └── clean/
├── output/
│   ├── analisis/
│   └── visualisasi/
└── dokumentasi/
```

## Sumber data dan atribusi

- [World Happiness Report 2026 — Data Sharing](https://www.worldhappiness.report/data-sharing/), Data for Figure 2.1. Skor evaluasi kehidupan digunakan sebagai variabel kebahagiaan, bukan kontribusi faktor ekonomi.
- [World Bank — World Development Indicators](https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD), GDP per capita, PPP (constant 2021 international $), indikator `NY.GDP.PCAP.PP.KD`.

- [Gallup — tabel HTML](https://www.gallup.com/analytics/349487/world-happiness-report.aspx), metode diadaptasi dari [repository Hanum](https://github.com/HanumKhumaira/statistika-world-happiness).

Data mengikuti ketentuan lisensi masing-masing sumber; tidak ada klaim kepemilikan atas dataset pihak ketiga.

## Tim penelitian

Kelompok 6 — Statistik semester 5, Universitas Esa Unggul.

- Hanum Hawa Khumaira Awisno
- Muhammad Naufal Febrian
- Niken Rahma Diasri

