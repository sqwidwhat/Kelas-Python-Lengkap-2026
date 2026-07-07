#Program Manajemen Kontak

kontak1 = {'nama' : "Andi", 'hp' : "0923942039", "email" : "aakdj@gmail.com"}
kontak2 = {'nama' : "Ani", 'hp' : "8575678345", "email" : "sdfwe@gmail.com"}
kontak = [kontak1, kontak2]
while True:
    print("\nMenu Kontak")
    print("\n1. Melihat Semua Kontak")
    print("\n2. Menambahkan Kontak")
    print("\n3. Menghapus Kontak")
    print("\n4. Keluar Kontak")

    pilihan = input("\nMasukan pilihan anda(1, 2, 3, 4): ")
    if pilihan == "1":
        if kontak:
            for i, key in enumerate(kontak):
                print(f'{i+1}. {key["nama"]} ({key["hp"]}, {key["email"]})') 
        else:
            print("Kontak Masih Kosong")
    elif pilihan == "2":
        nama  =input("Masukan nama kontak yang baru: ")
        hp  =input("Masukan nomor hp kontak yang baru: ")
        email  =input("Masukan email kontak yang baru: ")
        kontakBaru = {'nama' : nama, 'hp':hp, 'email':email}
        kontak.append(kontakBaru)
        print("\nKontak baru berhasil ditambahkan")
    elif pilihan == "3":
        if kontak:
            for i, key in enumerate(kontak):
                print(f'{i+1}. {key["nama"]} ({key["hp"]}, {key["email"]})') 

            i_hapus = int(input("Masukan nomor kontak yang akan dihapus: "))
            if i_hapus == kontak:
                del kontak[i_hapus-1]
                print("Kontak berhasil dihpus")
            else:
                print("Nomor yang anda masukan salah")
        else:
           print("Kontak Masih Kosong")
    elif pilihan == "4":
        break
    else:
        print("Anda memasukan pilihan yang salah!")