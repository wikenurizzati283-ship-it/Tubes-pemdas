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
    for item in keranjang:
        db.transaksi_detail.append({
            "id": len(db.transaksi_detail) + 1,
            "id_transaksi": nomor,
            "id_hidangan": item["id_hidangan"],
            "nama_hidangan": item["nama_hidangan"],
            "harga_jual": item["harga_jual"],
            "qty": item["qty"],
            "sub_total": item["sub_total"],
        })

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


def login():
    print("=" * 45)
    print("       PILIH JENIS AKUN")
    print("=" * 45)
    print("1. Kasir")
    print("2. Admin")
    while True:
        pilihan_role = input("Pilih jenis akun: ").strip()
        if pilihan_role in ("1", "2"):
            id_role = 2 if pilihan_role == "1" else 1
            break
        print("Pilihan tidak tersedia. Masukkan 1 atau 2.")

    nama_role = "Kasir" if id_role == 2 else "Admin"
    print(f"\n=== LOGIN {nama_role.upper()} ===")
    for kesempatan in range(3, 0, -1):
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        user = next(
            (
                item for item in db.users
                if item["username"] == username
                and item["password"] == password
                and item["id_role"] == id_role
            ),
            None,
        )
        if user:
            print(f"\nLogin berhasil sebagai {nama_role}: {user['nama']}")
            return user
        print(
            f"Akun {nama_role.lower()} atau kata sandi salah. "
            f"Sisa percobaan: {kesempatan - 1}"
        )
    print("Login gagal. Program dihentikan.")
    return None


def tampilkan_detail_transaksi():
    print("\n=== DETAIL TRANSAKSI ===")
    if not db.transaksi:
        print("Belum ada transaksi.")
        return

    for data in db.transaksi:
        print(
            f"{data['id']}. {data['no_transaksi']} | {data['tanggal']} {data['waktu']} | "
            f"{rupiah(data['total_bayar'])}"
        )
    try:
        id_transaksi = int(input("Masukkan nomor transaksi: "))
    except ValueError:
        print("Nomor transaksi harus berupa angka.")
        return

    data = db.cari_data(db.transaksi, id_transaksi)
    if not data:
        print("Transaksi tidak ditemukan.")
        return

    penyajian = db.cari_data(db.kategori_penyajian, data["id_kategori_penyajian"])
    metode = db.cari_data(db.metode_pembayaran, data["id_metode_pembayaran"])
    kasir = db.cari_data(db.users, data["id_user"])
    print("\n" + "-" * 42)
    print("Nomor transaksi :", data["no_transaksi"])
    print("Tanggal/waktu   :", f"{data['tanggal']} {data['waktu']}")
    print("Kasir           :", kasir["nama"] if kasir else "-")
    print("Penyajian       :", penyajian["nama"] if penyajian else "-")
    print("Metode bayar    :", metode["nama"] if metode else "-")
    for detail in db.transaksi_detail:
        if detail["id_transaksi"] == id_transaksi:
            print(
                f"- {detail['nama_hidangan']} x{detail['qty']} "
                f"@ {rupiah(detail['harga_jual'])} = {rupiah(detail['sub_total'])}"
            )
    print("-" * 42)
    print("Subtotal        :", rupiah(data["total_transaksi"]))
    print("Biaya layanan   :", rupiah(data["total_biaya_layanan"]))
    print("Pajak restoran  :", rupiah(data["total_pajak_restoran"]))
    print("Biaya metode    :", rupiah(data["biaya_metode"]))
    print("Total bayar     :", rupiah(data["total_bayar"]))
    print("Uang diterima   :", rupiah(data["uang"]))
    print("Kembalian       :", rupiah(data["kembali"]))


def tampilkan_detail_pengguna():
    print("\n=== DETAIL PENGGUNA ===")
    for user in db.users:
        role = db.cari_data(db.role, user["id_role"])
        print(
            f"{user['id']}. {user['nama']} | Username: {user['username']} | "
            f"Password: {user['password']} | Role: {role['nama']}"
        )

    try:
        id_pengguna = int(input("Masukkan ID pengguna untuk detail: "))
    except ValueError:
        print("ID pengguna harus berupa angka.")
        return

    user = db.cari_data(db.users, id_pengguna)
    if not user:
        print("Pengguna tidak ditemukan.")
        return

    role = db.cari_data(db.role, user["id_role"])
    print("\n" + "-" * 42)
    print("ID pengguna :", user["id"])
    print("Nama        :", user["nama"])
    print("Username    :", user["username"])
    print("Password    :", user["password"])
    print("Role        :", role["nama"])


def menu_utama(user):
    while True:
        print("\n" + "=" * 45)
        print("           MENU UTAMA - WARUNG HARATA")
        print("=" * 45)
        role = db.cari_data(db.role, user["id_role"])
        print(f"{role['nama']}: {user['nama']}")
        if user["id_role"] == 2:
            print("1. Transaksi baru")
            print("2. Data hidangan")
            print("3. Data kategori hidangan")
            print("4. Data kategori penyajian")
            print("5. Data kategori perhitungan")
            print("6. Metode pembayaran")
            print("7. Riwayat transaksi")
            print("8. Data role")
        else:
            print("1. Detail transaksi")
            print("2. Detail pengguna")
            print("3. Data hidangan")
            print("4. Data kategori hidangan")
            print("5. Data kategori penyajian")
            print("6. Data kategori perhitungan")
            print("7. Metode pembayaran")
            print("8. Riwayat transaksi")
        print("0. Keluar")

        pilihan = input("Pilih menu: ").strip()
        if user["id_role"] == 2 and pilihan == "1":
            proses_transaksi(user)
        elif user["id_role"] == 1 and pilihan == "1":
            tampilkan_detail_transaksi()
        elif pilihan == "2" and user["id_role"] == 1:
            tampilkan_detail_pengguna()
        elif pilihan == "2" and user["id_role"] == 2:
            tampilkan_hidangan()
        elif pilihan == "3" and user["id_role"] == 1:
            tampilkan_hidangan()
        elif (pilihan == "3" and user["id_role"] == 2) or (pilihan == "4" and user["id_role"] == 1):
            print("\n=== KATEGORI HIDANGAN ===")
            for item in db.kategori_hidangan:
                print(f"{item['id']}. {item['nama']}")
        elif (pilihan == "4" and user["id_role"] == 2) or (pilihan == "5" and user["id_role"] == 1):
            print("\n=== KATEGORI PENYAJIAN ===")
            for item in db.kategori_penyajian:
                print(f"{item['id']}. {item['nama']}")
        elif (pilihan == "5" and user["id_role"] == 2) or (pilihan == "6" and user["id_role"] == 1):
            print("\n=== KATEGORI PERHITUNGAN ===")
            for item in db.kategori_perhitungan:
                print(f"{item['id']}. {item['nama']}: {item['persentase']}%")
        elif (pilihan == "6" and user["id_role"] == 2) or (pilihan == "7" and user["id_role"] == 1):
            print("\n=== METODE PEMBAYARAN ===")
            for item in db.metode_pembayaran:
                print(f"{item['id']}. {item['nama']} ({item['beban_persen']}%)")
        elif (pilihan == "7" and user["id_role"] == 2) or (pilihan == "8" and user["id_role"] == 1):
            print("\n=== RIWAYAT TRANSAKSI ===")
            if not db.transaksi:
                print("Belum ada transaksi.")
            for data in db.transaksi:
                print(
                    f"{data['no_transaksi']} | {data['tanggal']} {data['waktu']} | "
                    f"{rupiah(data['total_bayar'])}"
                )
        elif pilihan == "8" and user["id_role"] == 2:
            print("\n=== DATA ROLE ===")
            for item in db.role:
                print(f"{item['id']}. {item['nama']}")
        elif pilihan == "0":
            print("Logout dari akun.")
            break
        else:
            print("Pilihan tidak tersedia.")


def sesi_kasir(user):
    while True:
        print(f"\n=== TRANSAKSI KASIR: {user['nama']} ===")
        proses_transaksi(user)
        pilihan = input(
            "\n1. Layani pembeli berikutnya\n0. Logout\nPilih: "
        ).strip()
        if pilihan == "0":
            print("Logout dari akun kasir.")
            return
        if pilihan != "1":
            print("Pilihan tidak tersedia. Logout dari akun kasir.")
            return


def main():
    print("APLIKASI KASIR WARUNG HARATA")
    while True:
        user = login()
        if not user:
            break
        if user["id_role"] == 2:
            sesi_kasir(user)
        else:
            menu_utama(user)
        pilihan = input("\n1. Login akun lain\n0. Tutup program\nPilih: ").strip()
        if pilihan == "0":
            break
        if pilihan != "1":
            print("Pilihan tidak tersedia.")
            break
    print("Program ditutup.")


if __name__ == "__main__":
    main()