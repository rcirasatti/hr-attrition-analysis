# HR Attrition Analysis — Jaya Jaya Maju

Analisis faktor penyebab *attrition* (karyawan keluar), model machine learning untuk memprediksi karyawan berisiko, dan business dashboard Metabase untuk departemen HR perusahaan fiktif **Jaya Jaya Maju**.

> Proyek submission kelas **Belajar Penerapan Data Science** — Dicoding. Skenario dan nama perusahaan bersifat fiktif.

![HR Attrition Dashboard](rcirasatti-dashboard.png)

## Daftar Isi

- [Latar Belakang](#latar-belakang)
- [Permasalahan Bisnis](#permasalahan-bisnis)
- [Hasil Utama](#hasil-utama)
- [Business Dashboard](#business-dashboard)
- [Model Machine Learning](#model-machine-learning)
- [Struktur Proyek](#struktur-proyek)
- [Cara Menjalankan](#cara-menjalankan)
- [Kesimpulan](#kesimpulan)
- [Rekomendasi Action Items](#rekomendasi-action-items)

## Latar Belakang

Jaya Jaya Maju adalah perusahaan multinasional yang berdiri sejak tahun 2000 dengan lebih dari 1.000 karyawan. Perusahaan mengalami *attrition rate* (rasio karyawan yang keluar terhadap total karyawan) lebih dari 10%. Manajer HR membutuhkan analisis faktor-faktor penyebabnya serta dashboard untuk memonitor faktor-faktor tersebut.

## Permasalahan Bisnis

1. Berapa *attrition rate* karyawan saat ini?
2. Faktor apa saja yang paling memengaruhi tingginya *attrition rate*?
3. Bagaimana HR dapat memonitor faktor-faktor tersebut secara berkala?
4. Bagaimana HR dapat mengidentifikasi lebih awal karyawan yang berisiko keluar?

## Hasil Utama

| Temuan | Angka |
|---|---|
| Attrition rate | **16,9%** (179 dari 1.058 karyawan berstatus tercatat) |
| Karyawan yang lembur vs tidak lembur | **31,9%** vs 10,8% |
| Peran paling rawan | Sales Representative **43,1%**, Laboratory Technician 26,1% |
| Job Level 1 | **27,4%** |
| Pendapatan < 2.500 | **32,9%** |
| Tanpa stock option (level 0) | **25,7%** |
| Usia 18–25 tahun | **38%** |
| Job involvement rendah | **40%** |
| Prediksi karyawan berisiko tinggi | **35** dari 412 karyawan yang statusnya belum tercatat |

## Business Dashboard

Dashboard **"HR Attrition Dashboard - Jaya Jaya Maju"** dibuat dengan **Metabase** dan berisi:

- **Ringkasan (KPI)**: total karyawan, karyawan keluar, attrition rate, dan jumlah karyawan berisiko tinggi hasil prediksi.
- **Faktor pekerjaan**: attrition rate per lembur, job role, job level, stock option level, departemen, dan perjalanan dinas.
- **Faktor personal & kompensasi**: attrition rate per status pernikahan, pendapatan bulanan, kelompok usia, dan masa kerja.
- **Faktor kepuasan kerja**: attrition rate per environment satisfaction, job involvement, dan work life balance.
- **Prediksi model**: distribusi tingkat risiko dan daftar karyawan berisiko tinggi.

Semua grafik menampilkan attrition rate dalam persen agar kelompok dengan ukuran berbeda dapat dibandingkan secara adil.

Login Metabase:

| Email | Password |
|---|---|
| `root@mail.com` | `root123` |

## Model Machine Learning

Tiga algoritma klasifikasi dibandingkan pada data uji (20%). Model dipilih berdasarkan **F1-Score** karena data tidak seimbang (hanya ~17% karyawan keluar), sehingga accuracy saja bisa menyesatkan.

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---|---|---|---|
| **Logistic Regression** ✅ | **0,882** | **0,720** | **0,500** | **0,590** |
| Random Forest | 0,849 | 0,833 | 0,139 | 0,238 |
| Decision Tree | 0,811 | 0,375 | 0,167 | 0,231 |

Model disimpan sebagai pipeline scikit-learn (One-Hot Encoding + Standard Scaling + Logistic Regression) di `model/attrition_model.joblib`, sehingga dapat langsung menerima data mentah.

## Struktur Proyek

```
.
├── data/
│   ├── employee_data.csv          # dataset asli
│   └── employee.db                # database SQLite sumber data dashboard
├── model/
│   └── attrition_model.joblib     # pipeline model terlatih
├── notebook.ipynb                 # EDA, preprocessing, modeling, evaluasi
├── prediction.py                  # script prediksi (deployment lokal)
├── metabase.db.mv.db              # database Metabase berisi dashboard
├── rcirasatti-dashboard.png       # screenshot dashboard
└── requirements.txt
```

## Cara Menjalankan

**Prasyarat:** Python **3.12** (dikembangkan dengan Python 3.12.10) dan Docker (untuk Metabase).

Sumber data: [Dicoding Dataset — employee](https://github.com/dicodingacademy/dicoding_dataset/tree/main/employee)

```bash
# 1. Clone repository
git clone https://github.com/rcirasatti/hr-attrition-analysis.git
cd hr-attrition-analysis

# 2. Buat dan aktifkan virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux / macOS

# 3. Instal library
pip install -r requirements.txt

# 4. Jalankan notebook
jupyter notebook notebook.ipynb
```

### Prediksi dengan `prediction.py`

```bash
python prediction.py                                         # memprediksi data/employee_data.csv
python prediction.py --input data_karyawan.csv --output hasil.csv
python prediction.py --threshold 0.6                         # ambang batas prediksi (default 0.5)
```

Output berupa CSV berisi `EmployeeId`, `AttritionProbability`, `PredictedAttrition` (0/1), dan `RiskLevel` (Rendah < 0,3 ≤ Sedang < 0,6 ≤ Tinggi).

### Menjalankan Dashboard Metabase

```bash
docker run -d -p 3000:3000 --name metabase \
  -v "$(pwd)/metabase.db.mv.db:/metabase.db/metabase.db.mv.db" \
  -v "$(pwd)/data:/metabase-data" \
  metabase/metabase:v0.50.36
```

Buka `http://localhost:3000`, lalu login dengan kredensial di atas.

## Kesimpulan

1. **Attrition rate sebesar 16,9%**, di atas batas 10%.
2. **Lembur adalah faktor paling dominan**: attrition karyawan yang lembur hampir 3 kali lipat dibanding yang tidak, dan menjadi faktor dengan koefisien terbesar pada model.
3. **Jabatan dan level awal paling rawan**, terutama Sales Representative, Laboratory Technician, dan Job Level 1.
4. **Kompensasi berpengaruh besar**: gaji rendah dan tidak adanya stock option meningkatkan attrition.
5. **Karyawan muda, lajang, dan baru bergabung** paling mudah keluar.
6. **Kepuasan dan keterlibatan kerja yang rendah** serta perjalanan dinas yang sering memicu attrition.
7. Dashboard memungkinkan HR **memonitor** faktor-faktor tersebut, sedangkan model membantu **mengidentifikasi karyawan berisiko tinggi** lebih awal.

## Rekomendasi Action Items

- **Kendalikan lembur**: batasi jam lembur, evaluasi beban kerja dan kebutuhan headcount, serta berikan kompensasi atau cuti pengganti yang layak.
- **Program retensi untuk peran berisiko**: tinjau target, insentif, dan jenjang karier Sales Representative dan Laboratory Technician.
- **Perbaiki kompensasi level awal**: sesuaikan gaji Job Level 1 dengan standar pasar dan perluas pemberian stock option.
- **Onboarding dan mentoring**: program mentor dan check-in rutin pada 2 tahun pertama karyawan.
- **Tingkatkan kepuasan dan keterlibatan kerja**: survei engagement berkala, flexible working, dan pembatasan perjalanan dinas yang terlalu sering.
- **Gunakan dashboard dan model secara rutin**: pantau dashboard bulanan dan lakukan *stay interview* dengan karyawan berisiko tinggi.

## Tech Stack

Python · pandas · scikit-learn · matplotlib · seaborn · Jupyter · SQLite · Metabase · Docker
