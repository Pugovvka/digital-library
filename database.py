
import sqlite3 as sq

def get_connection(db_name='database.db'):
    """Create database connection"""
    return sq.connect(db_name)

def create_author_table(conn):
    """Create author table"""
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS "author" (
          "id"	INTEGER NOT NULL UNIQUE,
          "first_name"	TEXT NOT NULL,
          "middle_name"	TEXT NOT NULL,
          "last_name"	TEXT NOT NULL,
          PRIMARY KEY("id" AUTOINCREMENT)
        )
    ''')
    conn.commit()

def create_book_table(conn):
    """Create book table"""
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS "book" (
          "id"	INTEGER NOT NULL UNIQUE,
          "title"	TEXT NOT NULL,
          "publication_year"	TEXT NOT NULL,
          "pages_number"	INTEGER NOT NULL,
          PRIMARY KEY("id" AUTOINCREMENT)
        )
    ''')
    conn.commit()

def create_author_book_table(conn):
    """Create author_book relation table"""
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS "author_book" (
            "author_id" INTEGER NOT NULL,
            "book_id" INTEGER NOT NULL,
            FOREIGN KEY("author_id") REFERENCES "author"("id"),
            FOREIGN KEY("book_id") REFERENCES "book"("id"),
            PRIMARY KEY("author_id", "book_id")
        )
    ''')
    conn.commit()

def create_tables():
    """Create all tables"""
    conn = get_connection()
    try:
        create_author_table(conn)
        create_book_table(conn)
        create_author_book_table(conn)
    except sq.Error as e:
        print(f"An error occurred: {e}")
    finally:
        conn.close()

def insert_book(conn, title, publication_year, pages_number):
    """Add a book to the book table"""
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO "book" (title, publication_year, pages_number)
        VALUES (?, ?, ?)
    ''', (title, publication_year, pages_number))
    conn.commit()

    cursor.execute('''
        SELECT * FROM "book"
        WHERE id = last_insert_rowid()
    ''')
    created_row = cursor.fetchone()

    return created_row
    
def insert_author(conn, first_name, middle_name, last_name):
    """Add an author to the author table"""
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO "author" (first_name, middle_name, last_name)
        VALUES (?, ?, ?)
    ''', (first_name, middle_name, last_name))
    conn.commit()

    cursor.execute('''
        SELECT * FROM "author"
        WHERE id = last_insert_rowid()
    ''')

    created_row = cursor.fetchone()

    return created_row
 
def insert_author_book(conn, author_id, book_id):
    """Добавляем связь автора и книги"""
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO "author_book" (author_id, book_id)           
        VALUES (?, ?)
        ''', (author_id, book_id))
    conn.commit()


    cursor.execute('''
        SELECT * FROM "author_book"
        WHERE rowid = last_insert_rowid()
    ''')

    created_row = cursor.fetchone()

    return created_row

def select_all_authors(conn):
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM "author"
        ''')

    return cursor.fetchall()

def select_all_books(conn):
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM "book"
        ''')
 
    return cursor.fetchall()


def select_authors_by_book(conn, book_id):
    """Select authors by book ID"""
    cursor = conn.cursor()
    cursor.execute('''
        SELECT a.*
        FROM "author" a
        JOIN "author_book" ab ON a.id = ab.author_id
        WHERE ab.book_id = ?
    ''', (book_id,))
    return cursor.fetchall()

def delete_author(conn, author_id):
    """Delete an author by ID"""
    cursor = conn.cursor()
    cursor.execute('''
        DELETE FROM "author"
        WHERE id = ?
    ''', (author_id,))
    conn.commit()

def delete_book(conn, book_id):
    """Delete a book by ID"""
    cursor = conn.cursor()
    cursor.execute('''
        DELETE FROM "book"
        WHERE id = ?
    ''', (book_id,))
    conn.commit()

def delete_author_book(conn, author_id, book_id):
    """Delete an author-book relation by author ID and book ID"""
    cursor = conn.cursor()
    cursor.execute('''
        DELETE FROM "author_book"
        WHERE author_id = ? AND book_id = ?
    ''', (author_id, book_id))
    conn.commit()

def insert_test():
    conn = get_connection()
    try:
        inserted_autor = insert_author(conn, first_name="Дурачок", middle_name="Петрович", last_name="Кек") 
        print(inserted_autor)

        inserted_book = insert_book(conn, title="Супер книжка", publication_year="2222", pages_number=100)
        print(inserted_book)

        inserted_author_book = insert_author_book(conn, author_id=inserted_autor[0], book_id=inserted_book[0])
        print(inserted_author_book)
    except sq.Error as e:
        print(f"An error occurred: {e}")
    finally:
        conn.close()

def select_test():
    conn = get_connection()
    try:

        # all_authors = select_all_authors(conn)
        # print(all_authors)

        all_books = select_all_books(conn)
        print(all_books)

        for book in all_books:
            book_authors = select_authors_by_book(conn, book_id=book[0])
            print(book[0], book[1])
            
            if not len(book_authors): 
                print('у книги нет авторов')
            else: 
                print('авторы этой книги:')
                for author in book_authors:
                    print(author)
            print()


    except sq.Error as e:
        print(f"An error occurred: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    select_test()