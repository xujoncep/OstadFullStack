import backup


def book_return(book_list):
    book_taker = input("Enter the name of the book returner: ")
    book_title = input("Enter the title of the book: ")

    idx_list = []
    flag = True
    for idx, book in enumerate(book_list):
        # Case insensitive search
        if book_title.lower() in book["title"].lower():
            print(
                f"Index: {idx+1} !!!\n{book['title']} - {', '.join(book['authors'])} - {book['isbn']} - {book['publish_year']} - {book['price']} - {book['quantity']}")
            flag = False
            idx_list.append(idx)

    if flag:
        print("No book found with this title (-_-)")
    else:
        try:
            selected_idx = int(input("Enter a book index to return: "))
            if selected_idx < 1 or selected_idx > len(book_list):
                raise IndexError  # Out of range index

            if selected_idx-1 in idx_list and book_taker in book_list[selected_idx-1]["book_takers"]:
                book_list[selected_idx-1]["quantity"] += 1
                book_list[selected_idx-1]["book_takers"].remove(book_taker)
                print("Book returned successfully!!!")

                backup.backup_book(book_list)
            else:
                print("Invalid book taker or book index")
        except (ValueError, IndexError):
            print("Invalid book index entered. Please try again.")

    return book_list
