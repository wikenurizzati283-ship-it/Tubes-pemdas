def ambil_metode(id_metode):
    return cari_data(metode_pembayaran, id_metode)

def hitung_biaya_metode(total, metode):
    return round(total * metode["beban_persen"] / 100)