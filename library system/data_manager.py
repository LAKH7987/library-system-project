def load_data():
    data = {}
    try:
        with open("data.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 3:
                    book, status, user = parts
                    data[book] = {"status": status, "user": user}
    except FileNotFoundError:
        pass
    return data


def save_data(data):
    with open("data.txt", "w") as file:
        for book, info in data.items():
            file.write(f"{book},{info['status']},{info['user']}\n")