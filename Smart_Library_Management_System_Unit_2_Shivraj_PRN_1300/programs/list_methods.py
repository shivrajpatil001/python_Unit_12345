"""List methods for maintaining the library inventory."""
books = ["1984", "Dune", "Emma"]
books.append("Atomic Habits")
books.insert(0, "The Hobbit")
books.extend(["Hamlet", "Jane Eyre"])
print("After append/insert/extend:", books)
books.remove("Hamlet")
last_book = books.pop()
print("Removed with pop:", last_book)
print("Index of Dune:", books.index("Dune"))
print("Count of Dune:", books.count("Dune"))
books.sort()
print("Sorted:", books)
books.reverse()
print("Reversed:", books)
long_titles = [title for title in books if len(title) > 4]
print("Titles longer than 4 characters:", long_titles)
books.clear()
print("After clear:", books)
