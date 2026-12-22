import json
from pathlib import Path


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
    {"id": 1, "nama_hidangan": "Special Mie Bangladesh"},
    {"id": 2, "nama_hidangan": "Yamien"},
    {"id": 3, "nama_hidangan": "Nasi Nasian"},
    {"id": 4, "nama_hidangan": "Indomie"},
    {"id": 5, "nama_hidangan": "Cemilan Asin"},
    {"id": 6, "nama_hidangan": "Cemilan Manis"},
    {"id": 7, "nama_hidangan": "Minuman Khas"},
    {"id": 8, "nama_hidangan": "Squash"},
    {"id": 9, "nama_hidangan": "Susu Susuan"},
    {"id": 10, "nama_hidangan": "Warkop Banget"},
    {"id": 11, "nama_hidangan": "Teh Teh-an"},
    {"id": 12, "nama_hidangan": "Lain-lain"},
]

hidangan = [
    # ================= MAKANAN =================
    # Special Mie Bangladesh
    {"id": 1, "nama_hidangan": "Mie Bangladesh",
     "id_kategori": 1,
     "harga_dasar": 18000.00,
     "active": True,
     "recommended": True,
     "best_seller": True},
    {"id": 2, "nama_hidangan": "Mie Bangladesh + Telur Puding",
     "id_kategori": 1,
     "harga_dasar": 22000.00,
     "active": True,
     "recommended": True,
     "best_seller": False},

    # Yamien 
    {"id": 3, "nama_hidangan": "Yamien Ayam + Kuah (Manis/Asin)",
     "id_kategori": 2,
     "harga_dasar": 16000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},
    {"id": 4, "nama_hidangan": "Yamien Ayam + Kuah Bakso (Manis/Asin)",
     "id_kategori": 2,
     "harga_dasar": 18000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},

    # Nasi Nasian
    {"id": 5, "nama_hidangan": "Nasi Bakar Bundo",
     "id_kategori": 3,
     "harga_dasar": 10000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},
    {"id": 6, "nama_hidangan": "Nasi Ayam Goreng",
     "id_kategori": 3,
     "harga_dasar": 10000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},

     # Indomie
    {"id": 7, "nama_hidangan": "Indomie Soto",
        "id_kategori": 4,
        "harga_dasar": 8000.00,
        "active": True,
        "recommended": False,
        "best_seller": False},
        {"id": 8, "nama_hidangan": "Indomie Goreng", 
        "id_kategori": 4,
        "harga_dasar": 8000.00,
        "active": True,
        "recommended": False,
        "best_seller": False},

     # Cemilan Asin
    {"id": 9, "nama_hidangan": "Baso Goreng",
        "id_kategori": 5,
        "harga_dasar": 10000.00,
        "active": True,
        "recommended": False,
        "best_seller": False},
        {"id": 10, "nama_hidangan": "MixFlatter", "id_kategori": 5,
        "harga_dasar": 20000.00,
        "active": True,
        "recommended": False,
            "best_seller": False},

     # Cemilan Manis
    {"id": 11, "nama_hidangan": "pisang Bakar Coklat", "id_kategori": 6,
        "harga_dasar": 10000.00,
        "active": True,
        "recommended": False,
        "best_seller": False},
        {"id": 12, "nama_hidangan": "Roti Bakar Coklat", "id_kategori": 6,
        "harga_dasar": 10000.00,
        "active": True,
        "recommended": False,
            "best_seller": False},

    # ================= MINUMAN =================
    # Minuman Khas
    {"id": 13, "nama_hidangan": "Kopi Susu WH",
     "id_kategori": 7,
     "harga_dasar": 10000.00,
     "active": True,
     "recommended": True,
     "best_seller": True},
    {"id": 14, "nama_hidangan": "Teh Tarik",
     "id_kategori": 7,
     "harga_dasar": 9000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},

    # Squash
    {"id": 15, "nama_hidangan": "Squash Mangga",
     "id_kategori": 8,
     "harga_dasar": 10000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},
    {"id": 16, "nama_hidangan": "Squash Strawberry",
     "id_kategori": 8,
     "harga_dasar": 10000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},

    # Susu Susuan
    {"id": 17, "nama_hidangan": "Milkshake Coklat",
     "id_kategori": 9,
     "harga_dasar": 15000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},
    {"id": 18, "nama_hidangan": "Milkshake Strawberry",
     "id_kategori": 9,
     "harga_dasar": 15000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},
  
    # Warkop Banget
    {"id": 19, "nama_hidangan": "GoodDay Capucino",
     "id_kategori": 10,
     "harga_dasar": 8000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},
    {"id": 20, "nama_hidangan": "GoodDay Frezze",
     "id_kategori": 10,
     "harga_dasar": 8000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},

    # Teh Teh-an
    {"id": 21, "nama_hidangan": "Teh Manis",
     "id_kategori": 11,
     "harga_dasar": 5000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},
    {"id": 22, "nama_hidangan": "Lemon Tea",
     "id_kategori": 11,
     "harga_dasar": 5000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},

    # Lain-lain
    {"id": 23, "nama_hidangan": "Air Mineral",
     "id_kategori": 12,
     "harga_dasar": 5000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},
    {"id": 24, "nama_hidangan": "Kukubima",
     "id_kategori": 12,
     "harga_dasar": 5000.00,
     "active": True,
     "recommended": False,
     "best_seller": False},
]

kategori_penyajian = [
    {"id": 1, "nama": "Dine In"},
    {"id": 2, "nama": "Take Away"},
    {"id": 3, "nama": "Online Order"},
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
    {"id": 4, "id_kategori_penyajian": 3, "id_kategori_persentase": 4},
]

transaksi = []
transaksi_detail = []

DATA_DIR = Path(__file__).resolve().parent
DATA_FILE = DATA_DIR / "data_kasir.json"


def muat_data_transaksi():
    if not DATA_FILE.exists():
        return
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        transaksi.extend(data.get("transaksi", []))
        transaksi_detail.extend(data.get("transaksi_detail", []))
    except (json.JSONDecodeError, OSError):
        print("Peringatan: data riwayat transaksi tidak dapat dibaca.")


def simpan_data_transaksi():
    data = {
        "transaksi": transaksi,
        "transaksi_detail": transaksi_detail,
    }
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
    except OSError as error:
        print(f"Peringatan: riwayat transaksi gagal disimpan: {error}")


muat_data_transaksi()


def cari_data(data, id_data):
    for item in data:
        if item["id"] == id_data:
            return item
    return None


def rupiah(nilai):
    return f"Rp{nilai:,.0f}".replace(",", ".")
