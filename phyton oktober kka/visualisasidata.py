# 2. Impor library yang dibutuhkan:
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 6. Baca dataset nilai_siswa.csv berikut:
# PERHATIAN: Nama file di sini disesuaikan PERSIS dengan file Anda
FILE_NAME = 'nilai_siswa - nilai_siswa.csv'

try:
    data = pd.read_csv(FILE_NAME)
    print(f"File '{FILE_NAME}' berhasil dimuat.")
    print("-" * 30)

except FileNotFoundError:
    print(f"ERROR: File '{FILE_NAME}' tidak ditemukan. Pastikan file berada di folder yang sama.")
    exit()
except Exception as e:
    print(f"ERROR saat memuat file: {e}")
    exit()


# 8. Tampilkan Informasi data sett
print("\n--- 8. Informasi Dataset ---")
data.info()
print("-" * 30)


# 10. Tampilkan 5 data pertama:
print("\n--- 10. 5 Data Pertama ---")
print(data.head())
print("-" * 30)


# 12. Tampilkan statistik deskriptif dari dataset:
print("\n--- 12. Statistik Deskriptif ---")
# Fungsi describe hanya bekerja pada kolom numerik
print(data.describe())
print("-" * 30)


# 14. Hitung rata-rata, median, dan modus nilai:
try:
    print("\n--- 14. Analisis Nilai Keseluruhan ---")
    rata_rata = data['Nilai'].mean()
    median = data['Nilai'].median()
    # Modus bisa menghasilkan lebih dari satu, kita ambil yang pertama ([0])
    modus = data['Nilai'].mode()[0]

    print(f"Rata-rata: {rata_rata}")
    print(f"Median: {median}")
    print(f"Modus: {modus}")
    print("-" * 30)

except KeyError:
    print("\nERROR: Kolom 'Nilai' tidak ditemukan. Cek ejaan kolom di CSV Anda.")
except Exception as e:
    print(f"\nERROR saat menghitung statistik nilai: {e}")


# 18. Tampilkan nilai maksimum dan minimum per mata pelajaran:
try:
    min_max_mapel = data.groupby('Mapel')['Nilai'].agg(['max', 'min'])
    print("\n--- 18. Nilai Maksimum dan Minimum per Mata Pelajaran ---")
    print(min_max_mapel)
    print("-" * 30)
except KeyError as e:
    print(f"\nERROR: Kolom yang dibutuhkan ('Mapel' atau 'Nilai') tidak ditemukan: {e}. Cek ejaan kolom di CSV Anda.")


# 20. Buat grafik batang (bar chart) rata-rata nilai per mapel:
try:
    print("\n--- 20-26. Visualisasi Rata-Rata Nilai (Bar Chart) ---")

    # Hitung rata-rata nilai per mapel
    rata_mapel = data.groupby('Mapel')['Nilai'].mean()

    # Buat plot batang
    rata_mapel.plot(kind='bar')

    # Tambahkan judul dan label
    plt.title('Rata-Rata Nilai per Mapel')
    plt.xlabel('Mata Pelajaran')
    plt.ylabel('Nilai Rata-Rata')

    # Tampilkan plot
    plt.show()

except Exception as e:
    print(f"\nERROR saat membuat Bar Chart: {e}")


# 27. Buat diagram boxplot untuk melihat sebaran nilai:
try:
    print("\n--- 27-30. Visualisasi Sebaran Nilai (Boxplot) ---")

    # Buat boxplot
    sns.boxplot(x='Mapel', y='Nilai', data=data)

    # Tambahkan judul
    plt.title('Sebaran Nilai per Mata Pelajaran')

    # Tampilkan plot
    plt.show()

except Exception as e:
    print(f"\nERROR saat membuat Boxplot: {e}")


# 31. Simpul