def tampil_menu():
    print("\n====== ANMON RESORT BINTAN ======")
    print("1. Lihat Kamar")
    print("2. Booking Kamar")
    print("3. Lihat Harga")  
    print("4. Keluar") 



def lihat_kamar():
    print("\n========== DAFTAR KAMAR ==========")    
    print("1. Standart")
    print("2. Deluxe")
    print("3. Suite")

def harga_kamar():
    print("\n=====Jenis Kamar Dan Harganya=====")
    print("1. Standard : 500000")
    print("2. Deluxe : 800000")
    print("3. Suite : 1200000")

def booking():
    nama = input("Masukkan nama:")
    kamar = int(input("Pilih Kamar (1-3)        : "))
    malam = int(input("Lama Menginap (malam)    : "))
    
    if kamar == 1:
        harga = 500000
        jenis = "Standard"

    elif kamar == 2 :
        harga = 800000
        jenis = "Deluxe"

    elif kamar == 3 :
        harga = 1200000
        jenis = "Suite"
    
    else :
        print("Pilihan tidak valid")
        return

    total = harga*malam

    print("\n===== STRUK BOOKING =====")
    print("Nama            :", nama)
    print("Jenis Kamar     :", jenis)
    print("Harga per malam :", harga)
    print("Lama Menginap   :", malam)
    print("Total Bayar     :", total)

def menu_utama():
    while True:
        tampil_menu()
        pilih = int(input("\nPilih Menu :"))

        if pilih == 1:
            lihat_kamar()

        elif pilih == 2:
            booking()
        
        elif pilih == 3:
            harga_kamar()

        elif pilih == 4:

            print("Terimakasih Telah Mengguankan Sistem Booking")
            break

        else:
            print("Pilihan tidak Tersedia")

menu_utama()
