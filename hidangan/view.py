from database import hidangan, kategori_hidangan, cari_data, rupiah
from hidangan.core import ambil_hidangan, harga_jual


def tampilkan_hidangan(id_kategori=None):
    print("\n=== DAFTAR HIDANGAN ===")
    for menu in ambil_hidangan(id_kategori):
        kat = cari_data(kategori_hidangan, menu["id_kategori"])
        tanda = " [Recommended]" if menu["recommended"] else ""
        if menu["best_seller"]:
            tanda += " [Best Seller]"
        print(f'{menu["id"]:2}. {menu["nama_hidangan"]} | {kat["nama_hidangan"]} | '
              f'{rupiah(harga_jual(menu))}{tanda}')