from data_manager import load_data

def show_books():
    data = load_data()
    if not data:
        print("No books found!")
    else:
        for book, info in data.items():
            print(book, "->", info["status"], "(", info["user"], ")")