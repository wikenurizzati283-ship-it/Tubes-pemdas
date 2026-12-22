def tampilkan_detail(keranjang, rupiah):
    for nomor, item in enumerate(keranjang, 1):
        print(f'{nomor}. {item["nama_hidangan"]} x{item["qty"]} '
              f'@ {rupiah(item["harga_jual"])} = {rupiah(item["sub_total"])}')