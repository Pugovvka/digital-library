import ttkbootstrap as ttk
from ttkbootstrap.dialogs import Messagebox
from ttkbootstrap.constants import *
import tkinter as tk

from database import insert_book, insert_author_book, select_all_authors

def open_add_book_window(database_conn, refresh_books_callback):
    add_book_win = ttk.Toplevel(title="Добавить книгу", size=(500, 500))
    add_book_win.grab_set()  # Модальное окно

    form_frame = ttk.Frame(add_book_win, padding=20)
    form_frame.pack(fill=BOTH, expand=True)

    # Поля ввода
    ttk.Label(form_frame, text="Название книги:").pack(anchor=W, pady=(0, 5))
    title_entry = ttk.Entry(form_frame)
    title_entry.pack(fill=X, pady=(0, 10))

    ttk.Label(form_frame, text="Год издания:").pack(anchor=W, pady=(0, 5))
    year_entry = ttk.Entry(form_frame)
    year_entry.pack(fill=X, pady=(0, 10))

    ttk.Label(form_frame, text="Количество страниц:").pack(anchor=W, pady=(0, 5))
    pages_entry = ttk.Entry(form_frame)
    pages_entry.pack(fill=X, pady=(0, 10))

    ttk.Label(form_frame, text="Выберите авторов:").pack(anchor=W, pady=(10, 5))

    # Список авторов с множественным выбором
    authors_listbox = tk.Listbox(form_frame, selectmode=MULTIPLE, height=10)
    authors_listbox.pack(fill=BOTH, expand=True, pady=(0, 10))

    # Загружаем авторов из базы
    authors = select_all_authors(database_conn)
    authors_dict = {}  # Сопоставление индекса и ID автора

    for idx, author in enumerate(authors):
        author_id, first_name, middle_name, last_name = author
        author_name = f"{last_name} {first_name} {middle_name}"
        authors_listbox.insert(END, author_name)
        authors_dict[idx] = author_id

    # Кнопки
    button_frame = ttk.Frame(form_frame)
    button_frame.pack(fill=X, pady=10)

    def save_book():
        title = title_entry.get().strip()
        year = year_entry.get().strip()
        pages = pages_entry.get().strip()
        selected_indices = authors_listbox.curselection()

        if not title or not year or not pages:
            Messagebox.show_error(
                title="Ошибка",
                message="Пожалуйста, заполните все поля."
            )
            add_book_win.grab_set()
            return

        if not selected_indices:
            Messagebox.show_error(
                title="Ошибка",
                message="Пожалуйста, выберите хотя бы одного автора."
            )
            add_book_win.grab_set()
            return

        try:
            pages = int(pages)
        except ValueError:
            Messagebox.show_error(
                title="Ошибка",
                message="Количество страниц должно быть числом."
            )
            add_book_win.grab_set()
            return

        # Сохраняем книгу
        created_book = insert_book(database_conn, title, year, pages)

        # Сохраняем связи авторов и книги
        book_id = created_book[0]
        for idx in selected_indices:
            author_id = authors_dict[idx]
            insert_author_book(database_conn, author_id, book_id)

        Messagebox.show_info(
            title="Успех",
            message="Книга успешно добавлена!"
        )

        # обновляем список книг в главном окне
        refresh_books_callback()

        # Закрываем окно добавления книги
        add_book_win.destroy()

    save_button = ttk.Button(button_frame, text="Сохранить", command=save_book)
    save_button.pack(side=LEFT, expand=True, fill=X, padx=(0, 5))

    cancel_button = ttk.Button(button_frame, text="Отмена", command=add_book_win.destroy)
    cancel_button.pack(side=LEFT, expand=True, fill=X, padx=(5, 0))