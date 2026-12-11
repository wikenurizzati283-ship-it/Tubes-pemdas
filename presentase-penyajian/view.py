def tampilkan_persentase(id_penyajian):
    nama = next((x["nama"] for x in kategori_penyajian
                 if x["id"] == id_penyajian), "Penyajian")
    print(f"\n=== PERSENTASE UNTUK {nama.upper()} ===")
    for item in ambil_persentase(id_penyajian):
        print(f'{item["nama"]}: {item["persen"]}%')
        