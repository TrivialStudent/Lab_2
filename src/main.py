from book import Book
from library import Library

lib = Library()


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
            if choice in [1, 2]:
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

def delete_book():
    print("So you want to delete a book, please enter the title below")
    title = input("title: ")
    print(f"-----------------------------\ndeleted book:\n{lib.delete(title)}")

def update_book():
    print("So you want to update a book, please enter the title, then **kwargs arguments for each key-value pair you wish to update")
    title = input("title: ").strip()
    key_value = input("**kwargs arguments: (title=str, author=str, pages=int, rating=float, ISBN=str, status=bool): ").strip()
    parsed_data = {}
    pairs = key_value.split(",")
    for pair in pairs:
        if "=" in pair:
            key, value = pair.split("=", 1)
            parsed_data[key.strip()] = value.strip()
        else:
            print(f"Skipped invalid pair: {pair}")
    print(lib.update(title,**parsed_data))

def sort_catalog():
    print("So you want to sort the catalog!")
    attribute = input("enter what attribute you want to sort by (e.g. title, author, rating, ISBN, pages): ")
    if attribute.lower() not in ["title", "author", "rating", "isbn", "pages"]:
        print("ENTER AN ATTRIBUTE")
        return None
    order = input("Do you want to sort by ascending or descending order? ")
    sorted_books = lib.sort_by_alphabet(order, attribute)
    print("\n---- Sorted Catalog ----")
    for i, book in enumerate(sorted_books, 1):
        print(f"\n#{i}\n{book}")


def introduction():
    while True:
        print("Welcome To Santos Library!")
        print("To begin, please enter a selection 1-6 (ints only!)")
        print("1: add a book")
        print("2: search for a book")
        print("3: delete a book")
        print("4: edit a book")
        print("5: see full catalog")
        print("6: sort catalog")
        print("7: quit :(")
        try:
            choice = int(input("Enter your choice: "))
            if choice >= 1 and choice <= 7:
                if choice == 1:
                    add_book()
                elif choice == 2:
                    search_book()
                elif choice == 3:
                    delete_book()
                elif choice == 4:
                    update_book()
                elif choice == 5:
                    for index, book in enumerate(lib.books):
                        print(f"\n#{index}\n{book}")
                elif choice == 6:
                    sort_catalog()
                elif choice == 7:
                    print("Thank You!")
                    break



        except ValueError:
            "ENTER AN INTEGER"





if __name__ == '__main__':
    introduction()