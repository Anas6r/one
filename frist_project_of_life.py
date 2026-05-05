#created in 2024

library = [
    "To Kill a Mockingbird",
    "1984",
    "Pride and Prejudice",
    "The Great Gatsby",
    "Moby-Dick",
    "War and Peace",
    "The Catcher in the Rye",
    "Jane Eyre",
    "The Lord of the Rings",
    "Animal Farm",
    "Wuthering Heights",
    "The Chronicles of Narnia",
    "Crime and Punishment",
    "Brave New World",
    "The Hobbit",
    "Little Women",
    "Fahrenheit 451",
    "The Grapes of Wrath",
    "Dracula",
    "The Alchemist",
    "Don Quixote",
    "The Kite Runner",
    "Of Mice and Men",
    "The Odyssey",
    "The Iliad"
]


borrow_books = [

]


member = [
    'Anas',
    'David',
    'Joy',
    'Shahil',
    'Abdulla',
]
def manage_account():
    name = input("What is your account name? ").title().strip()
    if name in member:
        print(f"Nice to see you, {name}")
    else:
        option = input("Do you want to make an account? (yes/no): ").lower().strip()
        account(option)

def account(option):
    if option == "yes":
        new_user = input("What is your name? ").title().strip()
        member.append(new_user)
    else:
        print("You need an account to use the library system.")
        exit()


def add_book(book_name):
    flag = False
    for i in library:
        if book_name == i:
            flag = True
            break
    if flag:
        print("We have the book.")
    else:
        library.append(book_name)
        print("Book added successfully")


def remove_book(book_name):
    flag = False
    for i in library:
        if book_name == i:
            flag = True
            break
    if flag:
        library.remove(book_name)
        print("Book removed successfully")
    else:
        print("We don't have the book.")

def borrow_book(book_name):
    if book_name in borrow_books:
        print("This book is already borrowed.")
    elif book_name in library:
        library.remove(book_name)
        borrow_books.append(book_name)
        print("Book borrowed successfully.")
    else:
        print("We don't have the book.")


def return_book(book_name):
    if book_name in borrow_books:
        borrow_books.remove(book_name)
        library.append(book_name)
        print("Book returned successfully.")
    else:
        print("You cannot return a book that was never borrowed.")


def display_book():
    if not library:
        print("No books are available in library.")
    else:
        for i, book in enumerate(library, start=1):
            print(f"{i}. {book}")

def display_allborrow_books():
    if not borrow_books:
        print("No books are currently borrowed.")
    else:
        for i, book in enumerate(borrow_books, start=1):
            print(f"{i}. {book}")


def main():
    manage_account()
    while True:
        print("""
What do you want to do?
1. Add book
2. See all books
3. Remove book
4. Borrow a book
5. Return book
6. See all borrowed books
7. Count all books
8. Count all borrowed books
9. To quit
""")

        try:
            user = int(input())


            if user == 1:
                book_name = input("Which book do you want to add? ").strip()
                add_book(book_name)
            elif user == 2:
                display_book()
            elif user == 3:
                book_name = input("Which book do you want to remove? ").strip()
                remove_book(book_name)
            elif user == 4:
                book_name = input("Which book do you want to borrow? ").strip()
                borrow_book(book_name)
            elif user == 5:
                book_name = input("Which book do you want to return? ").strip()
                return_book(book_name)
            elif user == 6:
                display_allborrow_books()
            elif user == 7:
                print(len(library))
            elif user == 8:
                print(len(borrow_books))
            elif user == 9:
                break

        except (UnboundLocalError, ValueError):
            print("Give a valid input!")
        except (EOFError, KeyboardInterrupt):
            print("Thank you for using the library system. Goodbye!")
            break


if __name__ == "__main__":
    main()
