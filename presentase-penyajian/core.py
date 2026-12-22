from database.core import persentase_penyajian, kategori_perhitungan


def ambil_persentase(id_penyajian):
    ids = [x["id_kategori_persentase"] for x in persentase_penyajian
           if x["id_kategori_penyajian"] == id_penyajian]
    return [x for x in kategori_perhitungan if x["id"] in ids]