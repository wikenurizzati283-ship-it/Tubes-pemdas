def tampilkan_kategori_perhitungan():
    print("\n=== KATEGORI PERHITUNGAN ===")

    data = get_all_kategori_perhitungan()

    for kategori in data:
        print(f"ID         : {kategori['id']}")
        print(f"Nama       : {kategori['nama']}")
        print(f"Persentase : {kategori['persentase']}%")
        print("-----------------------------")


if _name_ == "_main_":
    tampilkan_kategori_perhitungan()