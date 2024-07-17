def backup_book(book_list):
    # Erase the file content before writing all entries
    with open("book_file.csv", "wt") as fp:
        pass

    with open("book_file.csv", "a", newline="\n") as fp:
        for book in book_list:
            # Ensure correct string formatting and escape characters
            authors = ",".join(book["authors"])  # Join authors with a comma
            # Join book takers with a comma
            book_takers = ",".join(book["book_takers"])
            line = f'{book["title"]}-{authors}-{book["isbn"]}-{book["publish_year"]}-{book["price"]}-{book["quantity"]}-{book_takers}\n'
            fp.write(line)
