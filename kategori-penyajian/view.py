from database import kategori_penyajian


def tampilkan_kategori_penyajian():
    print("\n=== KATEGORI PENYAJIAN ===")
    for item in ambil_kategori_penyajian():
        print(f'{item["id"]}. {item["nama"]}')
        