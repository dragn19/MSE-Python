library = {
    "The Silver Eyes" : "Scott Cawthon",
    "Harry Potter and the Philosopher's Stone" : "J. K. Rowling",
    "The Lord of the Rings" : "J. R. R. Tolkien",
    "A Game of Thrones" : "George R. R. Martin"
}

print(f"Current library: {library}")
end = 1


while end:
    command = input("Insert command (ADD|REMOVE|SEARCH|END): ")
    if "add " in command[0:4].lower():
        x = [_.strip() for _ in command[4:].split(',')]
        if x[0] not in library:
            library[x[0]] = x[1]
            print(f"Current library: {library}")
        else:
            print("This book is already in the library")
    elif "remove " in command[0:7].lower():
        if command[7:] in library:
            library.pop(command[7:])
            print(f"Current library: {library}")
        else:
            print("This book is not in the library")
    elif "search " in command[0:7].lower():
        if command[7:] in library:
            print(f"Book found: {command[7:]} by {library.get(command[7:])}")
        else:
            print("Book not found")
    elif command.lower() == "end":
            print("The current library are as follows:")
            for _ in library:
                print(f"{_} by {library.get(_)}")
            end -= 1
    else:
        print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author")