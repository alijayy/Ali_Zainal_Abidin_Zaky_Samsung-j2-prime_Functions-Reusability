from utils import konversi_suhu

print("=== KONVERSI SUHU ===")
try:
    nilai = float(input("Masukkan nilai suhu: "))
    dari = input("Dari satuan (C/F/K): ").strip()
    ke = input("Ke satuan (C/F/K): ").strip()

    hasil = konversi_suhu(nilai, dari, ke)

    if isinstance(hasil, str): 
        print(hasil)
    else:
        print(f"Hasil: {nilai}\u00B0{dari} = {hasil:.1f}\u00B0{ke}")

except ValueError:
    print("Error: Nilai suhu harus berupa angka.")
