from book import Book
from library import Library
import utils

lib = Library()

def search_book():
    out = None
    while True:
        try:
            choice = int(input("Please enter 1 if you would like to search for any book matching a certain criteria, or 2 if you would only like to search for full matches: "))
            if choice in [1, 2]:
                break
        except ValueError:
            print("ENTER 1 or 2")
    kwargs = input("Please enter your search criteria (title=str, author=str, pages=int, rating=float, ISBN=str, status=bool): ")
    if choice == 1:
        out = lib.searchAnyMatch(**utils.parse_kwarg(kwargs))
        if out is not None:
            utils.print_pretty(out)
    elif choice == 2:
        out = lib.searchFullMatch(**utils.parse_kwarg(kwargs))
        if out is not None:
            utils.print_pretty(out)
    else:
        print("Error occurred")
    while True:
        csv = input("Do you wish to save this to CSV (y/n)?")
        if csv == "y":
            try:
                if out:
                    lib.export_to_csv(out)
                    break
                else:
                    print("No results to export.")
            except Exception as e:
                print(e)
        if csv == "n":
            break
        else:
            print("Enter y or n")


def add_book():
    while True:
        title = input("Enter a title: ")
        if title:
            break
    while True:
        author = input("Enter a author: ")
        if author:
            break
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
    while True:
        ISBN = input("Please enter book ISBN: ").strip()
        if ISBN:
            break
    while True:
        temp_status = input("Enter book status (available/checked out or boolean): ")
        status = utils.check_bool(temp_status)
        if status is not None:
            break
        print("invalid status")
    new_book = Book(title, author, length, rating, ISBN, status)
    if lib.add_book(new_book) is not None:
        print(f"Following book added:\n\n{new_book}\n")

def delete_book():
    print("So you want to delete a book, please enter the title below")
    title = input("title: ")
    print(f"-----------------------------\ndeleted book:\n{lib.delete(title)}")

def update_book():
    print("So you want to update a book, please enter the title, then **kwargs arguments for each key-value pair you wish to update")
    title = input("title: ")
    key_value = input("**kwargs arguments: (title=str, author=str, pages=int, rating=float, ISBN=str, status=bool): ")
    info = (utils.parse_kwarg(key_value))
    print(info)
    print(lib.update(title,**info))

def sort_catalog():
    print("So you want to sort the catalog!")
    attribute = input("enter what attribute you want to sort by (e.g. title, author, rating, ISBN, pages, status): ")
    if attribute not in ["title", "author", "rating", "ISBN", "pages", "status"]:
        print("ENTER AN ATTRIBUTE")
        return None
    while True:
        order = input("Do you want to sort by ascending or descending order? ")
        if order.lower() in ["ascending", "descending"]:
            break
    sorted_books = lib.sort_by_alphabet(order, attribute)
    print("\n---- Sorted Catalog ----")
    utils.print_pretty(sorted_books)


def introduction():
    while True:
        print("")
        print("Welcome To Santos Library!")
        print("To begin, please enter a selection 1-7 (ints only!)")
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
                    utils.print_pretty(lib.books)
                elif choice == 6:
                    sort_catalog()
                elif choice == 7:
                    print("Thank You!")
                    break
        except ValueError:
            print("ENTER AN INTEGER")

if __name__ == '__main__':
    introduction()