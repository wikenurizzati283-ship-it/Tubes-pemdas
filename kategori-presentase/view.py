def tampilkan_kategori_persentase():
    print("\n=== KATEGORI PERSENTASE / PERHITUNGAN ===")
    for item in ambil_kategori_perhitungan():
        print(f'{item["id"]}. {item["nama"]}: {item["persen"]}%')