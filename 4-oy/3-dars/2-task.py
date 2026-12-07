class Library:
    def __init__(self, books: list):
        self.books = books
    def __str__(self):
        return f"{self.books}"
    def __len__(self):
        return len(self.books)
    def add_book(self, book_name):
        return self.books.append(book_name)

lib = Library(["Python Asoslari", "Sun'iy Intellekt"])
print(len(lib))  # 2
lib.add_book("Ma'lumotlar bazasi")
print(len(lib))  # 3