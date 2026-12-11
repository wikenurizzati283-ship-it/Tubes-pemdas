def tampilkan_role():
    print("\n=== DATA ROLE ===")

    for data in get_all_role():
        print(f'ID Role   : {data["id"]}')
        print(f'Nama Role : {data["nama"]}')
        print("----------------------")