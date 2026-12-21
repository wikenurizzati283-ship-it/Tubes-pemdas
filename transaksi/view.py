from database import rupiah


def tampilkan_struk(data, keranjang, penyajian, metode):
    print("\n" + "=" * 42)
    print("           WARUNG HARATA")
    print("          STRUK PEMBAYARAN")
    print("=" * 42)
    print("No. Transaksi :", data["no_transaksi"])
    print("Tanggal       :", data["tanggal"])
    print("Waktu         :", data["waktu"])
    print("Penyajian     :", penyajian["nama"])
    print("-" * 42)
    for item in keranjang:
        print(item["nama_hidangan"])
        print(f'  {item["qty"]} x {rupiah(item["harga_jual"])} = {rupiah(item["sub_total"])}')
    print("-" * 42)
    print("Subtotal       :", rupiah(data["total_transaksi"]))
    print("Biaya layanan  :", rupiah(data["total_biaya_layanan"]))
    print("Pajak restoran :", rupiah(data["total_pajak_restoran"]))
    print("Biaya metode   :", rupiah(data["biaya_metode"]))
    print("Total bayar    :", rupiah(data["total_bayar"]))
    print("Metode         :", metode["nama"])
    print("Uang diterima  :", rupiah(data["uang"]))
    print("Kembalian      :", rupiah(data["kembali"]))
    print("=" * 42)
    print("       Terima kasih sudah berkunjung!")
    print("=" * 42)