while True:
    print("\n=== MENU SEDERHANA ===")
    print("1. Tampilkan 10 bilangan pertama")
    print("2. Tampilkan bilangan genap 1-20")
    print("3. Hitung jumlah 1-100")
    print("4. Keluar")

    menu = input("Pilih menu: ")

    if menu == "1":
        print("\n10 bilangan pertama:")
        for i in range(1, 11):
            print(i, end=" ")
        print()

    elif menu == "2":
        print("\nBilangan genap 1-20:")
        for i in range(1, 21):
            if i % 2 == 0:
                print(i, end=" ")
        print()

    elif menu == "3":
        total = 0
        for i in range(1, 101):
            total += i
        print("\nJumlah dari 1-100 adalah:", total)

    elif menu == "4":
        print("Keluar dari program...")
        break

    else:
        print("Menu tidak valid, coba lagi!")