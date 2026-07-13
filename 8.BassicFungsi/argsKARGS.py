def cetakNama(namaSatu, namaDua):
    print(f"nama 1 : {namaSatu}")
    print(f"nama 2 : {namaDua}")

cetakNama("Andika", "Anggia")

#args(otomatis jadi tuple)
def cetak(*nama):
    print(type(nama))
    for index, item in enumerate(nama):
        print(f"{index+1}. {item}")
cetak("Andika", "Anggia")

#kwargs(membuat argument yang dimasukan menjadi dictionary)
def cetak_alamat(**alamat):
    print(alamat)
    for i,_ in enumerate(alamat):
        print(f"{alamat['nama'][i]} beralamat di {alamat ['alamat'] [i]}")

cetak_alamat(nama = ["Andika", "Anggia"], alamat= ["Jl. Sejarah", "Gg. Almukslisin"])