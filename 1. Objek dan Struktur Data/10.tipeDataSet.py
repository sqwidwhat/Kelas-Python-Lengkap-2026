#set
#tidak beruruan sesuai dengan inputnya
a = {1, 2, 3.45, "andika"}
print(a)

#tidak bisa indexing
#bersifat unik tidak bisa sama

b = {1, 2, 3, 4}
c = {4, 5, 6}

#union() menggabungkan
print(b.union(c))
print(b|c)

#intersection() menemukan elemen yang sama
print(b.intersection(c))

#diference() menemukan elen yang ada pada set 1 tetapi tidak ada di set 2
print(b.difference(c))
print(b-c)

#symentric
print(b.symmetric_difference(c))
print(b ^ c)

#add()
e = {1, 2, 3}
e.add(10)
print(e)

#update()
e.update((4, 5, 6))
print(e)

#remove
e.remove(10)
print(e)

#set()
r = [11, 12, 13]
r = set(r)
print(r)

#frozen set() tidak dapat mengubah
g = frozenset(r)
print(type(g))
