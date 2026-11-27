# Benchmark Performa Model Klasifikasi Sentimen

## 1. Konfigurasi Benchmark

| Parameter | Nilai |
| :--- | :--- |
| Dataset | `data_clean.csv` (5.295 sampel: 2.746 `Negative`, 2.549 `Positive`) |
| Pembagian Data | 80/20 stratified (`random_state=42`): 4.236 train, 1.059 test (549 `Negative`, 510 `Positive`) |
| Ekstraksi Fitur | `TfidfVectorizer(max_features=10000, ngram_range=(1, 2), min_df=3, max_df=0.95)` |
| Validasi Silang | 5-Fold Stratified Cross-Validation (`Pipeline` TF-IDF + classifier, `random_state=42`) |
| Model | `MultinomialNB()`, `LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42)`, `LinearSVC(class_weight="balanced", random_state=42)`, `RandomForestClassifier(n_estimators=300, random_state=42, n_jobs=-1)` |

---

## 2. Ringkasan Performa Model

| Model | Accuracy | Precision (W) | Recall (W) | F1 (W) | F1 (Macro) | CV 5-Fold Accuracy | CV 5-Fold F1 (W) | Train | Inferensi |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Naive Bayes** | **0.8905** | **0.8907** | **0.8905** | **0.8905** | **0.8904** | **0.8899 ± 0.0064** | **0.8899 ± 0.0064** | **4.95 ms** | **0.14 ms** |
| **Logistic Regression** | 0.8848 | 0.8849 | 0.8848 | 0.8847 | 0.8845 | 0.8897 ± 0.0079 | 0.8896 ± 0.0080 | 16.12 ms | 0.19 ms |
| **Linear SVM** | 0.8839 | 0.8840 | 0.8839 | 0.8839 | 0.8838 | 0.8897 ± 0.0038 | 0.8897 ± 0.0038 | 7.85 ms | 0.17 ms |
| **Random Forest** | 0.8621 | 0.8656 | 0.8621 | 0.8621 | 0.8621 | N/A\* | N/A\* | N/A\* | N/A\* |

> \*Metrik test set Random Forest bersumber dari output `EmotionClassificationNLP.ipynb` (`Accuracy = 0.862134`, `Precision (W) = 0.865580`, `Recall (W) = 0.862134`, `F1 (W) = 0.862081`) beserta confusion matrix unik yang diturunkan dari metrik tersebut. Nilai CV 5-Fold, waktu train/inferensi, dan head-to-head prediksi belum dapat dihitung ulang karena file dataset (`data_clean.csv` / `PRDECT-ID Dataset.csv`) tidak tersedia di direktori kerja dan `best_sentiment_model.pkl` hanya menyimpan model terbaik (`MultinomialNB`).

---

## 3. Naive Bayes vs Logistic Regression

### Metrik & Kecepatan

| Aspek | Naive Bayes | Logistic Regression | Selisih (NB - LR) | Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| Accuracy (Test) | 0.8905 | 0.8848 | +0.0057 (+0,57%) | Naive Bayes lebih tinggi |
| Precision (Weighted) | 0.8907 | 0.8849 | +0.0058 (+0,58%) | Naive Bayes lebih tinggi |
| Recall (Weighted) | 0.8905 | 0.8848 | +0.0057 (+0,57%) | Naive Bayes lebih tinggi |
| F1-Score (Weighted) | 0.8905 | 0.8847 | +0.0058 (+0,58%) | Naive Bayes lebih tinggi |
| F1-Score (Macro) | 0.8904 | 0.8845 | +0.0059 (+0,59%) | Naive Bayes lebih tinggi |
| CV 5-Fold Accuracy | 0.8899 ± 0.0064 | 0.8897 ± 0.0079 | +0.0002 (+0,02%) | Hampir setara; variansi NB lebih kecil |
| Waktu Train | 4.95 ms | 16.12 ms | -11.17 ms | Naive Bayes ~3,26x lebih cepat |
| Waktu Inferensi | 0.14 ms | 0.19 ms | -0.05 ms | Naive Bayes ~1,42x lebih cepat |

### Performa per Kelas

| Kelas | Naive Bayes (P / R / F1) | Logistic Regression (P / R / F1) | Support | Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| `Negative` | 0.9017 / 0.8852 / 0.8934 | 0.8806 / 0.8998 / 0.8901 | 549 | NB unggul di Precision & F1; LR unggul di Recall |
| `Positive` | 0.8788 / 0.8961 / 0.8874 | 0.8896 / 0.8686 / 0.8790 | 510 | NB unggul di Recall & F1; LR unggul di Precision |

### Head-to-Head Prediksi (N = 1.059)

| Agreement | Sama-Sama Benar | Sama-Sama Salah | Hanya NB Benar | Hanya LR Benar |
| :---: | :---: | :---: | :---: | :---: |
| 94,71% | 912 | 91 | 31 | 25 |

---

## 4. Naive Bayes vs Linear SVM

### Metrik & Kecepatan

| Aspek | Naive Bayes | Linear SVM | Selisih (NB - SVM) | Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| Accuracy (Test) | 0.8905 | 0.8839 | +0.0066 (+0,66%) | Naive Bayes lebih tinggi |
| Precision (Weighted) | 0.8907 | 0.8840 | +0.0067 (+0,67%) | Naive Bayes lebih tinggi |
| Recall (Weighted) | 0.8905 | 0.8839 | +0.0066 (+0,66%) | Naive Bayes lebih tinggi |
| F1-Score (Weighted) | 0.8905 | 0.8839 | +0.0066 (+0,66%) | Naive Bayes lebih tinggi |
| F1-Score (Macro) | 0.8904 | 0.8838 | +0.0066 (+0,66%) | Naive Bayes lebih tinggi |
| CV 5-Fold Accuracy | 0.8899 ± 0.0064 | 0.8897 ± 0.0038 | +0.0002 (+0,02%) | Rata-rata setara; variansi SVM paling stabil |
| Waktu Train | 4.95 ms | 7.85 ms | -2.90 ms | Naive Bayes ~1,59x lebih cepat |
| Waktu Inferensi | 0.14 ms | 0.17 ms | -0.03 ms | Naive Bayes ~1,23x lebih cepat |

### Performa per Kelas

| Kelas | Naive Bayes (P / R / F1) | Linear SVM (P / R / F1) | Support | Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| `Negative` | 0.9017 / 0.8852 / 0.8934 | 0.8944 / 0.8798 / 0.8871 | 549 | NB unggul di seluruh metrik |
| `Positive` | 0.8788 / 0.8961 / 0.8874 | 0.8728 / 0.8882 / 0.8805 | 510 | NB unggul di seluruh metrik |

### Head-to-Head Prediksi (N = 1.059)

| Agreement | Sama-Sama Benar | Sama-Sama Salah | Hanya NB Benar | Hanya SVM Benar |
| :---: | :---: | :---: | :---: | :---: |
| 94,05% | 908 | 88 | 35 | 28 |

---

## 5. Naive Bayes vs Random Forest

### Metrik & Kecepatan

| Aspek | Naive Bayes | Random Forest | Selisih (NB - RF) | Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| Accuracy (Test) | 0.8905 | 0.8621 | +0.0284 (+2,84%) | Naive Bayes unggul signifikan |
| Precision (Weighted) | 0.8907 | 0.8656 | +0.0251 (+2,51%) | Naive Bayes unggul signifikan |
| Recall (Weighted) | 0.8905 | 0.8621 | +0.0284 (+2,84%) | Naive Bayes unggul signifikan |
| F1-Score (Weighted) | 0.8905 | 0.8621 | +0.0284 (+2,84%) | Naive Bayes unggul signifikan |
| F1-Score (Macro) | 0.8904 | 0.8621 | +0.0283 (+2,83%) | Naive Bayes unggul signifikan |
| CV 5-Fold Accuracy | 0.8899 ± 0.0064 | N/A\* | N/A\* | Membutuhkan `data_clean.csv` untuk menjalankan CV |
| Waktu Train | 4.95 ms | N/A\* | N/A\* | Membutuhkan `data_clean.csv` untuk benchmark waktu |
| Waktu Inferensi | 0.14 ms | N/A\* | N/A\* | Membutuhkan `data_clean.csv` untuk benchmark waktu |

### Performa per Kelas

| Kelas | Naive Bayes (P / R / F1) | Random Forest (P / R / F1) | Support | Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| `Negative` | 0.9017 / 0.8852 / 0.8934 | 0.9022 / 0.8233 / 0.8610 | 549 | NB unggul jauh di Recall & F1; RF unggul tipis di Precision |
| `Positive` | 0.8788 / 0.8961 / 0.8874 | 0.8262 / 0.9039 / 0.8633 | 510 | NB unggul jauh di Precision & F1; RF unggul tipis di Recall |

### Head-to-Head Prediksi (N = 1.059)

| Agreement | Sama-Sama Benar | Sama-Sama Salah | Hanya NB Benar | Hanya RF Benar |
| :---: | :---: | :---: | :---: | :---: |
| N/A\* | N/A\* | N/A\* | N/A\* | N/A\* |

> \*Perbandingan prediksi per sampel antara Naive Bayes (`943` benar) dan Random Forest (`913` benar, selisih bersih `+30` prediksi benar untuk Naive Bayes) membutuhkan file dataset `data_clean.csv` untuk mengeksekusi ulang prediksi pada test set.

---

## 6. Confusion Matrix (Test Set, N = 1.059)

| Model | TN (`Neg -> Neg`) | FP (`Neg -> Pos`) | FN (`Pos -> Neg`) | TP (`Pos -> Pos`) |
| :--- | :---: | :---: | :---: | :---: |
| **Naive Bayes** | 486 | 63 | 53 | 457 |
| **Logistic Regression** | **494** | **55** | 67 | 443 |
| **Linear SVM** | 483 | 66 | 57 | 453 |
| **Random Forest** | 452 | 97 | **49** | **461** |

---

## 7. Ringkasan Kesimpulan

| Kriteria | Pemenang | Catatan |
| :--- | :--- | :--- |
| Akurasi & F1 Test Set | Naive Bayes | Tertinggi (`0.8905`), unggul `+2,84%` atas Random Forest (`0.8621`) |
| Rata-Rata CV 5-Fold | Naive Bayes | Tertinggi tipis (`0.8899` vs `0.8897` pada LR & SVM; RF belum diukur\*) |
| Stabilitas Antar-Fold (CV Std) | Linear SVM | Variansi terendah (`±0.0038`; RF belum diukur\*) |
| Kecepatan Train & Inferensi | Naive Bayes | Tercepat (`4.95 ms` train, `0.14 ms` inferensi; RF belum diukur\*) |
| Deteksi Kelas `Positive` (TP / Recall) | Random Forest | TP tertinggi (`461`, Recall `0.9039`), namun FP juga tertinggi (`97`) |