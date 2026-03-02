# Fungsi matematika yang akan dicari nilai akarnya
def function(x):
    return x**3 - 2*x**2 - 7*x

# Membuat fungsi bisection
def bisection_func(f, a, b, tol=1e-7, max_iter=100):
    if f(a)*f(b) >= 0:
        print("Tidak ada nilai akar di rentang ini, cari yang lain.")

    # Iterasi awal
    iterasi = 0

    # Logika utama bisection
    while iterasi < max_iter:
        c = (a+b)/2.0

        # f merujuk pada fungsi function
        # Fungsi bernilai nol, artinya c merupakan akar
        if f(c) == 0:
            return c
        
        # Perkalian fungsi bernilai negatif artinya ada akar di antara nilai
        elif f(a) * f(c) < 0:
            b=c         # Mengubah batas atas rentang menjadi titik tengah

        else:
            a = c       # Mengubah batas bawah rentang menjadi titik tengah

        # Menambah iterasi
        iterasi += 1
        print(f"Iterasi ke {iterasi}: a = {a:.7f}, b = {b:.7f}, c = {c:.7f}, f(c) = {f(c):.7f}")

    return (a+b)/2.0

# Input pengguna
batas_bawah = float(input("Masukkan batas bawah: "))
batas_atas = float(input("Masukkan batas atas: "))
toleransi = float(input("Masukkan nilai toleransi (dalam desimal): "))

print(f"Mencari nilai akar pada rentang {batas_bawah} hingga {batas_atas}")

# Memanggil fungsi bisection
akar = bisection_func(function, batas_bawah, batas_atas, toleransi)

# Hanya akan terjadi jika variabel akar bernilai
if akar is not None:
    print(f"Nilai akar yang ditemukan pada rentang {batas_bawah} hingga {batas_atas} adalah: {akar:.7f}")