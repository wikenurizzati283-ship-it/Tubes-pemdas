from database import kategori_hidangan


def tampilkan_kategori():
    print("\n=== KATEGORI HIDANGAN ===")
    for item in kategori_hidangan:
        print(f'{item["id"]:2}. {item["nama_hidangan"]}')
