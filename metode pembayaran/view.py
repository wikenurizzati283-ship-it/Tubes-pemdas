def pilih_metode_pembayaran():
    print("\n=== METODE PEMBAYARAN ===")
    for item in metode_pembayaran:
        print(f'{item["id"]}. {item["nama"]} ({item["beban_persen"]}%)')
    while True:
        try:
            pilihan = int(input("Pilih metode pembayaran: "))
            metode = ambil_metode(pilihan)
            if metode:
                return metode
            print("ID metode tidak tersedia.")
        except ValueError:
            print("Masukkan angka yang benar.")