import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load Data
# Ganti 'minat_baca_indonesia.csv' dengan path file Anda
df = pd.read_csv('c:/Users/asusa/Downloads/TGM 2020-2023_eng.csv', sep=';', decimal=',')

# Tampilkan preview data
print("Preview Data:")
print(df.head())

# 2. Clean Data
# Rename columns to match the code expectations
df = df.rename(columns={
    'Provinsi': 'wilayah',
    'Year': 'tahun',
    'Tingkat Kegemaran Membaca (Reading Interest)': 'persentase_minat_baca'
})

# Hapus baris dengan nilai kosong di kolom kunci
df = df.dropna(subset=['tahun', 'wilayah', 'persentase_minat_baca'])

# Hapus duplikat
df = df.drop_duplicates()

# Konversi kolom 'tahun' ke integer jika belum
df['tahun'] = df['tahun'].astype(int)

# Tangani outlier: Misalnya, persentase di luar 0-100
df = df[(df['persentase_minat_baca'] >= 0) & (df['persentase_minat_baca'] <= 100)]

print("Data setelah cleaning:")
print(df.info())

# 3. Analyze Data
# Statistik dasar
print("Statistik Deskriptif:")
print(df.describe())

# Bandingkan rata-rata minat baca per tahun
rata_rata_per_tahun = df.groupby('tahun')['persentase_minat_baca'].mean()
print("Rata-rata Minat Baca per Tahun:")
print(rata_rata_per_tahun)

# Agregasi berdasarkan wilayah dan tahun
agregat_wilayah = df.groupby(['wilayah', 'tahun'])['persentase_minat_baca'].mean().unstack()
print("Agregat per Wilayah:")
print(agregat_wilayah)

# Hitung perubahan dari 2022 ke 2023
if 2022 in rata_rata_per_tahun.index and 2023 in rata_rata_per_tahun.index:
    perubahan = rata_rata_per_tahun[2023] - rata_rata_per_tahun[2022]
    print(f"Perubahan rata-rata minat baca dari 2022 ke 2023: {perubahan:.2f}%")

# 4. Visualize Data
# Grafik batang rata-rata per tahun
rata_rata_per_tahun.plot(kind='bar', color=['blue', 'green'])
plt.title('Rata-rata Minat Baca Indonesia (2022 vs 2023)')
plt.ylabel('Persentase Minat Baca (%)')
plt.xlabel('Tahun')
plt.show()

# Grafik garis per wilayah (jika ada beberapa wilayah)
if not agregat_wilayah.empty:
    agregat_wilayah.plot(kind='line', marker='o')
    plt.title('Minat Baca per Wilayah (2022-2023)')
    plt.ylabel('Persentase Minat Baca (%)')
    plt.xlabel('Tahun')
    plt.legend(title='Wilayah')
    plt.show()

# 5. Export Hasil
# Simpan data yang diproses ke CSV baru
df.to_csv('minat_baca_diproses.csv', index=False)
print("Data diproses telah disimpan ke 'minat_baca_diproses.csv'")