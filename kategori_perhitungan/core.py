from database.core import kategori_perhitungan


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