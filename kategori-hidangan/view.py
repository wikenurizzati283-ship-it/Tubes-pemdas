def tampilkan_kategori():
    print("\n=== KATEGORI HIDANGAN ===")
    for item in ambil_semua_kategori():
        print(f'{item["id"]:2}. {item["nama"]}')
