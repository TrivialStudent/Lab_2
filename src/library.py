from book import Book
import json
import pandas as pd


class Library:
    def __init__(self, path="dataset.json"):
        self.path = path
        self.books = self._load_books()


    def _load_books(self):
        try:
            with open(self.path, 'r') as f:
                data = json.load(f)
            return [Book(**book) for book in data]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _save_all(self):
        with open(self.path, 'w') as f:
            json.dump([book.__dict__ for book in self.books], f, indent=4)
    def view_all(self):
        return self.books
    @staticmethod
    def export_to_csv(data):
        df = pd.DataFrame([book.__dict__ for book in data])
        print(df)
        df.to_csv("C:/Users/Stoic/OneDrive/Desktop/Lab2/Lab_2/data/export.csv", index=False)

    def delete(self, title: str):
        for index, book in enumerate(self.books):
            if book.title.lower() == title.lower():
                deleted = self.books.pop(index)
                self._save_all()
                return deleted
        return None

    def searchAnyMatch(self, **kwargs):
        results = []
        for index, book in enumerate(self.books):
            for key,value in kwargs.items():
                if key in book.__dict__:
                    if value == book.__dict__[key]:
                        results.append(book)

        return results if results else None

    def searchFullMatch(self, **kwargs):
        search_res = []
        for book in self.books:
            matches = []
            for key,value in kwargs.items():
                matches.append(getattr(book, key) == value)

            if matches and all(matches):
                search_res.append(book)
        return search_res


    def add_book(self,book: Book):
        for b in self.books:
            if b.ISBN == book.ISBN:
                print("DUPLICATE ISBN")
                return None
        self.books.append(book)
        self._save_all()

    def update(self, title_update: str, **kwargs):
        for book in self.books:
            if book.title.lower() == title_update.lower():
                print(f"Book: {book.title} was found")
                def check_type(key, value):
                    if key == "pages":
                        try:
                            return int(value)
                        except ValueError:
                            print("Invalid pages value")
                            return None
                    if key == "rating":
                        try:
                            return float(value)
                        except ValueError:
                            print("Invalid rating")
                            return None
                    if key == "status":
                        if isinstance(value, bool):
                            return value
                        return str(value).lower() in {"true", "yes", "available"}
                    return value
                for key, value in kwargs.items():
                    setattr(book, key, check_type(key,value))
            self._save_all()
            return book
        print("NOT FOUND")
        return None


    def sort_by_alphabet(self, start, param="title"):
        if start.lower() == "ascending":
            return sorted(self.books, key=lambda book: getattr(book, param))
        elif start.lower() == "descending":
            return sorted(self.books, key=lambda book: getattr(book,param), reverse=True)
        else:
            print("Please enter ascending or descending correctly")



