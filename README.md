# Sistem Pakar Penyakit Tanaman

Aplikasi Streamlit untuk diagnosis penyakit tanaman menggunakan backward
chaining dan fuzzy Mamdani.

## Menjalankan lokal

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Deploy ke Streamlit Community Cloud

1. Buat repository GitHub baru.
2. Unggah `app.py`, `expert_engine.py`, `requirements.txt`,
   `dataset_manifest.csv`, dan `README.md`.
3. Unggah folder `Crop Diseases` beserta struktur kelasnya jika ingin
   mempertahankan lokasi dataset lokal. File gambar tidak diperlukan untuk
   menjalankan aplikasi; ringkasan jumlah gambar dibaca dari
   `dataset_manifest.csv`.
4. Di Streamlit Community Cloud, pilih repository, branch, dan file utama
   `app.py`.
5. Klik **Deploy**. URL aplikasi publik akan diberikan oleh Streamlit.

Dataset gambar asli berukuran besar dan tidak disertakan dalam repository
deployment agar proses unggah dan build tetap ringan.
