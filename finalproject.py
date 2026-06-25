import csv
from collections import deque

FILE_CSV = "inventori_gudang.csv"

# =========================
# INISIALISASI FILE CSV
# =========================
def init_file():
    try:
        with open(FILE_CSV, "x", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                "ID_Barang",
                "Nama_Barang",
                "Kategori",
                "Stok",
                "Harga_Satuan",
                "Total_Nilai",
                "Status"
            ])

    except FileExistsError:
        pass


# =========================
# LOAD DATA
# =========================
def load_data():
    data = []

    try:
        with open(FILE_CSV, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            data = list(reader)

    except FileNotFoundError:
        pass

    return data


# =========================
# SAVE DATA
# =========================
def save_data(data):
    with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:

        fieldnames = [
            "ID_Barang",
            "Nama_Barang",
            "Kategori",
            "Stok",
            "Harga_Satuan",
            "Total_Nilai",
            "Status"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


# =========================
# CREATE
# =========================
def tambah_barang():
    data = load_data()

    id_barang = input("ID Barang       : ")
    nama = input("Nama Barang     : ")
    kategori = input("Kategori        : ")
    stok = int(input("Jumlah Stok     : "))
    harga = int(input("Harga Satuan    : "))

    total = stok * harga

    status = "Tersedia"
    if stok == 0:
        status = "Habis"

    barang = {
        "ID_Barang": id_barang,
        "Nama_Barang": nama,
        "Kategori": kategori,
        "Stok": stok,
        "Harga_Satuan": harga,
        "Total_Nilai": total,
        "Status": status
    }

    data.append(barang)
    save_data(data)

    print("\nData berhasil ditambahkan!")


# =========================
# READ
# =========================
def tampilkan_data():
    data = load_data()

    if not data:
        print("Belum ada data.")
        return

    print("\n===== DATA INVENTORI =====")

    for item in data:
        print("-" * 40)
        print("ID Barang     :", item["ID_Barang"])
        print("Nama Barang   :", item["Nama_Barang"])
        print("Kategori      :", item["Kategori"])
        print("Stok          :", item["Stok"])
        print("Harga         : Rp", item["Harga_Satuan"])
        print("Total Nilai   : Rp", item["Total_Nilai"])
        print("Status        :", item["Status"])


# =========================
# SEARCHING (HASH MAP)
# =========================
def cari_barang():
    data = load_data()

    hashmap = {}

    for item in data:
        hashmap[item["ID_Barang"]] = item

    kode = input("Masukkan ID Barang : ")

    if kode in hashmap:

        print("\nDATA DITEMUKAN")
        print("-" * 30)

        for k, v in hashmap[kode].items():
            print(f"{k} : {v}")

    else:
        print("Data tidak ditemukan.")


# =========================
# UPDATE
# =========================
def update_barang():
    data = load_data()

    kode = input("Masukkan ID Barang : ")

    ditemukan = False

    for item in data:

        if item["ID_Barang"] == kode:

            print("\nMasukkan Data Baru")

            item["Nama_Barang"] = input(
                "Nama Barang : "
            )

            item["Kategori"] = input(
                "Kategori    : "
            )

            stok = int(input(
                "Stok        : "
            ))

            harga = int(input(
                "Harga       : "
            ))

            item["Stok"] = stok
            item["Harga_Satuan"] = harga
            item["Total_Nilai"] = stok * harga

            if stok == 0:
                item["Status"] = "Habis"
            else:
                item["Status"] = "Tersedia"

            ditemukan = True
            break

    if ditemukan:
        save_data(data)
        print("Data berhasil diupdate.")
    else:
        print("Data tidak ditemukan.")


# =========================
# DELETE
# =========================
def hapus_barang():
    data = load_data()

    kode = input("Masukkan ID Barang : ")

    data_baru = []

    for item in data:
        if item["ID_Barang"] != kode:
            data_baru.append(item)

    save_data(data_baru)

    print("Data berhasil dihapus.")


# =========================
# SORTING
# =========================
def sorting_nilai():
    data = load_data()

    data.sort(
        key=lambda x: int(x["Total_Nilai"]),
        reverse=True
    )

    print("\n===== NILAI STOK TERBESAR =====")

    for item in data:
        print(
            item["ID_Barang"],
            "-",
            item["Nama_Barang"],
            "- Rp",
            item["Total_Nilai"]
        )


# =========================
# QUEUE
# =========================
antrian = deque()


def tambah_antrian():
    nama = input("Nama Permintaan Barang : ")

    antrian.append(nama)

    print("Permintaan masuk antrian.")


def layani_antrian():
    if antrian:
        print("Melayani :", antrian.popleft())
    else:
        print("Antrian kosong.")


def lihat_antrian():
    if not antrian:
        print("Antrian kosong.")

    else:
        print("\n===== ANTRIAN =====")

        for i, nama in enumerate(antrian, start=1):
            print(f"{i}. {nama}")


# =========================
# MENU
# =========================
def menu():

    init_file()

    while True:

        print("\n")
        print("=" * 50)
        print(" SISTEM INFORMASI INVENTORI GUDANG ")
        print("=" * 50)

        print("1. Tambah Barang")
        print("2. Tampilkan Data")
        print("3. Cari Barang")
        print("4. Update Barang")
        print("5. Hapus Barang")
        print("6. Urutkan Nilai Stok")
        print("7. Tambah Antrian")
        print("8. Layani Antrian")
        print("9. Lihat Antrian")
        print("0. Keluar")

        pilih = input("Pilih Menu : ")

        if pilih == "1":
            tambah_barang()

        elif pilih == "2":
            tampilkan_data()

        elif pilih == "3":
            cari_barang()

        elif pilih == "4":
            update_barang()

        elif pilih == "5":
            hapus_barang()

        elif pilih == "6":
            sorting_nilai()

        elif pilih == "7":
            tambah_antrian()

        elif pilih == "8":
            layani_antrian()

        elif pilih == "9":
            lihat_antrian()

        elif pilih == "0":
            print("Terima kasih.")
            break

        else:
            print("Pilihan tidak tersedia.")


menu()