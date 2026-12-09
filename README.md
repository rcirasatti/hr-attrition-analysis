# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding

Jaya Jaya Maju adalah perusahaan multinasional yang berdiri sejak tahun 2000 dan memiliki lebih dari 1.000 karyawan yang tersebar di seluruh penjuru negeri. Walaupun sudah menjadi perusahaan besar, Jaya Jaya Maju masih kesulitan mengelola karyawan. Hal ini berimbas pada tingginya *attrition rate* (rasio jumlah karyawan yang keluar terhadap total karyawan), yaitu lebih dari 10%. Manajer departemen HR membutuhkan analisis faktor-faktor penyebab attrition serta business dashboard untuk memonitor faktor-faktor tersebut.

### Permasalahan Bisnis

1. Berapa *attrition rate* karyawan Jaya Jaya Maju saat ini?
2. Faktor-faktor apa saja yang paling memengaruhi tingginya *attrition rate*?
3. Bagaimana departemen HR dapat memonitor faktor-faktor tersebut secara berkala?
4. Bagaimana HR dapat mengidentifikasi lebih awal karyawan yang berisiko tinggi untuk keluar?

### Cakupan Proyek

1. Data understanding dan exploratory data analysis (EDA) terhadap 1.470 data karyawan.
2. Data preparation: pembersihan data, membuang kolom konstan, dan membuat kolom bantu untuk dashboard.
3. Modeling dan evaluation model machine learning untuk memprediksi probabilitas karyawan keluar.
4. Membuat business dashboard di Metabase untuk memonitor faktor-faktor attrition.
5. Deployment (lokal) berupa script `prediction.py` untuk menjalankan prediksi.
6. Menyusun kesimpulan dan rekomendasi action items untuk departemen HR.

### Persiapan

Sumber data: [Jaya Jaya Maju - employee_data.csv](https://github.com/dicodingacademy/dicoding_dataset/tree/main/employee) (salinan tersedia di `data/employee_data.csv`)

Setup environment:

```
# 1. Membuat dan mengaktifkan virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux / macOS

# 2. Menginstal library
pip install -r requirements.txt

# 3. Menjalankan notebook (analisis, modeling, evaluasi, dan ekspor data dashboard)
jupyter notebook notebook.ipynb

# 4. Menjalankan prediksi dengan model machine learning (deployment lokal)
python prediction.py                                                   # memprediksi data/employee_data.csv
python prediction.py --input data_karyawan.csv --output hasil.csv      # data lain dengan format kolom yang sama
python prediction.py --threshold 0.6                                   # mengubah ambang batas (default 0.5)

# 5. Menjalankan Metabase (dari dalam folder submission)
docker run -d -p 3000:3000 --name metabase \
  -v "$(pwd)/metabase.db.mv.db:/metabase.db/metabase.db.mv.db" \
  -v "$(pwd)/data:/metabase-data" \
  metabase/metabase:v0.50.36
# lalu buka http://localhost:3000
```

Model yang digunakan `prediction.py` tersimpan di `model/attrition_model.joblib` (Logistic Regression dalam pipeline scikit-learn yang sudah termasuk preprocessing; dipilih dari perbandingan Logistic Regression, Decision Tree, dan Random Forest berdasarkan F1-Score). Output prediksi berupa file CSV berisi `EmployeeId`, `AttritionProbability`, `PredictedAttrition` (0/1), dan `RiskLevel` (Rendah < 0,3 ≤ Sedang < 0,6 ≤ Tinggi). Pada data uji, model menghasilkan accuracy 0,88, sedangkan untuk kelas "Keluar" diperoleh precision 0,72, recall 0,50, dan F1-Score 0,59.

## Business Dashboard

Business dashboard **"HR Attrition Dashboard - Jaya Jaya Maju"** dibuat menggunakan **Metabase** (screenshot: `rcirasatti-dashboard.png`). Dashboard dapat diakses dengan menjalankan Metabase sesuai perintah pada bagian Persiapan, lalu login menggunakan:

- Email: `root@mail.com`
- Password: `root123`

Isi dashboard:

- **Ringkasan (KPI)**: total karyawan (1.470), karyawan keluar (179), attrition rate (16,9%), dan jumlah karyawan berisiko tinggi hasil prediksi model (35).
- **Faktor pekerjaan**: attrition rate berdasarkan lembur (OverTime), job role, job level, stock option level, departemen, dan perjalanan dinas.
- **Faktor personal & kompensasi**: attrition rate berdasarkan status pernikahan, pendapatan bulanan, kelompok usia, dan masa kerja.
- **Faktor kepuasan kerja**: attrition rate berdasarkan environment satisfaction, job involvement, dan work life balance.
- **Prediksi model**: distribusi tingkat risiko dan daftar karyawan berisiko tinggi untuk karyawan yang status attrition-nya belum tercatat.

Semua grafik menampilkan attrition rate dalam persen (bukan jumlah absolut) agar kelompok dengan ukuran berbeda dapat dibandingkan secara adil.

## Conclusion

1. **Attrition rate Jaya Jaya Maju sebesar 16,9%** (179 dari 1.058 karyawan yang statusnya tercatat), di atas batas 10%. Dari 412 karyawan yang statusnya belum tercatat, model memprediksi **35 orang berisiko tinggi** keluar.
2. **Lembur (OverTime) adalah faktor paling dominan.** Karyawan yang lembur memiliki attrition rate 31,9%, hampir 3 kali lipat dibanding yang tidak lembur (10,8%). Faktor ini juga menjadi faktor terpenting pada model.
3. **Jabatan dan level awal paling rawan.** Sales Representative (43,1%), Laboratory Technician (26,1%), dan Human Resources (20%) memiliki attrition tertinggi. Karyawan Job Level 1 memiliki attrition 27,4%.
4. **Kompensasi berpengaruh besar.** Karyawan bergaji di bawah 2.500 memiliki attrition 32,9%, dan karyawan tanpa stock option (level 0) 25,7%, dibandingkan 7–10% untuk level 1–2.
5. **Karyawan muda, lajang, dan baru bergabung paling mudah keluar**: usia 18–25 tahun (38%), status Single (26,7%), dan masa kerja 0–2 tahun (30%).
6. **Kepuasan dan keterlibatan kerja yang rendah memicu attrition**: job involvement rendah (40%), work life balance buruk (32,1%), dan environment satisfaction rendah (27,3%). Perjalanan dinas yang sering juga meningkatkan attrition (24,9%).
7. **Faktor-faktor tersebut kini dapat dimonitor dan diantisipasi.** Business dashboard di Metabase menampilkan attrition rate untuk setiap faktor di atas sehingga HR dapat memantaunya secara berkala, sedangkan model machine learning Logistic Regression (accuracy 88%, precision 72%: 72% karyawan yang diprediksi keluar memang benar-benar keluar) melalui `prediction.py` membantu HR mengidentifikasi karyawan berisiko tinggi lebih awal.

### Rekomendasi Action Items (Optional)

- **Kendalikan lembur**: tetapkan batas jam lembur, evaluasi beban kerja dan kebutuhan headcount pada tim dengan lembur tinggi, serta berikan kompensasi atau cuti pengganti yang layak.
- **Program retensi untuk peran berisiko**: tinjau target, skema insentif, dan jenjang karier untuk Sales Representative dan Laboratory Technician.
- **Perbaiki kompensasi level awal**: sesuaikan gaji Job Level 1 dan karyawan bergaji rendah dengan standar pasar, serta perluas pemberian stock option minimal level 1.
- **Onboarding dan mentoring untuk karyawan baru dan muda**: program mentor dan check-in rutin pada 2 tahun pertama, serta jalur karier yang jelas.
- **Tingkatkan kepuasan dan keterlibatan kerja**: survei engagement berkala, perbaikan lingkungan kerja, kebijakan flexible working, dan pembatasan perjalanan dinas yang terlalu sering.
- **Gunakan dashboard dan model secara rutin**: pantau dashboard setiap bulan, jalankan `prediction.py` secara berkala, dan lakukan *stay interview* dengan karyawan berisiko **Tinggi** sebagai prioritas.
