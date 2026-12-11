from database import hidangan, kategori_hidangan, cari_data, rupiah


def tampilkan_hidangan(id_kategori=None):
    print("\n=== DAFTAR HIDANGAN ===")
    for menu in ambil_hidangan(id_kategori):
        kat = cari_data(kategori_hidangan, menu["id_kategori"])
        tanda = " [Recommended]" if menu["recommended"] else ""
        if menu["best_seller"]:
            tanda += " [Best Seller]"
        print(f'{menu["id"]:2}. {menu["nama"]} | {kat["nama"]} | '
              f'{rupiah(harga_jual(menu))}{tanda}')