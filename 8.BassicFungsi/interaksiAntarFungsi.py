def tambah_agenda(agenda, agendaBaru):
    agenda.append(agendaBaru)
    print("Agenda berhasil ditambahkan")

def lihat_agenda(agenda):
    if agenda:
        print("Daftar Agendaku: ")
        for index, item in enumerate(agenda):
            print(f"{index +1}. {item}")
    else:
        print("Agenda Kosong!")

def hapus_agenda(agenda):
    print("Daftar Agendaku: ")
    if agenda:
        for index, item in enumerate(agenda):
            print(f"{index +1}. {item}")

        i_hapus = int(input("Masukan nomor agenda yang akan dihapus: "))
        if 1 <= i_hapus <= len(agenda):
            del agenda[i_hapus - 1]
            print("Agenda berhasil dihapus")
        else:
            print("Nomor yang anda masukan salah!")
    else:
        print("Agenda Kosong!")

def main():
    agenda = []
    while True:
        print("Agendaku:")
        print("1. Menambah Agenda")
        print("2. Melihat Agenda")
        print("3. Hapus Agenda")
        print("4. Keluar Agenda")

        pilihan = input("Masukan nomor pilihan: ")
        if pilihan == "1":
            agendaBaru = input("Masukan agenda baru: ")
            tambah_agenda(agenda, agendaBaru)
        elif pilihan == "2":
            lihat_agenda(agenda)
        elif pilihan == "3":
            hapus_agenda(agenda)
        elif pilihan == "4":
            break
        else:
            print("Pilihan anda salah!")

    print("Keluar dari agenda")

main()