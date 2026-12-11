ROLE = [
    {"id": 1, "nama": "Owner"},
    {"id": 2, "nama": "Kasir"},
]

role = ROLE
users = [
    {"id": 1, "username": "owner", "password": "1234", "nama": "Pemilik", "id_role": 1},
    {"id": 2, "username": "kasir", "password": "1234", "nama": "Kasir", "id_role": 2},
]

kategori_hidangan = [
    {"id": 1, "nama": "Makanan"},
    {"id": 2, "nama": "Minuman"},
    {"id": 3, "nama": "Snack"},
]

hidangan = [
    {"id": 1, "nama": "Nasi Goreng", "id_kategori": 1, "harga_dasar": 15000, "recommended": True, "best_seller": True, "active": True},
    {"id": 2, "nama": "Mie Goreng", "id_kategori": 1, "harga_dasar": 13000, "recommended": False, "best_seller": True, "active": True},
    {"id": 3, "nama": "Es Teh", "id_kategori": 2, "harga_dasar": 4000, "recommended": False, "best_seller": True, "active": True},
    {"id": 4, "nama": "Kopi Susu", "id_kategori": 2, "harga_dasar": 7000, "recommended": True, "best_seller": False, "active": True},
    {"id": 5, "nama": "Kentang Goreng", "id_kategori": 3, "harga_dasar": 10000, "recommended": False, "best_seller": False, "active": True},
]

kategori_penyajian = [
    {"id": 1, "nama": "Dine In"},
    {"id": 2, "nama": "Take Away"},
]

metode_pembayaran = [
    {"id": 1, "nama": "Tunai", "beban_persen": 0},
    {"id": 2, "nama": "QRIS", "beban_persen": 1},
    {"id": 3, "nama": "Debit", "beban_persen": 2},
]

kategori_perhitungan = [
    {"id": 1, "nama": "Target Profit", "persentase": 20, "persen": 20},
    {"id": 2, "nama": "Biaya Tenaga Kerja", "persentase": 20, "persen": 20},
    {"id": 3, "nama": "Biaya Operasional", "persentase": 25, "persen": 25},
    {"id": 4, "nama": "Komisi Order Online", "persentase": 20, "persen": 20},
    {"id": 5, "nama": "Biaya Layanan", "persentase": 5, "persen": 5},
    {"id": 6, "nama": "Pajak Restoran", "persentase": 10, "persen": 10},
]
kategori_persentase = kategori_perhitungan
persentase_penyajian = [
    {"id": 1, "id_kategori_penyajian": 1, "id_kategori_persentase": 5},
    {"id": 2, "id_kategori_penyajian": 1, "id_kategori_persentase": 6},
    {"id": 3, "id_kategori_penyajian": 2, "id_kategori_persentase": 6},
]

transaksi = []
transaksi_detail = []


def cari_data(data, id_data):
    for item in data:
        if item["id"] == id_data:
            return item
    return None


def rupiah(nilai):
    return f"Rp{nilai:,.0f}".replace(",", ".")
