kontak1 = {
    'nama' : 'Andika',
    'hp' : '08123123123',
}

kontak2 = {
    'nama' : 'Putri',
    'hp' : '08123123123',
}

kontak = [kontak1, kontak2]

def melihat_kontak(kontak):
    if kontak:
        for nomor, kontak_item in enumerate(kontak, start=1):
                print(f"{nomor}. {kontak_item['nama']} ({kontak_item['hp']})")
    else:
        print("Kontak kosong!")

def tambah_kontak(kontak):
    nama = input("Masukan nama: ")
    hp = input("Masukan nomor hp: ")
    kontakBaru = {'nama' : nama, 'hp' : hp}
    kontak.append(kontakBaru)
    print("Kontak berhasil ditambahkan!")

def hapus_kontak(kontak):
    if kontak:
        melihat_kontak(kontak)
            
        try:
            index_hapus = int(input("Masukan nomor urut kontak yang ingin dihapus: "))
                
            #1 itu batas bawah dan batas atas nya panjang kontak
            if 1 <= index_hapus <= len(kontak):
                del kontak[index_hapus - 1]
                print("Kontak berhasil dihapus!")
            else:
                print("Nomor kontak yang anda masukin tidak ada.")
        except ValueError:
            print("Wajib masukin angka!")
    else:
        print("Kontak kosong!")

def edit_kontak(kontak):
    if kontak:
        melihat_kontak(kontak)

        try:
            index_edit = int(input("Masukan nomor urut kontak yang ingin di edit: "))

            if 1 <= index_edit <= len(kontak):
                kontak[index_edit-1]['nama'] = input("Masukan nama baru: ")
                kontak[index_edit-1]['hp'] = input("Masukan nama baru: ")
                print("Kontak berhasil di edit!")
        except ValueError:
            print("Wajib masukin angka!")
    else:
        print("Kontak kosong!")

while True:
    print("Menu Kontak")
    print("1. Melihat Kontak")
    print("2. Menambah Kontak")
    print("3. Menghapus Kontak")
    print("4. Edit Kontak")
    print("5. Keluar Kontak")
    pilihan = input("Masukan menu yang anda pilih(1, 2, 3, 4, 5): ")

    if pilihan == '1':
        melihat_kontak(kontak)
    elif pilihan == '2':
        tambah_kontak(kontak)
    elif pilihan == '3':
        hapus_kontak(kontak)
    elif pilihan == '4':
        edit_kontak(kontak)
    elif pilihan == '5':
        break
    else:
        print("Masukan pilihan yang benar!")