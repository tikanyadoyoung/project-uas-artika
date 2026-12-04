# =====================================
#       APLIKASI PERPUSTAKAAN MINI
# =====================================

daftar_buku = []

# 1. FUNGSI TAMBAH BUKU
def tambah_buku():
    if len(daftar_buku) >= 10:
        print("Kapasitas buku sudah penuh!")
        return

    print("\n=== TAMBAH DATA BUKU ===")
    judul = input("Masukkan judul buku: ")
    penulis = input("Masukkan nama penulis: ")

    buku = {
        "judul": judul,
        "penulis": penulis,
        "status": "Tersedia"
    }

    daftar_buku.append(buku)
    print("Buku berhasil ditambahkan!")


# 2. FUNGSI TAMPILKAN BUKU
def tampilkan_buku():
    print("\n=== DAFTAR BUKU ===")

    if len(daftar_buku) == 0:
        print("Belum ada data buku.")
        return

    for i, buku in enumerate(daftar_buku, start=1):
        print(f"\nNomor   : {i}")
        print(f"Judul   : {buku['judul']}")
        print(f"Penulis : {buku['penulis']}")
        print(f"Status  : {buku['status']}")


# 3. FUNGSI UBAH BUKU
def ubah_buku():
    tampilkan_buku()

    if len(daftar_buku) == 0:
        return

    try:
        nomor = int(input("\nMasukkan nomor buku yang ingin diubah: "))

        if nomor < 1 or nomor > len(daftar_buku):
            print("Nomor buku tidak ditemukan!")
            return

        buku = daftar_buku[nomor - 1]

        buku["judul"] = input("Masukkan judul baru: ")
        buku["penulis"] = input("Masukkan penulis baru: ")

        print("Data buku berhasil diubah!")

    except ValueError:
        print("Masukkan nomor berupa angka!")


# 4. FUNGSI HAPUS BUKU
def hapus_buku():
    tampilkan_buku()

    if len(daftar_buku) == 0:
        return

    try:
        nomor = int(input("\nMasukkan nomor buku yang ingin dihapus: "))

        if nomor < 1 or nomor > len(daftar_buku):
            print("Nomor buku tidak ditemukan!")
            return

        buku = daftar_buku[nomor - 1]

        if buku["status"] == "Dipinjam":
            print("Buku sedang dipinjam dan tidak boleh dihapus!")
            return

        daftar_buku.pop(nomor - 1)
        print("Buku berhasil dihapus!")

    except ValueError:
        print("Masukkan nomor berupa angka!")


# 5. FUNGSI PEMINJAMAN BUKU
def pinjam_buku():
    tampilkan_buku()

    if len(daftar_buku) == 0:
        return

    try:
        nomor = int(input("\nMasukkan nomor buku yang ingin dipinjam: "))

        if nomor < 1 or nomor > len(daftar_buku):
            print("Nomor buku tidak ditemukan!")
            return

        buku = daftar_buku[nomor - 1]

        if buku["status"] == "Dipinjam":
            print("Buku tidak dapat dipinjam karena sedang dipinjam!")
        else:
            buku["status"] = "Dipinjam"
            print("Peminjaman buku berhasil!")

    except ValueError:
        print("Masukkan nomor berupa angka!")


# 6. FUNGSI PENGEMBALIAN BUKU
def kembalikan_buku():
    tampilkan_buku()

    if len(daftar_buku) == 0:
        return

    try:
        nomor = int(input("\nMasukkan nomor buku yang ingin dikembalikan: "))

        if nomor < 1 or nomor > len(daftar_buku):
            print("Nomor buku tidak ditemukan!")
            return

        buku = daftar_buku[nomor - 1]

        if buku["status"] == "Tersedia":
            print("Buku tidak sedang dipinjam!")
        else:
            buku["status"] = "Tersedia"
            print("Buku berhasil dikembalikan!")

    except ValueError:
        print("Masukkan nomor berupa angka!")


# =====================================
#              MENU UTAMA
# =====================================

while True:
    print("\n================================")
    print("       PERPUSTAKAAN MINI")
    print("================================")
    print("1. Tambah Data Buku")
    print("2. Tampilkan Data Buku")
    print("3. Ubah Data Buku")
    print("4. Hapus Data Buku")
    print("5. Peminjaman Buku")
    print("6. Pengembalian Buku")
    print("0. Keluar")
    print("================================")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_buku()

    elif pilihan == "2":
        tampilkan_buku()

    elif pilihan == "3":
        ubah_buku()

    elif pilihan == "4":
        hapus_buku()

    elif pilihan == "5":
        pinjam_buku()

    elif pilihan == "6":
        kembalikan_buku()

    elif pilihan == "0":
        print("Terima kasih telah menggunakan aplikasi!")
        break

    else:
        print("Pilihan tidak valid! Silakan coba lagi.")

        