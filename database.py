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
    # ================= MAKANAN (id_kategori: 1) =================
    # Special Mie Bangladesh
    {"id": 1, "nama": "Mie Bangladesh", "id_kategori": 1, "harga_dasar": 18000, "active": True, "recommended": True, "best_seller": True},
    {"id": 2, "nama": "Mie Bangladesh + Telur Puding", "id_kategori": 1, "harga_dasar": 22000, "active": True, "recommended": True, "best_seller": False},
    {"id": 3, "nama": "Tambahan Puding (Telur Setengah Matang)", "id_kategori": 1, "harga_dasar": 5000, "active": True, "recommended": False, "best_seller": False},
    {"id": 4, "nama": "Tambahan Puding", "id_kategori": 1, "harga_dasar": 4000, "active": True, "recommended": False, "best_seller": False},

    # Yamien (CEK HARGA/NAMA di poster)
    {"id": 5, "nama": "Yamien Ayam + Kuah (Manis/Asin)", "id_kategori": 1, "harga_dasar": 0, "active": True, "recommended": False, "best_seller": False},
    {"id": 6, "nama": "Yamien Ayam + Kuah Bakso (Manis/Asin)", "id_kategori": 1, "harga_dasar": 0, "active": True, "recommended": False, "best_seller": False},

    # Indomie Goreng & Kuah
    {"id": 7, "nama": "Indomie Goreng", "id_kategori": 1, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": True},
    {"id": 8, "nama": "Indomie Rendang", "id_kategori": 1, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 9, "nama": "Indomie Aceh", "id_kategori": 1, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 10, "nama": "Indomie Soto", "id_kategori": 1, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 11, "nama": "Indomie Ayam Suwir", "id_kategori": 1, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 12, "nama": "Indomie Ayam Bawang", "id_kategori": 1, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 13, "nama": "Tambahan Telur", "id_kategori": 1, "harga_dasar": 4000, "active": True, "recommended": False, "best_seller": False},
    {"id": 14, "nama": "Tambahan Sosis", "id_kategori": 1, "harga_dasar": 4000, "active": True, "recommended": False, "best_seller": False},
    {"id": 15, "nama": "Tambahan Bakso", "id_kategori": 1, "harga_dasar": 4000, "active": True, "recommended": False, "best_seller": False},

    # Nasi Nasian (CEK EJAAN/HARGA di poster)
    {"id": 16, "nama": "Nasi Telur Bumbu", "id_kategori": 1, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 17, "nama": "Nasi Ayam Goreng", "id_kategori": 1, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 18, "nama": "Nasi Kuning", "id_kategori": 1, "harga_dasar": 12000, "active": True, "recommended": False, "best_seller": False},
    {"id": 19, "nama": "Nasi Uduk", "id_kategori": 1, "harga_dasar": 15000, "active": True, "recommended": False, "best_seller": False},
    {"id": 20, "nama": "Nasi Goreng Kampung", "id_kategori": 1, "harga_dasar": 15000, "active": True, "recommended": False, "best_seller": False},
    {"id": 21, "nama": "Nasi Goreng Kecap", "id_kategori": 1, "harga_dasar": 18000, "active": True, "recommended": False, "best_seller": False},
    {"id": 22, "nama": "Tambahan Telur Goreng", "id_kategori": 1, "harga_dasar": 0, "active": True, "recommended": False, "best_seller": False},
    {"id": 23, "nama": "Tambahan Nugget", "id_kategori": 1, "harga_dasar": 0, "active": True, "recommended": False, "best_seller": False},

    # ================= MINUMAN (id_kategori: 2) =================
    # Minuman Khas
    {"id": 24, "nama": "Kopi Susu WH", "id_kategori": 2, "harga_dasar": 10000, "active": True, "recommended": True, "best_seller": True},
    {"id": 25, "nama": "Kopi Aceh", "id_kategori": 2, "harga_dasar": 9000, "active": True, "recommended": False, "best_seller": False},
    {"id": 26, "nama": "Kopi Susu Aceh", "id_kategori": 2, "harga_dasar": 12000, "active": True, "recommended": True, "best_seller": False},
    {"id": 27, "nama": "Teh Tarik", "id_kategori": 2, "harga_dasar": 9000, "active": True, "recommended": False, "best_seller": False},
    {"id": 28, "nama": "Lemon Tea", "id_kategori": 2, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 29, "nama": "Soda Gembira", "id_kategori": 2, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 30, "nama": "Susu Soda", "id_kategori": 2, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},

    # Squash
    {"id": 31, "nama": "Squash Orange", "id_kategori": 2, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 32, "nama": "Squash Strawberry", "id_kategori": 2, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 33, "nama": "Squash Lychee", "id_kategori": 2, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 34, "nama": "Squash Mango", "id_kategori": 2, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},

    # Susu Susuan
    {"id": 35, "nama": "Milkshake Coklat", "id_kategori": 2, "harga_dasar": 15000, "active": True, "recommended": False, "best_seller": False},
    {"id": 36, "nama": "Milkshake Strawberry", "id_kategori": 2, "harga_dasar": 15000, "active": True, "recommended": False, "best_seller": False},
    {"id": 37, "nama": "Milkshake Blueberry", "id_kategori": 2, "harga_dasar": 15000, "active": True, "recommended": False, "best_seller": False},

    # Warkop Banget
    {"id": 38, "nama": "Extrajoss Susu", "id_kategori": 2, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 39, "nama": "Kukubima Susu", "id_kategori": 2, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 40, "nama": "Nutrisari Susu", "id_kategori": 2, "harga_dasar": 7000, "active": True, "recommended": False, "best_seller": False},
    {"id": 41, "nama": "Ovaltine Freeze", "id_kategori": 2, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 42, "nama": "Good Day Cappuccino", "id_kategori": 2, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 43, "nama": "ABC Klepon", "id_kategori": 2, "harga_dasar": 6000, "active": True, "recommended": False, "best_seller": False},
    {"id": 44, "nama": "Chocolatos Coklat", "id_kategori": 2, "harga_dasar": 7000, "active": True, "recommended": False, "best_seller": False},
    {"id": 45, "nama": "Chocolatos Matcha", "id_kategori": 2, "harga_dasar": 7000, "active": True, "recommended": False, "best_seller": False},
    {"id": 46, "nama": "Dancow", "id_kategori": 2, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 47, "nama": "Kapal Api", "id_kategori": 2, "harga_dasar": 5000, "active": True, "recommended": False, "best_seller": False},
    {"id": 48, "nama": "Good Day Mochacino", "id_kategori": 2, "harga_dasar": 5000, "active": True, "recommended": False, "best_seller": False},
    {"id": 49, "nama": "Energens", "id_kategori": 2, "harga_dasar": 6000, "active": True, "recommended": False, "best_seller": False},
    {"id": 50, "nama": "Kukubima", "id_kategori": 2, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},

    # Teh Teh-an
    {"id": 51, "nama": "Teh Manis", "id_kategori": 2, "harga_dasar": 5000, "active": True, "recommended": False, "best_seller": False},
    {"id": 52, "nama": "Teh Vanilla", "id_kategori": 2, "harga_dasar": 5000, "active": True, "recommended": False, "best_seller": False},
    {"id": 53, "nama": "Teh Leci", "id_kategori": 2, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 54, "nama": "Teh Mangga", "id_kategori": 2, "harga_dasar": 8000, "active": True, "recommended": False, "best_seller": False},
    {"id": 55, "nama": "Lemon Tea (Teh)", "id_kategori": 2, "harga_dasar": 5000, "active": True, "recommended": False, "best_seller": False},
    {"id": 56, "nama": "Teh Strawberry", "id_kategori": 2, "harga_dasar": 5000, "active": True, "recommended": False, "best_seller": False},

    # Lain-lain
    {"id": 57, "nama": "Air Mineral", "id_kategori": 2, "harga_dasar": 5000, "active": True, "recommended": False, "best_seller": False},
    {"id": 58, "nama": "Minuman Kemasan", "id_kategori": 2, "harga_dasar": 0, "active": True, "recommended": False, "best_seller": False},
    {"id": 59, "nama": "Tambahan Es Batu", "id_kategori": 2, "harga_dasar": 2000, "active": True, "recommended": False, "best_seller": False},
    {"id": 60, "nama": "Tambahan Ice Cream", "id_kategori": 2, "harga_dasar": 4000, "active": True, "recommended": False, "best_seller": False},

    # ================= SNACK (id_kategori: 3) =================
    # Cemilan Asin
    {"id": 61, "nama": "Tahu Cabe Garam", "id_kategori": 3, "harga_dasar": 12000, "active": True, "recommended": False, "best_seller": False},
    {"id": 62, "nama": " Lumpia Saus Bangkok", "id_kategori": 3, "harga_dasar": 12000, "active": True, "recommended": False, "best_seller": False},
    {"id": 63, "nama": "Baso Goreng", "id_kategori": 3, "harga_dasar": 12000, "active": True, "recommended": False, "best_seller": False},
    {"id": 64, "nama": "Pisang Goreng Keju", "id_kategori": 3, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 65, "nama": "Cireng Isi", "id_kategori": 3, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 66, "nama": "Kentang Goreng", "id_kategori": 3, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": True},
    {"id": 67, "nama": "Sosis Goreng", "id_kategori": 3, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 68, "nama": "Nugget", "id_kategori": 3, "harga_dasar": 15000, "active": True, "recommended": False, "best_seller": False},
    {"id": 69, "nama": "Mix Platter (Kentang, Sosis, Nugget)", "id_kategori": 3, "harga_dasar": 20000, "active": True, "recommended": True, "best_seller": False},

    # Cemilan Manis
    {"id": 70, "nama": "Roti Bakar Es Krim", "id_kategori": 3, "harga_dasar": 12000, "active": True, "recommended": False, "best_seller": False},
    {"id": 71, "nama": "Roti Bakar Keju", "id_kategori": 3, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 72, "nama": "Roti Bakar Coklat", "id_kategori": 3, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 73, "nama": "Roti Bakar Blueberry", "id_kategori": 3, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 74, "nama": "Roti Bakar Coklat Keju", "id_kategori": 3, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 75, "nama": "Pisang Bakar Es Krim", "id_kategori": 3, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 76, "nama": "Pisang Bakar Keju", "id_kategori": 3, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 77, "nama": "Pisang Bakar Coklat", "id_kategori": 3, "harga_dasar": 10000, "active": True, "recommended": False, "best_seller": False},
    {"id": 78, "nama": "Pisang Bakar Blueberry", "id_kategori": 3, "harga_dasar": 12000, "active": True, "recommended": False, "best_seller": False},
    {"id": 79, "nama": "Pisang Bakar Coklat Keju", "id_kategori": 3, "harga_dasar": 12000, "active": True, "recommended": False, "best_seller": False},
    {"id": 80, "nama": "Tambahan Topping Cemilan", "id_kategori": 3, "harga_dasar": 4000, "active": True, "recommended": False, "best_seller": False},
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
