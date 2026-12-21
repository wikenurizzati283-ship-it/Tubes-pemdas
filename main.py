import importlib.util
from pathlib import Path

import database as db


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
            f"{menu['id']:2}. {menu['nama_hidangan']} | {kategori['nama_hidangan']} | "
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
            print(f"{kategori['id']}. {kategori['nama_hidangan']}")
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
            "nama_hidangan": menu["nama_hidangan"],
            "harga_jual": harga,
            "qty": qty,
            "sub_total": harga * qty,
        })
        print(f"{menu['nama_hidangan']} ditambahkan ke keranjang.")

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
                uang = int(input("Uang diterima       : Rp"))
            except ValueError:
                print("Masukkan nominal angka.")
                continue
            if uang < total:
                print("Uang kurang.")
                continue
            kembali = uang - total
            break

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
    db.simpan_data_transaksi()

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


def autentikasi_peran(id_role):
    for kesempatan in range(3, 0, -1):
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        user = next(
            (
                item for item in db.users
                if item["username"] == username and item["password"] == password
            ),
            None,
        )
        role = db.cari_data(db.role, user["id_role"]) if user else None
        if user and role and role["id"] == id_role:
            print(f"Login berhasil. Selamat datang, {user['nama']}!")
            return user
        if user and role:
            print("Akun tidak memiliki akses untuk pilihan tersebut.")
        else:
            print(f"Username atau password salah. Sisa percobaan: {kesempatan - 1}")
    print("Login gagal.")
    return None


def pilih_peran():
    while True:
        print("\n=== PILIH PENGGUNA ===")
        print("1. Kasir")
        print("2. Admin")
        print("0. Keluar")
        pilihan = input("Pilih pengguna: ").strip()
        if pilihan == "1":
            return 2
        if pilihan == "2":
            return 1
        if pilihan == "0":
            return None
        print("Pilihan tidak tersedia.")


def tampilkan_detail_transaksi():
    print("\n=== DETAIL TRANSAKSI ===")
    if not db.transaksi:
        print("Belum ada transaksi.")
        return

    for data in db.transaksi:
        user = db.cari_data(db.users, data.get("id_user"))
        penyajian = db.cari_data(
            db.kategori_penyajian, data.get("id_kategori_penyajian")
        )
        metode = db.cari_data(db.metode_pembayaran, data.get("id_metode_pembayaran"))
        print("\n" + "-" * 45)
        print("No. transaksi :", data.get("no_transaksi", "-"))
        print("Tanggal/waktu :", f"{data.get('tanggal', '-')} {data.get('waktu', '-')}")
        print("Kasir         :", user["nama"] if user else "Tidak diketahui")
        print("Penyajian     :", penyajian["nama"] if penyajian else "Tidak diketahui")
        print("Metode bayar  :", metode["nama"] if metode else "Tidak diketahui")
        print("Detail hidangan:")
        details = [
            item for item in db.transaksi_detail
            if item.get("id_transaksi") == data.get("id")
        ]
        if not details:
            print("  Tidak ada detail hidangan.")
        for item in details:
            print(
                f"  {item.get('nama_hidangan', 'Hidangan')} x{item.get('qty', 0)} "
                f"@ {rupiah(item.get('harga_jual', 0))} "
                f"= {rupiah(item.get('sub_total', 0))}"
            )
        print("Subtotal      :", rupiah(data.get("total_transaksi", 0)))
        print("Biaya layanan :", rupiah(data.get("total_biaya_layanan", 0)))
        print("Pajak restoran:", rupiah(data.get("total_pajak_restoran", 0)))
        print("Biaya metode  :", rupiah(data.get("biaya_metode", 0)))
        print("Total bayar   :", rupiah(data.get("total_bayar", 0)))


def tampilkan_detail_user():
    print("\n=== DETAIL PENGGUNA ===")
    if not db.users:
        print("Belum ada data pengguna.")
        return

    for user in db.users:
        role = db.cari_data(db.role, user.get("id_role"))
        print("-" * 30)
        print("ID       :", user.get("id", "-"))
        print("Nama     :", user.get("nama", "-"))
        print("Username :", user.get("username", "-"))
        print("Role     :", role["nama"] if role else "Tidak diketahui")


def menu_admin(user):
    while True:
        print("\n" + "=" * 45)
        print("           MENU ADMIN - WARUNG HARATA")
        print("=" * 45)
        print(f"Admin: {user['nama']}")
        print("1. Detail transaksi")
        print("2. Detail pengguna")
        print("0. Logout")
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            tampilkan_detail_transaksi()
        elif pilihan == "2":
            tampilkan_detail_user()
        elif pilihan == "0":
            print("Admin logout.")
            return
        else:
            print("Pilihan tidak tersedia.")


def main():
    print("=" * 45)
    print("        WARUNG HARATA")
    print("=" * 45)
    while True:
        id_role = pilih_peran()
        if id_role is None:
            print("Program ditutup.")
            break
        user = autentikasi_peran(id_role)
        if not user:
            continue
        if id_role == 1:
            menu_admin(user)
            continue

        print(f"Kasir: {user['nama']}")
        while True:
            proses_transaksi(user)
            ulang = input("\nLayani pelanggan berikutnya? (y/n): ").strip().lower()
            if ulang != "y":
                print("Kasir logout.")
                break
    
if __name__ == "__main__":
    main()