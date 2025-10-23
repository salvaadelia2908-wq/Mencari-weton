import datetime

# Daftar hari pasaran dan hari dalam minggu
hari_pasaran = ['Legi', 'Pahing', 'Pon', 'Wage', 'Kliwon']
hari_dalam_minggu = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']

# Fungsi untuk menghitung weton Jawa berdasarkan tanggal lahir
def hitung_weton(tanggal_lahir):
    # Menghitung jumlah hari sejak 1 Januari 1900 (atau tanggal acuan lain)
    tanggal_acuan = datetime.date(1900, 1, 1)
    delta = tanggal_lahir - tanggal_acuan

    # Menghitung hari dalam minggu (Senin=0, Minggu=6)
    hari_dalam_minggu_index = (delta.days % 7)
    hari_weton = hari_dalam_minggu[hari_dalam_minggu_index]

    # Menghitung hari pasaran (Legi=0, Pahing=1, dst)
    pasaran_index = (delta.days % 5)
    pasaran_weton = hari_pasaran[pasaran_index]

    return hari_weton, pasaran_weton

# Fungsi untuk menerima input dari pengguna
def input_tanggal_lahir():
    # Input tanggal lahir dengan format YYYY-MM-DD
    tanggal_str = input("Masukkan tanggal lahir (YYYY-MM-DD): ")
    try:
        # Mengubah input string menjadi objek date
        tahun, bulan, hari = map(int, tanggal_str.split('-'))
        tanggal_lahir = datetime.date(tahun, bulan, hari)
        
        # Menghitung weton
        hari_weton, pasaran_weton = hitung_weton(tanggal_lahir)
        print(f"Weton Anda adalah: {hari_weton} {pasaran_weton}")
    except ValueError:
        print("Format tanggal tidak valid! Pastikan menggunakan format YYYY-MM-DD.")

# Menjalankan program
input_tanggal_lahir()
