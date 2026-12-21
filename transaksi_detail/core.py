from database import transaksi_detail

def tambah_detail(id_transaksi, menu, harga, qty):
    detail = {
        "id": len(transaksi_detail) + 1,
        "id_transaksi": id_transaksi,
        "id_hidangan": menu["id"],
        "nama_hidangan": menu["nama_hidangan"],
        "harga_jual": harga,
        "qty": qty,
        "sub_total": harga * qty
    }
    transaksi_detail.append(detail)
    return detail

def hitung_total_detail(keranjang):
    return sum(item["sub_total"] for item in keranjang)