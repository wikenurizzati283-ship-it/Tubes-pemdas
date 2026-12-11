kategori_perhitungan = [
    {"id": 1, "nama": "Target Profit", "persentase": 20},
    {"id": 2, "nama": "Biaya Tenaga Kerja", "persentase": 20},
    {"id": 3, "nama": "Biaya Operasional", "persentase": 25},
    {"id": 4, "nama": "Komisi Order Online", "persentase": 20},
    {"id": 5, "nama": "Biaya Layanan", "persentase": 5},
    {"id": 6, "nama": "Pajak Restoran", "persentase": 10}
]


def get_all_kategori_perhitungan():
    return kategori_perhitungan


def get_kategori_by_id(id_kategori):
    for kategori in kategori_perhitungan:
        if kategori["id"] == id_kategori:
            return kategori
    return None


def tambah_kategori(nama, persentase):
    id_baru = len(kategori_perhitungan) + 1

    data = {
        "id": id_baru,
        "nama": nama,
        "persentase": persentase
    }

    kategori_perhitungan.append(data)
    return data