# ==========================================
# Nama     : Zenia Astira Lola Madani
# NIM      : [240301023]
# Kelas    : PM 5A (Pendidikan Matematika)
# Deskripsi: Aplikasi Matematika Sederhana (Bangun Datar, Kalkulator, & Bangun Ruang)
# ==========================================

import math

while True:
    print("\n=== APLIKASI MATEMATIKA SEDERHANA (UTS PM 5A) ===")
    print("1. Keliling & Luas Bangun Datar")
    print("2. Kalkulator Sederhana")
    print("3. Volume Bangun Ruang")
    print("0. Keluar")

    pilihan = input("Pilih menu (0-3): ")

    # ------------------------------------------
    # MODUL 1: KELILING & LUAS BANGUN DATAR
    # ------------------------------------------
    if pilihan == "1":
        while True:
            print("\n--- KELILING & LUAS BANGUN DATAR ---")
            print("1. Persegi")
            print("2. Persegi Panjang")
            print("3. Segitiga")
            print("4. Lingkaran")
            print("0. Kembali ke Menu Utama")

            sub1 = input("Pilih bangun datar (0-4): ")

            if sub1 == "0":
                break
            elif sub1 == "1":
                try:
                    s = float(input("Masukkan sisi persegi: "))
                    if s <= 0:
                        print("Error: Panjang sisi harus lebih dari 0!")
                    else:
                        keliling = 4 * s
                        luas = s * s
                        print(f"Keliling Persegi : {keliling:.2f}")
                        print(f"Luas Persegi     : {luas:.2f}")
                except ValueError:
                    print("Error: Masukkan angka yang valid!")

            elif sub1 == "2":
                try:
                    p = float(input("Masukkan panjang: "))
                    l = float(input("Masukkan lebar  : "))
                    if p <= 0 or l <= 0:
                        print("Error: Panjang dan lebar harus lebih dari 0!")
                    else:
                        keliling = 2 * (p + l)
                        luas = p * l
                        print(f"Keliling Persegi Panjang : {keliling:.2f}")
                        print(f"Luas Persegi Panjang     : {luas:.2f}")
                except ValueError:
                    print("Error: Masukkan angka yang valid!")

            elif sub1 == "3":
                try:
                    a = float(input("Masukkan alas segitiga  : "))
                    t = float(input("Masukkan tinggi segitiga: "))
                    s1 = float(input("Masukkan sisi 1         : "))
                    s2 = float(input("Masukkan sisi 2         : "))
                    s3 = float(input("Masukkan sisi 3         : "))
                    if a <= 0 or t <= 0 or s1 <= 0 or s2 <= 0 or s3 <= 0:
                        print("Error: Semua ukuran harus lebih dari 0!")
                    else:
                        keliling = s1 + s2 + s3
                        luas = 0.5 * a * t
                        print(f"Keliling Segitiga : {keliling:.2f}")
                        print(f"Luas Segitiga     : {luas:.2f}")
                except ValueError:
                    print("Error: Masukkan angka yang valid!")

            elif sub1 == "4":
                try:
                    r = float(input("Masukkan jari-jari lingkaran: "))
                    if r <= 0:
                        print("Error: Jari-jari harus lebih dari 0!")
                    else:
                        keliling = 2 * math.pi * r
                        luas = math.pi * (r ** 2)
                        print(f"Keliling Lingkaran : {keliling:.2f}")
                        print(f"Luas Lingkaran     : {luas:.2f}")
                except ValueError:
                    print("Error: Masukkan angka yang valid!")
            else:
                print("Pilihan tidak valid, silakan pilih 0-4.")

    # ------------------------------------------
    # MODUL 2: KALKULATOR SEDERHANA
    # ------------------------------------------
    elif pilihan == "2":
        while True:
            print("\n--- KALKULATOR SEDERHANA ---")
            print("Operator tersedia: +, -, *, /, //, %, **")
            print("Ketik '0' pada operator untuk kembali ke Menu Utama")

            op = input("Pilih operator (+, -, *, /, //, %, ** atau 0): ")

            if op == "0":
                break
            elif op in ("+", "-", "*", "/", "//", "%", "**"):
                try:
                    bil1 = float(input("Masukkan bilangan pertama: "))
                    bil2 = float(input("Masukkan bilangan kedua  : "))
                except ValueError:
                    print("Error: Masukkan angka yang valid!")
                    continue

                if op == "+":
                    hasil = bil1 + bil2
                    print(f"Hasil: {bil1} + {bil2} = {hasil:.2f}")
                elif op == "-":
                    hasil = bil1 - bil2
                    print(f"Hasil: {bil1} - {bil2} = {hasil:.2f}")
                elif op == "*":
                    hasil = bil1 * bil2
                    print(f"Hasil: {bil1} * {bil2} = {hasil:.2f}")
                elif op == "/":
                    if bil2 == 0:
                        print("Error: Tidak bisa membagi dengan nol!")
                    else:
                        hasil = bil1 / bil2
                        print(f"Hasil: {bil1} / {bil2} = {hasil:.2f}")
                elif op == "//":
                    if bil2 == 0:
                        print("Error: Tidak bisa membagi bulat dengan nol!")
                    else:
                        hasil = bil1 // bil2
                        print(f"Hasil: {bil1} // {bil2} = {hasil:.2f}")
                elif op == "%":
                    if bil2 == 0:
                        print("Error: Tidak bisa menghitung sisa bagi dengan nol!")
                    else:
                        hasil = bil1 % bil2
                        print(f"Hasil: {bil1} % {bil2} = {hasil:.2f}")
                elif op == "**":
                    hasil = bil1 ** bil2
                    print(f"Hasil: {bil1} ** {bil2} = {hasil:.2f}")
            else:
                print("Operator tidak valid! Silakan coba lagi.")

    # ------------------------------------------
    # MODUL 3: VOLUME BANGUN RUANG
    # ------------------------------------------
    elif pilihan == "3":
        while True:
            print("\n--- VOLUME BANGUN RUANG ---")
            print("1. Kubus")
            print("2. Balok")
            print("3. Tabung")
            print("4. Bola")
            print("5. Kerucut")
            print("0. Kembali ke Menu Utama")

            sub3 = input("Pilih bangun ruang (0-5): ")

            if sub3 == "0":
                break
            elif sub3 == "1":
                try:
                    s = float(input("Masukkan sisi kubus: "))
                    if s <= 0:
                        print("Error: Sisi harus lebih dari 0!")
                    else:
                        vol = s ** 3
                        print(f"Volume Kubus: {vol:.2f}")
                except ValueError:
                    print("Error: Masukkan angka yang valid!")

            elif sub3 == "2":
                try:
                    p = float(input("Masukkan panjang: "))
                    l = float(input("Masukkan lebar  : "))
                    t = float(input("Masukkan tinggi : "))
                    if p <= 0 or l <= 0 or t <= 0:
                        print("Error: Semua ukuran harus lebih dari 0!")
                    else:
                        vol = p * l * t
                        print(f"Volume Balok: {vol:.2f}")
                except ValueError:
                    print("Error: Masukkan angka yang valid!")

            elif sub3 == "3":
                try:
                    r = float(input("Masukkan jari-jari alas tabung: "))
                    t = float(input("Masukkan tinggi tabung        : "))
                    if r <= 0 or t <= 0:
                        print("Error: Jari-jari dan tinggi harus lebih dari 0!")
                    else:
                        vol = math.pi * (r ** 2) * t
                        print(f"Volume Tabung: {vol:.2f}")
                except ValueError:
                    print("Error: Masukkan angka yang valid!")

            elif sub3 == "4":
                try:
                    r = float(input("Masukkan jari-jari bola: "))
                    if r <= 0:
                        print("Error: Jari-jari harus lebih dari 0!")
                    else:
                        vol = (4 / 3) * math.pi * (r ** 3)
                        print(f"Volume Bola: {vol:.2f}")
                except ValueError:
                    print("Error: Masukkan angka yang valid!")

            elif sub3 == "5":
                try:
                    r = float(input("Masukkan jari-jari alas kerucut: "))
                    t = float(input("Masukkan tinggi kerucut        : "))
                    if r <= 0 or t <= 0:
                        print("Error: Jari-jari dan tinggi harus lebih dari 0!")
                    else:
                        vol = (1 / 3) * math.pi * (r ** 2) * t
                        print(f"Volume Kerucut: {vol:.2f}")
                except ValueError:
                    print("Error: Masukkan angka yang valid!")
            else:
                print("Pilihan tidak valid, silakan pilih 0-5.")

    elif pilihan == "0":
        print("Terima kasih telah menggunakan aplikasi ini!")
        break
    else:
        print("Pilihan tidak valid, silakan coba lagi.")