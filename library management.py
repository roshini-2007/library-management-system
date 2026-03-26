books = ["Python", "Java", "C++", "Data Structures", "AI"]

while True:
    print("\n----- LIBRARY MENU -----")
    print("1. View Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print("Available Books:")
        if len(books) == 0:
            print("No books available")
        else:
            for book in books:
                print("-", book)

    elif choice == "2":
        borrow = input("Enter book name to borrow: ")
        if borrow in books:
            books.remove(borrow)
            print("Book borrowed successfully")
        else:
            print("Book not available")

    elif choice == "3":
        return_book = input("Enter book name to return: ")
        if return_book in books:
            print("Book already in library")
        else:
            books.append(return_book)
            print("Book returned successfully")

    elif choice == "4":
        print("Thank you for using Library System")
        break

    else:
        print("Invalid choice, Please enter 1-4")
