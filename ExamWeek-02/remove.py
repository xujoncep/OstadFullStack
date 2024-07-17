import backup


def remove_book(book_list):
    search_key = input("Enter the title of a book to search and delete: ")

    # Flag to check if any book was found
    book_found = False
    for idx, book in enumerate(book_list):
        # Case insensitive search
        if search_key.lower() in book["title"].lower():
            print(
                f"Index: {idx+1} !!!\n{book['title']} - {', '.join(book['authors'])} - {book['isbn']} - {book['publish_year']} - {book['price']} - {book['quantity']}")
            book_found = True

    if not book_found:
        print("No book found with this title")
        return book_list

    try:
        selected_idx = int(input("Enter a book index to remove: "))
        if selected_idx < 1 or selected_idx > len(book_list):
            raise IndexError  # Out of range index

        book_list.pop(selected_idx-1)
        print("Book removed successfully!!!")

        backup.backup_book(book_list)
    except (ValueError, IndexError):
        print("Invalid book index entered. Please try again.")

    return book_list
