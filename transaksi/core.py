from datetime import datetime
from database import (
    transaksi,
    hidangan,
    kategori_hidangan,
    kategori_penyajian,
    metode_pembayaran,
    cari_data,
    rupiah,
    simpan_data_transaksi,
)
from transaksi.view import tampilkan_struk


def tampilkan_kategori():
    print("\n=== KATEGORI HIDANGAN ===")
    for item in kategori_hidangan:
        print(f'{item["id"]}. {item["nama_hidangan"]}')


def tampilkan_hidangan(id_kategori):
    print("\n=== DAFTAR HIDANGAN ===")
    for menu in hidangan:
        if menu["active"] and menu["id_kategori"] == id_kategori:
            print(f'{menu["id"]}. {menu["nama_hidangan"]} | {rupiah(round(menu["harga_dasar"] * 1.65))}')


def harga_jual(menu):
    return round(menu["harga_dasar"] * 1.65)


def hitung_total_detail(keranjang):
    return sum(item["sub_total"] for item in keranjang)


def tampilkan_detail(keranjang):
    for nomor, item in enumerate(keranjang, 1):
        print(
            f'{nomor}. {item["nama_hidangan"]} x{item["qty"]} '
            f'@ {rupiah(item["harga_jual"])} = {rupiah(item["sub_total"])}'
        )


def hitung_biaya_metode(total, metode):
    return round(total * metode["beban_persen"] / 100)


def pilih_metode_pembayaran():
    for item in metode_pembayaran:
        print(f'{item["id"]}. {item["nama"]} ({item["beban_persen"]}%)')
    while True:
        try:
            pilihan = int(input("Pilih metode pembayaran: "))
            metode = cari_data(metode_pembayaran, pilihan)
            if metode:
                return metode
            print("ID metode tidak tersedia.")
        except ValueError:
            print("Masukkan angka.")


def tambah_detail(id_transaksi, menu, harga, qty):
    from database import transaksi_detail
    detail = {
        "id": len(transaksi_detail) + 1,
        "id_transaksi": id_transaksi,
        "id_hidangan": menu["id_hidangan"],
        "nama_hidangan": menu["nama_hidangan"],
        "harga_jual": harga,
        "qty": qty,
        "sub_total": harga * qty,
    }
    transaksi_detail.append(detail)

def pilih_penyajian():
    print("\n=== PILIH KATEGORI PENYAJIAN ===")
    for item in kategori_penyajian:
        print(f'{item["id"]}. {item["nama"]}')
    while True:
        try:
            pilihan = int(input("Masukkan ID penyajian: "))
            hasil = cari_data(kategori_penyajian, pilihan)
            if hasil:
                return hasil
            print("ID tidak tersedia.")
        except ValueError:
            print("Masukkan angka.")

def proses_transaksi(user):
    print("\n========== TRANSAKSI BARU ==========")
    penyajian = pilih_penyajian()
    keranjang = []

    while True:
        tampilkan_kategori()
        try:
            id_kat = int(input("\nPilih ID kategori (0 untuk selesai): "))
        except ValueError:
            print("Masukkan angka.")
            continue
        if id_kat == 0:
            if keranjang:
                break
            print("Keranjang masih kosong. Pilih minimal satu hidangan.")
            continue
        if not any(k["id"] == id_kat for k in kategori_hidangan):
            print("Kategori tidak ditemukan.")
            continue

        tampilkan_hidangan(id_kat)
        try:
            id_menu = int(input("Pilih ID hidangan: "))
            menu = next((m for m in hidangan
                         if m["id"] == id_menu and m["id_kategori"] == id_kat
                         and m["active"]), None)
            if not menu:
                print("Hidangan tidak sesuai kategori atau tidak tersedia.")
                continue
            qty = int(input("Jumlah: "))
            if qty <= 0:
                print("Jumlah harus lebih dari 0.")
                continue
            harga = harga_jual(menu)
            keranjang.append({
                "id_hidangan": menu["id"], "nama_hidangan": menu["nama_hidangan"],
                "harga_jual": harga, "qty": qty, "sub_total": harga * qty
            })
            print(f'{menu["nama_hidangan"]} ditambahkan ke keranjang.')
        except ValueError:
            print("ID dan jumlah harus berupa angka.")

    subtotal = hitung_total_detail(keranjang)
    print("\n========== RINGKASAN PESANAN ==========")
    tampilkan_detail(keranjang)
    print("-" * 42)
    print("Subtotal:", rupiah(subtotal))

    # Mengikuti aturan pada main.py yang diberikan: Dine In 5%, pajak 10%.
    biaya_layanan = round(subtotal * 0.05) if penyajian["id"] == 1 else 0
    dasar_pajak = subtotal + biaya_layanan
    pajak = round(dasar_pajak * 0.10)

    metode = pilih_metode_pembayaran()
    biaya_metode = hitung_biaya_metode(dasar_pajak + pajak, metode)
    total_bayar = dasar_pajak + pajak + biaya_metode

    print("\n========== TOTAL PEMBAYARAN ==========")
    print("Subtotal          :", rupiah(subtotal))
    print("Biaya layanan     :", rupiah(biaya_layanan))
    print("Pajak restoran 10%:", rupiah(pajak))
    print("Biaya metode      :", rupiah(biaya_metode))
    print("TOTAL             :", rupiah(total_bayar))

    uang, kembali = total_bayar, 0
    if metode["id"] == 1:
        while True:
            try:
                uang = int(input("Uang diterima       : Rp"))
                if uang < total_bayar:
                    print("Uang kurang. Masukkan nominal yang cukup.")
                    continue
                kembali = uang - total_bayar
                break
            except ValueError:
                print("Masukkan nominal angka.")
    else:
        print("Pembayaran non-tunai dipilih.")

    nomor = len(transaksi) + 1
    sekarang = datetime.now()
    data = {
        "id": nomor,
        "no_transaksi": sekarang.strftime("TR-%Y%m%d-") + f"{nomor:03d}",
        "tanggal": sekarang.strftime("%Y-%m-%d"),
        "waktu": sekarang.strftime("%H:%M:%S"),
        "id_user": user["id"],
        "id_kategori_penyajian": penyajian["id"],
        "total_transaksi": subtotal,
        "total_biaya_layanan": biaya_layanan,
        "total_pajak_restoran": pajak,
        "total_bayar": total_bayar,
        "id_metode_pembayaran": metode["id"],
        "uang": uang,
        "kembali": kembali,
        "biaya_metode": biaya_metode
    }
    transaksi.append(data)
    for item in keranjang:
        tambah_detail(nomor, item, item["harga_jual"], item["qty"])
    simpan_data_transaksi()
    tampilkan_struk(data, keranjang, penyajian, metode)