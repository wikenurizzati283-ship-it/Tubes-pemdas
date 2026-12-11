from database import kategori_penyajian
from database import persentase_penyajian, kategori_perhitungan


def tampilkan_persentase(id_penyajian):
    nama = next((x["nama"] for x in kategori_penyajian
                 if x["id"] == id_penyajian), "Penyajian")
    print(f"\n=== PERSENTASE UNTUK {nama.upper()} ===")
    ids = [
        item["id_kategori_persentase"]
        for item in persentase_penyajian
        if item["id_kategori_penyajian"] == id_penyajian
    ]
    for item in kategori_perhitungan:
        if item["id"] in ids:
        print(f'{item["nama"]}: {item["persentase"]}%')
        