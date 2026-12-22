# CORE: penyimpanan data warkop HARATA.

daftar_hidangan: dict[int, dict[str, int | float | str | bool]] = {
    1: {
        "id_kategori": 1,
        "nama_hidangan": "Mie Bangladesh",
        "deskripsi": "Mie dengan bumbu khas Bangladesh",
        "harga_dasar": 18000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    2: {
        "id_kategori": 1,
        "nama_hidangan": "Mie Bangladesh + telur puding",
        "deskripsi": "Mie Bangladesh dengan telur lembut",
        "harga_dasar": 22000.00,
        "recommended": True,
        "best_seller": True,
        "spicy": False,
        "active": True
    },
    3: {
        "id_kategori": 2,
        "nama_hidangan": "Yamien Ayam + Kuah",
        "deskripsi": "Mie dengan topping ayam dan kuah",
        "harga_dasar": 16000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    4: {
        "id_kategori": 2,
        "nama_hidangan": "Yamien ayam + Kuah baso",
        "deskripsi": "Yamien ayam dengan kuah hangat baso",
        "harga_dasar": 18000.00,
        "recommended": True,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    5: {
        "id_kategori": 3,
        "nama_hidangan": "Nasi Takar Bundo",
        "deskripsi": "Nasi dengan lauk sesuai menu",
        "harga_dasar": 10000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": True,
        "active": True
    },
    6: {
        "id_kategori": 3,
        "nama_hidangan": "Nasi Ayam Goreng",
        "deskripsi": "Nasi dengan ayam goreng",
        "harga_dasar": 10000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    7: {
        "id_kategori": 4,
        "nama_hidangan": "Indomie soto",
        "deskripsi": "Mi instan soto",
        "harga_dasar": 8000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    8: {
        "id_kategori": 4,
        "nama_hidangan": "Indomie Goreng",
        "deskripsi": "Mi instan goreng",
        "harga_dasar": 8000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    9: {
        "id_kategori": 5,
        "nama_hidangan": "Baso Goreng",
        "deskripsi": "Baso yang digoreng disajikan sebagai cemilan",
        "harga_dasar": 12000.00,
        "recommended": True,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    10: {
        "id_kategori": 5,
        "nama_hidangan": "Mix Flatter",
        "deskripsi": "Kentang, sosis, nugget",
        "harga_dasar": 20000.00,
        "recommended": False,
        "best_seller": True,
        "spicy": False,
        "active": True
    },
    11: {
        "id_kategori": 6,
        "nama_hidangan": "Pisang Bakar Coklat",
        "deskripsi": "Pisang bakar dengan olesan dan taburan coklat",
        "harga_dasar": 10000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    12: {
        "id_kategori": 6,
        "nama_hidangan": "Roti Bakar Coklat",
        "deskripsi": "Roti bakar isian coklat manis",
        "harga_dasar": 10000.00,
        "recommended": True,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    13: {
        "id_kategori": 7,
        "nama_hidangan": "Kopi Susu WH",
        "deskripsi": "Minuman kopi khas",
        "harga_dasar": 10000.00,
        "recommended": True,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    14: {
        "id_kategori": 7,
        "nama_hidangan": "Teh Tarik",
        "deskripsi": "Minuman dengan campuran susu",
        "harga_dasar": 9000.00,
        "recommended": True,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    15: {
        "id_kategori": 8,
        "nama_hidangan": "Squash Mangga",
        "deskripsi": "Minuman segar rasa mangga",
        "harga_dasar": 10000.00,
        "recommended": False,
        "best_seller": True,
        "spicy": False,
        "active": True
    },
    16: {
        "id_kategori": 8,
        "nama_hidangan": "squash Strawberry",
        "deskripsi": "Minuman segar rasa strawberry",
        "harga_dasar": 10000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    17: {
        "id_kategori": 9,
        "nama_hidangan": "Milkshake Coklat",
        "deskripsi": "Susu kocok rasa coklat",
        "harga_dasar": 15000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    18: {
        "id_kategori": 9,
        "nama_hidangan": "Milkshake Strawberry",
        "deskripsi": "Susu kocok rasa strawberry",
        "harga_dasar": 15000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    19: {
        "id_kategori": 10,
        "nama_hidangan": "Good Day Cappucino",
        "deskripsi": "Kopi instan",
        "harga_dasar": 8000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    20: {
        "id_kategori": 10,
        "nama_hidangan": "Good Day Freeze",
        "deskripsi": "Kopi instan",
        "harga_dasar": 8000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    21: {
        "id_kategori": 11,
        "nama_hidangan": "Teh manis",
        "deskripsi": "Minuman teh yang dicampur gula",
        "harga_dasar": 5000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    22: {
        "id_kategori": 11,
        "nama_hidangan": "Lemon Tea",
        "deskripsi": "Minuman teh perpaduan rasa lemon",
        "harga_dasar": 5000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    23: {
        "id_kategori": 12,
        "nama_hidangan": "Air Mineral",
        "deskripsi": "Minuman dalam kemasan",
        "harga_dasar": 5000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    },
    24: {
        "id_kategori": 12,
        "nama_hidangan": "Kukubima",
        "deskripsi": "Minuman cepat saji",
        "harga_dasar": 5000.00,
        "recommended": False,
        "best_seller": False,
        "spicy": False,
        "active": True
    }
}


def tampilkan_semua_hidangan():
    return daftar_hidangan


def cari_hidangan(id_hidangan):
    return daftar_hidangan.get(id_hidangan)


def tambah_hidangan(data):
    id_baru = max(daftar_hidangan.keys(), default=0) + 1
    daftar_hidangan[id_baru] = data
    return id_baru


def ubah_hidangan(id_hidangan, data):
    if id_hidangan in daftar_hidangan:
        daftar_hidangan[id_hidangan].update(data)
        return True
    return False


def hapus_hidangan(id_hidangan):
    if id_hidangan in daftar_hidangan:
        daftar_hidangan[id_hidangan]["active"] = False
        return True
    return False


kategori_penyajian = [
    {"id": 1, "nama": "Dine In"},
    {"id": 2, "nama": "Take Away"},
    {"id": 3, "nama": "Online Order"},
]

kategori_perhitungan = [
    {"id": 1, "nama": "Target Profit", "persentase": 20},
    {"id": 2, "nama": "Biaya Tenaga Kerja", "persentase": 20},
    {"id": 3, "nama": "Biaya Operasional", "persentase": 25},
    {"id": 4, "nama": "Komisi Order Online", "persentase": 20},
    {"id": 5, "nama": "Biaya Layanan", "persentase": 5},
    {"id": 6, "nama": "Pajak Restoran", "persentase": 10},
]

persentase_penyajian = [
    {"id": 1, "id_kategori_penyajian": 1, "id_kategori_persentase": 1},
    {"id": 2, "id_kategori_penyajian": 1, "id_kategori_persentase": 2},
    {"id": 3, "id_kategori_penyajian": 1, "id_kategori_persentase": 3},
    {"id": 4, "id_kategori_penyajian": 1, "id_kategori_persentase": 4},
    {"id": 5, "id_kategori_penyajian": 1, "id_kategori_persentase": 5},
    {"id": 6, "id_kategori_penyajian": 1, "id_kategori_persentase": 6},
    {"id": 7, "id_kategori_penyajian": 2, "id_kategori_persentase": 1},
    {"id": 8, "id_kategori_penyajian": 2, "id_kategori_persentase": 2},
    {"id": 9, "id_kategori_penyajian": 2, "id_kategori_persentase": 3},
    {"id": 10, "id_kategori_penyajian": 3, "id_kategori_persentase": 1},
    {"id": 11, "id_kategori_penyajian": 3, "id_kategori_persentase": 2},
    {"id": 12, "id_kategori_penyajian": 3, "id_kategori_persentase": 3},
    {"id": 13, "id_kategori_penyajian": 3, "id_kategori_persentase": 4},
    {"id": 14, "id_kategori_penyajian": 3, "id_kategori_persentase": 6},
]