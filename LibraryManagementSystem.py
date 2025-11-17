class Book:
    def __init__(self, title, author, genre, publication, book_id):
        self.title = title
        self.author = author
        self.genre = genre
        self.publication = publication
        self.book_id = book_id
        self.is_borrowed = False

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return (f"[{self.book_id}] {self.title} by {self.author} | "
                f"Genre: {self.genre} | Publication: {self.publication} | {status}")


class Library:
    def __init__(self):
        self.books = []
        self.next_id = 1

    # 1️⃣ Add Book
    def add_book(self, title, author, genre, publication):
        book = Book(title, author, genre, publication, self.next_id)
        self.books.append(book)
        self.next_id += 1
        print(f"\n✅ Book added: {book}")

    # 2️⃣ Borrow Book
    def borrow_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.is_borrowed:
                    print("\n❌ This book is already borrowed.")
                else:
                    book.is_borrowed = True
                    print(f"\n📕 You borrowed: {book.title}")
                break
        else:
            # for-else used here: runs if no break (book not found)
            print("\n❌ No book found with that ID.")

    # 3️⃣ Return Book
    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.is_borrowed:
                    print("\nℹ️ This book was not borrowed.")
                else:
                    book.is_borrowed = False
                    print(f"\n📗 You returned: {book.title}")
                break
        else:
            print("\n❌ No book found with that ID.")

    # 4️⃣ Track Availability (List Books)
    def list_books(self, only_available=False):
        if not self.books:
            print("\n📭 No books in the library yet.")
            return

        print("\n📚 Books in Library:")
        for book in self.books:
            if only_available and book.is_borrowed:
                continue
            print("  " + str(book))

    # 5️⃣ Search by Title
    def search_by_title(self, query):
        query = query.lower()
        results = [book for book in self.books if query in book.title.lower()]

        if not results:
            print(f"\n❌ No books found with title containing: '{query}'")
        else:
            print(f"\n🔍 Search results for title '{query}':")
            for book in results:
                print("  " + str(book))

    # 6️⃣ Search by Author
    def search_by_author(self, query):
        query = query.lower()
        results = [book for book in self.books if query in book.author.lower()]

        if not results:
            print(f"\n❌ No books found by author containing: '{query}'")
        else:
            print(f"\n🔍 Search results for author '{query}':")
            for book in results:
                print("  " + str(book))


def main():
    library = Library()

    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. List All Books")
        print("5. List Available Books Only")
        print("6. Search Book by Title")
        print("7. Search Book by Author")
        print("8. Exit")
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            title = input("Enter book title: ").strip()
            author = input("Enter author name: ").strip()
            genre = input("Enter genre: ").strip()
            publication = input("Enter publication: ").strip()
            library.add_book(title, author, genre, publication)

        elif choice == "2":
            try:
                book_id = int(input("Enter book ID to borrow: "))
                library.borrow_book(book_id)
            except ValueError:
                print("\n❌ Invalid ID. Please enter a number.")

        elif choice == "3":
            try:
                book_id = int(input("Enter book ID to return: "))
                library.return_book(book_id)
            except ValueError:
                print("\n❌ Invalid ID. Please enter a number.")

        elif choice == "4":
            library.list_books(only_available=False)

        elif choice == "5":
            library.list_books(only_available=True)

        elif choice == "6":
            query = input("Enter title to search: ")
            library.search_by_title(query)

        elif choice == "7":
            query = input("Enter author to search: ")
            library.search_by_author(query)

        elif choice == "8":
            print("\n👋 Exiting Library System. Goodbye!")
            break

        else:
            print("\n❌ Invalid choice, please try again.")


if __name__ == "__main__":
    main()
