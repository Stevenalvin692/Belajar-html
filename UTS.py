# Aplikasi Penilaian Siswa - UTS Pemrograman Terstruktur
# Nama: Juan Alvin Landhika Oktavianus
# GitHub: https://github.com/[Stevenalvin692]

# Input data siswa
nama = input("Masukkan nama lengkap Anda: ")

# Menentukan KKM (Minimal Kelulusan)
while True:
    try:
        kkm = float(input("Masukkan KKM (Kriteria Ketuntasan Minimal): "))
        if kkm >= 0 and kkm <= 100:
            break
        else:
            print("KKM harus antara 0 hingga 100!")
    except ValueError:
        print("Input tidak valid! Masukkan angka.")

# Input nilai UTS dan UAS dengan validasi rentang 0–100
while True:
    try:
        uts = float(input("Masukkan nilai UTS (0–100): "))
        if 0 <= uts <= 100:
            break
        else:
            print("Nilai UTS harus antara 0 hingga 100!")
    except ValueError:
        print("Input tidak valid! Masukkan angka.")

while True:
    try:
        uas = float(input("Masukkan nilai UAS (0–100): "))
        if 0 <= uas <= 100:
            break
        else:
            print("Nilai UAS harus antara 0 hingga 100!")
    except ValueError:
        print("Input tidak valid! Masukkan angka.")

# Perhitungan nilai akhir
nilai_akhir = (uts * 0.4) + (uas * 0.6)

# Menentukan status kelulusan
if nilai_akhir >= kkm and uts >= 40 and uas >= 40:
    status = "LULUS"
else:
    status = "GAGAL"
    if nilai_akhir < kkm:
        print(f"Anda gagal karena nilai akhir Anda {nilai_akhir:.2f} kurang dari KKM {kkm}.")
    if uts < 40:
        print("Anda gagal karena nilai UTS Anda kurang dari 40.")
    if uas < 40:
        print("Anda gagal karena nilai UAS Anda kurang dari 40.")

# Menampilkan hasil
print("\n" + "="*40)
print(" HASIL PENILAIAN SISWA")
print("="*40)
print(f"Nama Lengkap Siswa : {nama}")
print(f"Nilai UTS : {uts}")
print(f"Nilai UAS : {uas}")
print(f"Nilai Akhir : {nilai_akhir:.2f}")
print(f"Status : {status}")
print("="*40)