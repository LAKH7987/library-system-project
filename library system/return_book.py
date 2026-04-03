from data_manager import load_data, save_data

def return_book():
    data = load_data()

    book = input("Enter book name: ")

    if book in data:
        if data[book]["status"] == "issued":
            data[book]["status"] = "available"
            data[book]["user"] = "none"
            save_data(data)
            print("Book returned!")
        else:
            print("Book was not issued!")
    else:
        print("Book not found!")