# Algoritma 1
# input nilai awal yang merupakan angka yang paling besar
x_awal = 100000.0

# input nilai selanjutnya yang merupakan angka yang kecil
x_selanjutnya = 0.00001

# melakukan perulangan angka 0.00001 sebanyak 100000 kali
for _ in range(100000):
    x_awal += x_selanjutnya

# cetak hasil
print(f"Hasil algoritma 1 : {x_awal}")



# Algoritma 2
total = 0.0

# input nilai awal yang merupakan angka kecil
x_kecil = 0.00001

# jumlahkan dulu angka kecil sebanyak 100000 kali (dengan perkalian)
total = x_kecil * 100000

# tambahkan nilai besar (100000)
total += 100000.0

# cetak hasil
print(f"Hasil algoritma 2 : {total}")
