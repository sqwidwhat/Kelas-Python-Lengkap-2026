#tuple
a = (1, 2, 3)

#data berbeda
b = (1, "dua", [3])

#nestes tuple
c = (1, 2, (3, 4), 5)

#indexing dan slicing
print(a[0])
print(a[0:2])

#nilainya tidak dapat diubah

#concatenation dan multipication
print(a + b)
print(a * 4)

#count()
d = (1, 2, 3, 1, 4)
print(d.count(1))

#index()
print(d.index(1))

#tuple()
e = [1, 2, 3]
e = tuple(e)
print(e)

#len()
print(len(e))