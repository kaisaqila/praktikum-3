# PIN admin (gunakan 4 digit terakhir NIM Anda)
pin_admin = "3020"

percobaan = 0
while percobaan < 3:
    pin = input("Masukkan PIN Admin (4 digit NIM terakhir): ")
    if pin == pin_admin:
        print("PIN benar.\n")
        break
    else:
        percobaan += 1
        print("PIN salah.")
else:
    print("Kesempatan habis. Program tidak bisa dilanjutkan.")
    exit()

# Pilihan film dan tarif harga
film={"1":("Danur", 40000),
      "2": ("Jumbo", 42000),
      "3": ("Conjuring", 47000),
      "4": ("NKCTHI", 49000),
}


while True:
    print("\n== Daftar Film yang Tersedia ==")
    for key,(judul, harga)in film.items():
        print(key,judul,"harga:Rp",harga)

    # Pilih film
    while True:
        pilihan = input("Pilih film : ")
        if pilihan in film:
            judul, harga = film[pilihan]
            break
        else:
            print("Pilihan tidak tersedia, coba lagi.")

    # Memasukkan jumlah tiket 
    jumlah = int(input("Masukkan jumlah tiket yang akan dibeli: "))

    # Total harga
    total = harga * jumlah
    print("Total harga untuk", jumlah,"tiket", judul ,"adalah","Rp", total)

    # Pertanyaan ulang transaksi
    ulang = input("Apakah anda ingin melakukan transaksi lagi? (ya/tidak): ").lower()
    if ulang != "ya":
        print("Terima kasih sudah memesan.")
        break
