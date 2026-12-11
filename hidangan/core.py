from database import hidangan, kategori_hidangan, cari_data, rupiah

def ambil_hidangan(id_kategori=None):
    return [m for m in hidangan if m["active"] and
            (id_kategori is None or m["id_kategori"] == id_kategori)]

def harga_jual(menu):
    # Harga jual mengikuti markup 65% pada file utama.
    return round(menu["harga_dasar"] * 1.65)