import hashlib

teks = "Halo dunia"

# 1. Ubah string menjadi bytes (UTF-8), lalu hitung hash SHA-256
objek_hash = hashlib.sha256(teks.encode('utf-8'))

# 2. Ambil hasil akhirnya dalam format teks heksadesimal
hasil_hash = objek_hash.hexdigest()

print(f"Teks asli : {teks}")
print(f"SHA-256   : {hasil_hash}")

class HashTable:
    def __init__(self, kapasitas=5):
        # Membuat daftar berisi list kosong sesuai jumlah kapasitas bucket
        self.kapasitas = kapasitas
        self.tabel = [[] for _ in range(self.kapasitas)]

    def _fungsi_hash(self, kunci):
        # Menghitung indeks berdasarkan jumlah nilai ASCII tiap karakter
        total_ascii = sum(ord(karakter) for karakter in str(kunci))
        return total_ascii % self.kapasitas

    def simpan(self, kunci, nilai):
        indeks = self._fungsi_hash(kunci)
        bucket = self.tabel[indeks]

        # Cek apakah kunci sudah ada; jika ya, perbarui nilainya
        for pasangan in bucket:
            if pasangan[0] == kunci:
                pasangan[1] = nilai
                return

        # Jika kunci baru, tambahkan pasangan [kunci, nilai] ke bucket
        bucket.append([kunci, nilai])

    def ambil(self, kunci):
        indeks = self._fungsi_hash(kunci)
        bucket = self.tabel[indeks]

        # Cari kunci di dalam bucket yang sesuai
        for pasangan in bucket:
            if pasangan[0] == kunci:
                return pasangan[1]

        raise KeyError(f"Kunci '{kunci}' tidak ditemukan.")

    def hapus(self, kunci):
        indeks = self._fungsi_hash(kunci)
        bucket = self.tabel[indeks]

        for i, pasangan in enumerate(bucket):
            if pasangan[0] == kunci:
                del bucket[i]
                return True

        raise KeyError(f"Kunci '{kunci}' tidak ditemukan.")

    def tampilkan_struktur(self):
        # Menampilkan isi setiap bucket agar terlihat proses collision-nya
        for indeks, bucket in enumerate(self.tabel):
            print(f"Indeks {indeks}: {bucket}")


# --- Contoh Penggunaan & Simulasi Collision ---
menu = HashTable(kapasitas=5)

menu.simpan("Sate Ayam", 25000)
menu.simpan("Nasi Goreng", 20000)
menu.simpan("Soto Lamongan", 18000)
# Contoh collision: "abc" dan "cba" memiliki jumlah ASCII yang sama
menu.simpan("abc", 10000)
menu.simpan("cba", 15000)

print("=== Struktur Internal Hash Table ===")
menu.tampilkan_struktur()

print("\n=== Pencarian Data ===")
print("Harga Sate Ayam :", menu.ambil("Sate Ayam"))
print("Harga cba       :", menu.ambil("cba"))

menu.hapus("Nasi Goreng")
print("\n=== Setelah Menghapus Nasi Goreng ===")
menu.tampilkan_struktur()