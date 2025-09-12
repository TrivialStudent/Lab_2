def parse_kwarg(data: str) -> dict:
    parsed_data = {}
    if not data:
        print("No pairs provided")
        return parsed_data
    pairs = data.split(",")
    for pair in pairs:
        pair = pair.strip()
        if "=" not in pair:
            print(f"Skipped invalid pair")
            continue
        try:
            key, value = pair.split("=", 1)
            key, value = key.strip(), value.strip()
            if not key or not value:
                print(f"Skipped empty key or value in pair")
                continue
            parsed_data[key] = value
        except ValueError:
            print(f"Skipped invalid pair: {pair}")
    return parsed_data

def print_pretty(book_data):
    if len(book_data) == 0:
        print("No books in the catalog yet.")
    for i, book in enumerate(book_data, 1):
        print(f"\n#{i}\n{book}")

def check_bool(data: str) -> bool:
    if not data:
        return None
    truthy = {"true", "yes", "y", "t", "1", "available"}
    falsey = {"false", "no", "n", "f", "0", "checked out"}
    normalized = data.lower().strip()
    if normalized in truthy:
        return True
    elif normalized in falsey:
        return False
    else:
        return None

def filter_for_search(self, key, value):

    if key == "pages":
        try:
            return int(value)
        except ValueError:
            return value
    if key == "rating":
        try:
            return float(value)
        except ValueError:
            return value
    if key == "status":
        return check_bool(value)