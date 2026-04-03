from data_manager import load_data, save_data

def add_book():
    data = load_data()
    password = 1234
    book = input("Enter book name: ")
    pass1 = int(input("enter 4 digit passwod for add book : "))
    
    if pass1 == password :
        if book in data:
            print("Book already exists!")
        else:
            data[book] = {"status": "available", "user": "none"}
            save_data(data)
            print("Book added!")
    else : 
        print("Wrong Password , you can't add book")