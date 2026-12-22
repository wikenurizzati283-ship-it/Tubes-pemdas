from .core import (
    tampilkan_semua_hidangan,
    cari_hidangan
)


def tampilkan_menu_hidangan():
    print("\n========== DAFTAR HIDANGAN WARKOP HARATA ==========")

    data_hidangan = tampilkan_semua_hidangan()

    for id_hidangan, data in data_hidangan.items():
        if data["active"]:
            print("-" * 50)
            print(f"ID          : {id_hidangan}")
            print(f"Nama        : {data['nama_hidangan']}")
            print(f"Deskripsi   : {data['deskripsi']}")
            print(f"Harga       : Rp{data['harga_dasar']:,.0f}")
            print(f"Recommended : {data['recommended']}")
            print(f"Best Seller : {data['best_seller']}")
            print(f"Spicy       : {data['spicy']}")


def tampilkan_detail_hidangan(id_hidangan):
    data = cari_hidangan(id_hidangan)

    if data and data["active"]:
        print("\n========== DETAIL HIDANGAN ==========")
        print(f"Nama      : {data['nama_hidangan']}")
        print(f"Deskripsi : {data['deskripsi']}")
        print(f"Harga     : Rp{data['harga_dasar']:,.0f}")
    else:
        print("Hidangan tidak ditemukan.")