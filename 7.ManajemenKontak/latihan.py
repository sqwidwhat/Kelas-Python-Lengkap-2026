kontak1 = {
    'nama' : 'Andika',
    'hp' : '08123123123',
}

kontak2 = {
    'nama' : 'Putri',
    'hp' : '08123123123',
}

kontak = [kontak1, kontak2]

while True:
    print("Menu Kontak")
    print("1. Melihat Kontak")
    print("2. Menambah Kontak")
    print("3. Menghapus Kontak")
    print("4. Keluar Kontak")
    pilihan = input("Masukan menu yang anda pilih(1, 2, 3, 4): ")

    if pilihan == '1':
        for key, item in enumerate(kontak, start=1):
            print(f"{key}. {item['nama']} ({item['hp']})")
    elif pilihan == '2':
        nama = input("Masukan nama: ")
        hp = input("Masukan nomor hp: ")
        kontakBaru = {'nama' : nama, 'hp' : hp}
        kontak.append(kontakBaru)
        print("Kontak berhasil ditambahkan!")
    elif pilihan == '3':
        for key, item in enumerate(kontak, start=1):
            print(f"{key}. {item['nama']} ({item['hp']})")
        
        try:
            hapus = int(input("Masukan nomor urut kontak yang ingin dihapus: "))
            
            #1 itu batas bawah dan batas atas nya panjang kontak
            if 1 <= hapus <= len(kontak):
                del kontak[hapus-1]
                print("Kontak berhasil dihapus!")
            else:
                print("Nomor kontak yang anda masukin tidak ada.")
        except ValueError:
            print("Wajib masukin angka!")
    elif pilihan == '4':
        break
    else:
        print("Masukan pilihan yang benar!")