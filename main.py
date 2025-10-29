import ttkbootstrap as ttk

from ttkbootstrap.constants import *

from database import get_connection, select_all_books, select_authors_by_book, create_tables

from add_author import open_add_author_window
from add_book import open_add_book_window


def create_gui(database_conn):

    # Создание главного окна
    app = ttk.Window(title="Электронная библиотека", themename="flatly", size=(800, 600))

    # Верхняя панель с кнопками и поиском
    top_frame = ttk.Frame(app, padding=10)
    top_frame.pack(fill=X)

    search_entry = ttk.Entry(top_frame, width=30)
    search_entry.pack(side=LEFT, padx=(0, 10))

    search_button = ttk.Button(top_frame, text="Поиск")
    search_button.pack(side=LEFT, padx=5)

    clear_search_button = ttk.Button(top_frame, text="Очистить")
    clear_search_button.pack(side=LEFT, padx=5)

    add_book_button = ttk.Button(top_frame, text="Добавить книгу")
    add_book_button.pack(side=LEFT, padx=5)

    add_author_button = ttk.Button(top_frame, text="Добавить автора", command=lambda: open_add_author_window(database_conn))
    add_author_button.pack(side=LEFT, padx=5)

    # Таблица для списка книг
    tree_frame = ttk.Frame(app, padding=10)
    tree_frame.pack(fill=BOTH, expand=True)

    columns = ("Название", "Авторы", "Год издания", "Количество страниц")
    tree = ttk.Treeview(tree_frame, columns=columns, show="headings", bootstyle="primary")
    
    selected_book_title = ttk.StringVar()
    selected_book_authors = ttk.StringVar()
    selected_book_description = ttk.StringVar()

    tree.heading("Название", text="Название", anchor=W)
    tree.heading("Авторы", text="Авторы", anchor=W)
    tree.heading("Год издания", text="Год издания")
    tree.heading("Количество страниц", text="Количество страниц")
    
    tree.column("Название", width=250, anchor=W)
    tree.column("Авторы", width=200, anchor=W)
    tree.column("Год издания", width=100, anchor=CENTER)
    tree.column("Количество страниц", width=150, anchor=CENTER)

    tree.pack(fill=BOTH, expand=True)

    # Настройка цветов строк
    tree.tag_configure('oddrow', background="#f8f9fa")
    tree.tag_configure('evenrow', background="#e9ecef")

    # Функция для обновления списка книг
    def refresh_books(filter_text=""):
        # Очищаем все записи в таблице
        for item in tree.get_children():
            tree.delete(item)

        # Загружаем книги
        books = select_all_books(database_conn)

        for index, book in enumerate(books):
            book_id, title, publication_year, pages_number = book

            # Находим авторов книги
            authors = select_authors_by_book(database_conn, book_id)
            authors_names = ", ".join(f"{author[3]} {author[1]} {author[2]}" for author in authors) if authors else "Неизвестен"

            # Применяем фильтр поиска
            if filter_text:
                combined_text = f"{title} {authors_names} {publication_year}".lower()
                if filter_text.lower() not in combined_text:
                    continue  # Пропускаем книги, которые не подходят

            # Добавляем запись в таблицу
            tree.insert(
                "",
                END,
                values=(title, authors_names, publication_year, pages_number),
                tags=('oddrow' if index % 2 == 0 else 'evenrow',)
            )

    refresh_books()
    
    def search_books():
        query = search_entry.get().strip()
        refresh_books(filter_text=query)

    def on_tree_select(event):
        selected_item = tree.focus()  # Получаем ID выбранного элемента
        if not selected_item:
            return

        item_values = tree.item(selected_item, "values")

        if item_values:
            title = item_values[0]
            authors = item_values[1]
            year = item_values[2]
            pages = item_values[3]

            selected_book_title.set(f"Название: {title}")
            selected_book_authors.set(f"Авторы: {authors}")
            selected_book_description.set(f"Год издания: {year}, Страниц: {pages}")

    def clear_search():
        search_entry.delete(0, END)
        refresh_books()

    # Теперь уже кнопка Добавить книгу с refresh_books
    add_book_button.config(command=lambda: open_add_book_window(database_conn, refresh_books))

    # Привязываем функцию поиска к кнопке
    search_button.config(command=search_books)

    clear_search_button.config(command=clear_search)

    tree.bind("<<TreeviewSelect>>", on_tree_select) 

    # Блок деталей выбранной книги
    details_frame = ttk.LabelFrame(app, text="Детали книги", padding=10)
    details_frame.pack(fill=X, padx=10, pady=10)

    book_title_label = ttk.Label(details_frame, textvariable=selected_book_title)
    book_title_label.pack(anchor=W)

    book_authors_label = ttk.Label(details_frame, textvariable=selected_book_authors)
    book_authors_label.pack(anchor=W)

    book_description_label = ttk.Label(details_frame, textvariable=selected_book_description)
    book_description_label.pack(anchor=W)

    # Запуск приложения
    app.mainloop()
    

if __name__ == "__main__":
    create_tables()
    database_conn = get_connection()
    create_gui(database_conn)
    database_conn.close()