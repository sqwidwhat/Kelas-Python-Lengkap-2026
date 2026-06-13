a = [1, 2, 3]
b = [4, 5, 6]

#indexing
print(a[2])
print(a[-2])

#slicing
print(b[:2]) 

#bersifat mutable
a[0] = "satu"
print(a)

#bisa digabung
print(a + b)

#mengaikan list dengan int
print(a * 3)

#method
#append() menambahkan anggota list
a.append(4)
print(a)

#sort() mengurutkan
c = [2, 1, 4, 7]
c.sort()
print(c)
print(sorted(c))

#reverse
c.reverse()
print(c)

#clear() menghapus
c.clear()
print(c)

#pop(i) mengembailikan dan menghapus list dengan indeks ke-i
e = ["a", "b", "c"]
e.pop(1)
print(e)

#konvrensi ke tipe data list
f = "hai"
f = list(f)
print(f)