from add_book import add_book
from issue_book import issue_book
from return_book import return_book
from data_manager import load_data

def show_books():
    data = load_data()
    if not data:
        print("No books found!")
    else:
        for book, info in data.items():
            print(book, "->", info["status"], "(", info["user"], ")")

while True:
    print("\n--- LIBRARY SYSTEM ---")
    print("1. Add Book")
    print("2. Show Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter choice your number : ")

    if choice == "1":
        add_book()
    elif choice == "2":
        show_books()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        print("Thank You for visit !")
        break
    else:
        print("Invalid choice!")