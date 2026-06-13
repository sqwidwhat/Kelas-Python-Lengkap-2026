#dict
a = {1:"Andika", 2:"anggia", 3:[1, 2], 4:(5, 6)}

dataKaryawan = {
    "nama": ["dika", "indra", "ansar"],
    "umur": [20, 19, 32],
    "jabatan": ["mandor", "helper", "operator"]
}
print(dataKaryawan["umur"])

#key bersifat uniik tapi key tidak

#bersifat mutabel, dapat berubah
b = {1:"a"}
b[1] = "b"
print(b)

#bersifat heterogen

#get()
print(dataKaryawan.get("nama"))

#keys
print(dataKaryawan.keys())

#values
print(dataKaryawan.values())

#dict
c = dict()
print(c)
c[1] = "a"
print(c)