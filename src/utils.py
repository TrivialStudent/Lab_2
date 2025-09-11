
def parse_kwarg(data):
    parsed_data = {}
    pairs = data.split(",")
    for pair in pairs:
        if "=" in pair:
            key, value = pair.split("=", 1)
            parsed_data[key.strip()] = value.strip()
        else:
            print(f"Skipped invalid pair: {pair}")
    return parsed_data

def print_pretty(book_data):
    for i, book in enumerate(book_data, 1):
        print(f"\n#{i}\n{book}")
