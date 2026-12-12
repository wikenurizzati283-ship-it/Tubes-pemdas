from database import kategori_perhitungan


def tampilkan_kategori_perhitungan():
    print("\n=== KATEGORI PERHITUNGAN ===")

    data = kategori_perhitungan

    for kategori in data:
        print(f"ID         : {kategori['id']}")
        print(f"Nama       : {kategori['nama']}")
        print(f"Persentase : {kategori['persentase']}%")
        print("-----------------------------")


if __name__ == "__main__":
    tampilkan_kategori_perhitungan()