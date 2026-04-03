from data_manager import load_data, save_data

def issue_book():
    data = load_data()

    book = input("Enter book name: ")

    if book in data:
        if data[book]["status"] == "available":
            user = input("Enter student name: ")
            data[book]["status"] = "issued"
            data[book]["user"] = user
            save_data(data)
            print("Book issued!")
        else:
            print("Already issued!")
    else:
        print("Book not found!")