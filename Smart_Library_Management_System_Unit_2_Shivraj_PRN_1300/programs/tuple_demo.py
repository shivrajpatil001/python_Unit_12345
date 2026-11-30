"""Tuple packing, unpacking, indexing and immutability."""
isbn = ("978", "0134685991")  # packing
prefix, number = isbn         # unpacking
print("ISBN tuple:", isbn)
print("Prefix:", prefix)
print("Number:", number)
publication = (2020, "3rd Edition", "Pearson")
year, edition, publisher = publication
print("Publication:", year, edition, publisher)
print("Count:", isbn.count("978"))
print("Index:", isbn.index("0134685991"))
# Tuples are immutable: assigning isbn[0] = "979" raises TypeError.
