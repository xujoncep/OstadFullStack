def search_book(book_list):
    search_key = input("Enter the title or ISBN of a book to search: ")

    book_set = set()
    flag = False
    for idx, book in enumerate(book_list):
        if search_key.lower() in book["title"].lower() or search_key in book["isbn"]:
            book_info = f"Index: {idx+1} !!!\n{book['title']} - {', '.join(book['authors'])} - {book['isbn']} - {book['publish_year']} - {book['price']} - {book['quantity']}"
            book_set.add(book_info)
            flag = True

    if not flag:
        print("No book found (-_-)")
    else:
        for book in book_set:
            print(book)


def search_by_author(book_list):
    author = input("Enter the author of a book to search: ")

    flag = False
    for idx, book in enumerate(book_list):
        # Case insensitive search
        if any(author.lower() in a.lower() for a in book["authors"]):
            print(
                f"Index: {idx+1} !!!\n{book['title']} - {', '.join(book['authors'])} - {book['isbn']} - {book['publish_year']} - {book['price']} - {book['quantity']}")
            flag = True

    if not flag:
        print("No book found (-_-)")
