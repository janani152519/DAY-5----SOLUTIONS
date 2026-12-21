books = {}
issued = []
authors = set()
while True:
    print("\n1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Available Books")
    print("6. Display Issued Books")
    print("7. Display Authors")
    print("8. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        bid = input("Enter book ID: ")
        if bid in books:
            print("Duplicate book ID")
        else:
            title = input("Enter book title: ").strip().title()
            author = input("Enter author: ").strip().title()
            books[bid] = [title, author, "Available"]
            authors.add(author)
            print("Book added successfully")
    elif ch == 2:
        search = input("Enter title to search: ").strip().lower()
        for bid, details in books.items():
            if search in details[0].lower():
                print(bid, details)
    elif ch == 3:
        bid = input("Enter book ID: ")
        if bid in books and books[bid][2] == "Available":
            books[bid][2] = "Issued"
            issued.append(books[bid][0])
            print("Book issued successfully")
        else:
            print("Book not available")
    elif ch == 4:
        bid = input("Enter book ID: ")
        if bid in books and books[bid][2] == "Issued":
            books[bid][2] = "Available"
            issued.remove(books[bid][0])
            print("Book returned successfully")
        else:
            print("Invalid book ID")
    elif ch == 5:
        print("Available Books:")
        for bid, details in books.items():
            if details[2] == "Available":
                print(details[0])
    elif ch == 6:
        print("Issued books:", issued)
    elif ch == 7:
        print("Authors:", sorted(authors))
    elif ch == 8:
        break
    else:
        print("Invalid choice")
