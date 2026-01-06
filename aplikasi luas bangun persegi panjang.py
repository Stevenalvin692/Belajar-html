# kalkulator_luas_persegi_panjang.py

def hitung_luas_persegi_panjang(panjang, lebar):
    """Menghitung luas persegi panjang"""
    return panjang * lebar

def main():
    print("=" * 50)
    print("KALKULATOR LUAS PERSEGI PANJANG")
    print("=" * 50)
    
    while True:
        try:
            print("\nMasukkan ukuran persegi panjang:")
            panjang = float(input("Panjang (cm): "))
            lebar = float(input("Lebar (cm): "))
            
            if panjang <= 0 or lebar <= 0:
                print("Error: Panjang dan lebar harus lebih besar dari 0!")
                continue
            
            luas = hitung_luas_persegi_panjang(panjang, lebar)
            
            print("\n" + "=" * 30)
            print("HASIL PERHITUNGAN")
            print("=" * 30)
            print(f"Panjang: {panjang} cm")
            print(f"Lebar: {lebar} cm")
            print(f"Luas: {luas} cm²")
            print("=" * 30)
            
            # Tampilkan rumus
            print(f"\nRumus: Luas = Panjang × Lebar")
            print(f"Perhitungan: {panjang} × {lebar} = {luas}")
            
        except ValueError:
            print("Error: Masukkan harus berupa angka!")
            continue
        
        # Tanya user apakah ingin menghitung lagi
        ulangi = input("\nHitung lagi? (y/n): ").lower()
        if ulangi != 'y':
            print("\nTerima kasih telah menggunakan kalkulator!")
            break

if "__name__" == "__main__":
    main()