def tampilan_login():
    print("=" * 45)
    print("       KASIR WARUNG HARATA")
    print("=" * 45)
    kesempatan = 3
    while kesempatan > 0:
        username = input("Username : ").strip()
        password = input("Password : ").strip()
        user, data_role = login_user(username, password)
        if user:
            print(f'\nLogin berhasil. Selamat datang, {user["nama"]}!')
            return user, data_role
        kesempatan -= 1
        print(f"Username atau password salah. Sisa percobaan: {kesempatan}")
    print("Login gagal. Program dihentikan.")
    return None, None