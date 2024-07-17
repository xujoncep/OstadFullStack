import backup


def book_lend(book_list):
    book_taker = input("Enter the name of the book taker: ")
    book_title = input("Enter the title of the book: ")

    flag = True
    for idx, book in enumerate(book_list):
        # Case insensitive search
        if book_title.lower() in book["title"].lower():
            print(
                f"Index: {idx+1} !!!\n{book['title']} - {', '.join(book['authors'])} - {book['isbn']} - {book['publish_year']} - {book['price']} - {book['quantity']}")
            flag = False

    if flag:
        print("No book found with this title")
    else:
        try:
            selected_idx = int(input("Enter a book index to lend: "))
            if selected_idx < 1 or selected_idx > len(book_list):
                raise IndexError  # Out of range index

            selected_book = book_list[selected_idx-1]

            if selected_book["quantity"] > 0:
                selected_book["quantity"] -= 1
                selected_book["book_takers"].append(book_taker)
                print("Book lent successfully!!!")
            else:
                print("Not enough books to lend (-_-)")

            backup.backup_book(book_list)
        except (ValueError, IndexError):
            print("Invalid book index entered. Please try again.")

    return book_list
