
def parse_kwarg(data) -> dict:
    parsed_data = {}
    pairs = data.split(",")
    for pair in pairs:
        if "=" in pair:
            key, value = pair.split("=", 1)
            key, value = key.strip(), value.strip()
            if value.isdigit():
                value = int(value)
            else:
                try:
                    value = float(value)
                except ValueError:
                    pass
            parsed_data[key.strip()] = value
        else:
            print(f"Skipped invalid pair: {pair}")
    return parsed_data

def print_pretty(book_data):
    for i, book in enumerate(book_data, 1):
        print(f"\n#{i}\n{book}")


def check_bool(data: str) -> bool:
    truthy = {"true", "yes", "y", "t", "1", "available"}
    falsey = {"false", "no", "n", "f", "0", "checked out"}
    normalized = data.lower().strip()
    if normalized in truthy:
        return True
    elif normalized in falsey:
        return False
    else:
        raise ValueError(f"Could not determine status from {data}")

