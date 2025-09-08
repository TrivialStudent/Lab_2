from book import Book
from library import Library

lib = Library()


def intro():
    print("Welcome To Santos Library!")
    print("To begin, please enter a selection 1-6 (ints only!)")
    print("1: add a book")
    print("2: search for a book")
    print("3: delete a book")
    print("4: edit a book")
    print("5: see full catalog")
    print("6: sort catalog")
    print("7: quit :(")

def get_step():
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("ENTER AN INTEGER")
    if choice < 1 or choice > 6:
        print("ENTER BETWEEN 1 AND 6")
        get_step()
    if choice == 1:
        add_book()

def search_book():
    while True:
        try:
            choice = int(input("Please enter 1 if you would like to search for any book (searchAny) certain criteria, or 2 if you would only like to search for full matches"))
            if choice != 1 or choice != 2:
                break
        except ValueError:
            print("ENTER 1 or 2")

def add_book():
    title = input("Enter a title: ")
    author = input("Enter a author: ")
    while True:
        try:
            length = int(input("Enter number of pages: "))
            if length > 0:
                break
            print("NO BOOK IS THAT SHORT")
        except ValueError:
            print("ENTER INT")


    while True:
        try:
            rating = float(input("Enter rating (0–5): "))
            if 0 <= rating <= 5:
                break
            print("Rating must be between 0 and 5.")
        except ValueError:
            print("Please enter a number (float or int) for rating.")

    print("Please enter book ISBN: ")
    try:
        ISBN = input()
    except ValueError:
        print("ENTER AN ISBN CORRECTLY")
        add_book()
    new_book = Book(title, author, length, rating, ISBN)
    lib.add_book(new_book)
    print(f"Following book added:\n{new_book}")







if __name__ == '__main__':
    book1 = Book("Adventure of Lorcan", "Lorcan Purcell", 100, 4.5, "1022", True)
    #lib.add_book(book1)
    print(book1)