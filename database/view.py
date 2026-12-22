from . import core


kategori_hidangan = [
    {"id": 1, "nama": "Mie"},
    {"id": 2, "nama": "Yamien"},
    {"id": 3, "nama": "Nasi"},
    {"id": 4, "nama": "Indomie"},
    {"id": 5, "nama": "Cemilan Goreng"},
    {"id": 6, "nama": "Roti dan Pisang Bakar"},
    {"id": 7, "nama": "Kopi"},
    {"id": 8, "nama": "Squash"},
    {"id": 9, "nama": "Milkshake"},
    {"id": 10, "nama": "Good Day"},
    {"id": 11, "nama": "Es Teh"},
    {"id": 12, "nama": "Minuman Kemasan"},
]

hidangan = []
for _id, _data in core.daftar_hidangan.items():
    hidangan.append({
        "id": _id,
        "id_kategori": _data["id_kategori"],
        "nama": _data["nama_hidangan"],
        "deskripsi": _data["deskripsi"],
        "harga_dasar": _data["harga_dasar"],
        "recommended": _data["recommended"],
        "best_seller": _data["best_seller"],
        "spicy": _data["spicy"],
        "active": _data["active"],
    })

kategori_penyajian = core.kategori_penyajian
kategori_perhitungan = core.kategori_perhitungan
persentase_penyajian = core.persentase_penyajian

metode_pembayaran = [
    {"id": 1, "nama": "Tunai", "beban_persen": 0},
    {"id": 2, "nama": "QRIS", "beban_persen": 0.7},
    {"id": 3, "nama": "Debit/Kredit", "beban_persen": 1.5},
]

role = [
    {"id": 1, "nama": "Owner"},
    {"id": 2, "nama": "Kasir"},
]

users = [
    {"id": 1, "nama": "Owner Warung", "username": "owner", "password": "1234", "id_role": 1},
    {"id": 2, "nama": "Kasir Warung", "username": "kasir", "password": "1234", "id_role": 2},
]

transaksi = []
transaksi_detail = []


def cari_data(data, id_data):
    return next((item for item in data if item["id"] == id_data), None)


def rupiah(nilai):
    return f"Rp{nilai:,.0f}".replace(",", ".")