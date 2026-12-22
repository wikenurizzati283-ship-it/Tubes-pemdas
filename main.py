import importlib.util
from pathlib import Path

import database.view as db


BASE_DIR = Path(__file__).resolve().parent


def muat_modul(folder, nama_file="core.py"):
    path = BASE_DIR / folder / nama_file
    spec = importlib.util.spec_from_file_location(
        f"modul_{folder.replace(' ', '_').replace('-', '_')}_{nama_file.replace('.py', '')}",
        path,
    )
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def rupiah(nilai):
    return db.rupiah(nilai)


def tampilkan_hidangan(id_kategori=None):
    print("\n=== DAFTAR HIDANGAN ===")
    for menu in db.hidangan:
        if not menu["active"]:
            continue
        if id_kategori is not None and menu["id_kategori"] != id_kategori:
            continue
        kategori = db.cari_data(db.kategori_hidangan, menu["id_kategori"])
        tanda = " [Recommended]" if menu["recommended"] else ""
        if menu["best_seller"]:
            tanda += " [Best Seller]"
        print(
            f"{menu['id']:2}. {menu['nama']} | {kategori['nama']} | "
            f"{rupiah(round(menu['harga_dasar'] * 1.65))}{tanda}"
        )


def pilih_penyajian():
    print("\n=== PILIH KATEGORI PENYAJIAN ===")
    for item in db.kategori_penyajian:
        print(f"{item['id']}. {item['nama']}")
    return pilih_id(db.kategori_penyajian, "Masukkan ID penyajian: ")


def pilih_id(data, pesan):
    while True:
        try:
            pilihan = int(input(pesan))
            item = db.cari_data(data, pilihan)
            if item:
                return item
            print("ID tidak tersedia.")
        except ValueError:
            print("Masukkan angka.")


def pilih_metode():
    print("\n=== METODE PEMBAYARAN ===")
    for item in db.metode_pembayaran:
        print(f"{item['id']}. {item['nama']} ({item['beban_persen']}%)")
    return pilih_id(db.metode_pembayaran, "Pilih metode pembayaran: ")


def proses_transaksi(user):
    penyajian = pilih_penyajian()
    keranjang = []

    while True:
        print("\n=== KATEGORI HIDANGAN ===")
        for kategori in db.kategori_hidangan:
            print(f"{kategori['id']}. {kategori['nama']}")
        try:
            id_kategori = int(input("Pilih ID kategori (0 untuk selesai): "))
        except ValueError:
            print("Masukkan angka.")
            continue
        if id_kategori == 0:
            if keranjang:
                break
            print("Keranjang masih kosong.")
            continue

        if not db.cari_data(db.kategori_hidangan, id_kategori):
            print("Kategori tidak ditemukan.")
            continue

        tampilkan_hidangan(id_kategori)
        try:
            id_menu = int(input("Pilih ID hidangan: "))
            qty = int(input("Jumlah: "))
        except ValueError:
            print("ID dan jumlah harus berupa angka.")
            continue
        menu = next(
            (
                item for item in db.hidangan
                if item["id"] == id_menu
                and item["id_kategori"] == id_kategori
                and item["active"]
            ),
            None,
        )
        if not menu:
            print("Hidangan tidak sesuai kategori atau tidak tersedia.")
            continue
        if qty <= 0:
            print("Jumlah harus lebih dari 0.")
            continue

        harga = round(menu["harga_dasar"] * 1.65)
        keranjang.append({
            "id_hidangan": menu["id"],
            "nama_hidangan": menu["nama"],
            "harga_jual": harga,
            "qty": qty,
            "sub_total": harga * qty,
        })
        print(f"{menu['nama']} ditambahkan ke keranjang.")

    subtotal = sum(item["sub_total"] for item in keranjang)
    print("\n=== RINGKASAN PESANAN ===")
    for nomor, item in enumerate(keranjang, 1):
        print(
            f"{nomor}. {item['nama_hidangan']} x{item['qty']} "
            f"@ {rupiah(item['harga_jual'])} = {rupiah(item['sub_total'])}"
        )

    biaya_layanan = round(subtotal * 0.05) if penyajian["id"] == 1 else 0
    pajak = round((subtotal + biaya_layanan) * 0.10)
    metode = pilih_metode()
    biaya_metode = round((subtotal + biaya_layanan + pajak) * metode["beban_persen"] / 100)
    total = subtotal + biaya_layanan + pajak + biaya_metode

    print("\n=== TOTAL PEMBAYARAN ===")
    print("Subtotal          :", rupiah(subtotal))
    print("Biaya layanan     :", rupiah(biaya_layanan))
    print("Pajak restoran    :", rupiah(pajak))
    print("Biaya metode      :", rupiah(biaya_metode))
    print("TOTAL             :", rupiah(total))

    uang = total
    kembali = 0
    if metode["id"] == 1:
        while True:
            try:
                uang = int(input("Masukkan uang dari pembeli (Rp): "))
            except ValueError:
                print("Masukkan nominal angka.")
                continue
            if uang < total:
                print("Uang kurang.")
                continue
            kembali = uang - total
            break

    print("Pembayaran diterima. Struk sedang dicetak...")
    nomor = len(db.transaksi) + 1
    from datetime import datetime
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
        "biaya_metode": biaya_metode,
        "total_bayar": total,
        "id_metode_pembayaran": metode["id"],
        "uang": uang,
        "kembali": kembali,
    }
    db.transaksi.append(data)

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
        print(f"  {item['qty']} x {rupiah(item['harga_jual'])} = {rupiah(item['sub_total'])}")
    print("-" * 42)
    print("Subtotal       :", rupiah(subtotal))
    print("Biaya layanan  :", rupiah(biaya_layanan))
    print("Pajak restoran :", rupiah(pajak))
    print("Biaya metode   :", rupiah(biaya_metode))
    print("Total bayar    :", rupiah(total))
    print("Metode         :", metode["nama"])
    print("Uang diterima  :", rupiah(uang))
    print("Kembalian      :", rupiah(kembali))
    print("=" * 42)
    print("       Terima kasih sudah berkunjung!")


def menu_utama(user):
    while True:
        print("\n" + "=" * 45)
        print("           MENU UTAMA - WARUNG HARATA")
        print("=" * 45)
        print(f"Kasir: {user['nama']}")
        print("1. Transaksi baru")
        print("2. Data hidangan")
        print("3. Data kategori hidangan")
        print("4. Data kategori penyajian")
        print("5. Data kategori perhitungan")
        print("6. Metode pembayaran")
        print("7. Riwayat transaksi")
        print("8. Data role")
        print("0. Keluar")

        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            proses_transaksi(user)
        elif pilihan == "2":
            tampilkan_hidangan()
        elif pilihan == "3":
            print("\n=== KATEGORI HIDANGAN ===")
            for item in db.kategori_hidangan:
                print(f"{item['id']}. {item['nama']}")
        elif pilihan == "4":
            print("\n=== KATEGORI PENYAJIAN ===")
            for item in db.kategori_penyajian:
                print(f"{item['id']}. {item['nama']}")
        elif pilihan == "5":
            print("\n=== KATEGORI PERHITUNGAN ===")
            for item in db.kategori_perhitungan:
                print(f"{item['id']}. {item['nama']}: {item['persen']}%")
        elif pilihan == "6":
            print("\n=== METODE PEMBAYARAN ===")
            for item in db.metode_pembayaran:
                print(f"{item['id']}. {item['nama']} ({item['beban_persen']}%)")
        elif pilihan == "7":
            print("\n=== RIWAYAT TRANSAKSI ===")
            if not db.transaksi:
                print("Belum ada transaksi.")
            for data in db.transaksi:
                print(
                    f"{data['no_transaksi']} | {data['tanggal']} {data['waktu']} | "
                    f"{rupiah(data['total_bayar'])}"
                )
        elif pilihan == "8":
            print("\n=== DATA ROLE ===")
            for item in db.role:
                print(f"{item['id']}. {item['nama']}")
        elif pilihan == "0":
            print("Program kasir ditutup.")
            break
        else:
            print("Pilihan tidak tersedia.")


def main():
    print("APLIKASI KASIR WARUNG HARATA")
    kasir = next(user for user in db.users if user["id_role"] == 2)
    while True:
        menu_utama(kasir)
        pilihan = input("\n1. Layani pembeli berikutnya\n0. Keluar\nPilih: ").strip()
        if pilihan == "0":
            print("Program kasir ditutup.")
            break
        if pilihan != "1":
            print("Pilihan tidak tersedia. Program kasir ditutup.")
            break


if __name__ == "__main__":
    main()