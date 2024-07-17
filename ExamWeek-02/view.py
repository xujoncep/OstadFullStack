def view_all_books(book_list):
    for book in book_list:
        print(
            book["title"],
            book["authors"],
            book["isbn"],
            book["publishing_year"],
            book["price"],
            book["quantity"],
            sep=" | "  # for separating with " | "
        )


def lended_books_lenders(book_list):
    for idx, book in enumerate(book_list):
        if book.get("book_takers"):  # Check if there are any takers
            print(
                f"Index: {idx+1} !!!\n{book['title']} - {book['isbn']} - {book['quantity']} - {', '.join(book['book_takers'])}")
