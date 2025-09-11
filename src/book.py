import json
from dataclasses import dataclass, asdict

@dataclass
class Book:
    title: str
    author: str
    pages: int
    rating: float
    ISBN: str
    status: bool
    def book_to_json(self, json_data = "dataset.json"):
        try:
            with open(json_data, 'r') as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            data = []
        entry = asdict(self)
        if not any(b["ISBN"] == entry["ISBN"] for b in data):
            data.append(entry)
        else:
            print(f"Book with ISBN {self.ISBN} already exists.")
        with open(json_data, 'w') as f:
            json.dump(data, f, indent=4)


    @classmethod
    def json_to_book(cls, title, json_data = "dataset.json"):
        with open(json_data, 'r') as f:
            data = json.load(f)
            for book in data:
                if book['title'] == title:
                    return cls(**book)
            return None
    def __str__(self):
        return (f"Title:{self.title},\n"
                f"Author: {self.author},\n"
                f"# of Pages: {self.pages},\n"
                f"Rating: {self.rating},\n"
                f"ISBN: {self.ISBN},\n"
                f"Status: { 'available' if self.status else 'checked out'}")





