import ttkbootstrap as ttk
from ttkbootstrap.dialogs import Messagebox
from ttkbootstrap.constants import *

from database import insert_author

def open_add_author_window(database_conn):
    add_author_win = ttk.Toplevel(title="Добавить автора", size=(400, 300))
    add_author_win.grab_set()  # Делает окно модальным

    # Фрейм с отступами
    form_frame = ttk.Frame(add_author_win, padding=20)
    form_frame.pack(fill=BOTH, expand=True)

    # Поля ввода
    ttk.Label(form_frame, text="Фамилия:").pack(anchor=W, pady=(0, 5))
    last_name_entry = ttk.Entry(form_frame)
    last_name_entry.pack(fill=X, pady=(0, 10))

    ttk.Label(form_frame, text="Имя:").pack(anchor=W, pady=(0, 5))
    first_name_entry = ttk.Entry(form_frame)
    first_name_entry.pack(fill=X, pady=(0, 10))

    ttk.Label(form_frame, text="Отчество:").pack(anchor=W, pady=(0, 5))
    middle_name_entry = ttk.Entry(form_frame)
    middle_name_entry.pack(fill=X, pady=(0, 10))

    # Кнопки
    button_frame = ttk.Frame(form_frame)
    button_frame.pack(fill=X, pady=10)

    def save_author():
        last_name = last_name_entry.get().strip()
        first_name = first_name_entry.get().strip()
        middle_name = middle_name_entry.get().strip()

        if not last_name or not first_name:
            Messagebox.show_error(
                title="Ошибка",
                message="Поля 'Фамилия' и 'Имя' обязательны для заполнения."
            )
            add_author_win.grab_set()
        else:
            insert_author(database_conn, first_name=first_name, middle_name=middle_name, last_name=last_name)
            add_author_win.destroy()

    save_button = ttk.Button(button_frame, text="Сохранить", command=save_author)
    save_button.pack(side=LEFT, expand=True, fill=X, padx=(0, 5))

    cancel_button = ttk.Button(button_frame, text="Отмена", command=add_author_win.destroy)
    cancel_button.pack(side=LEFT, expand=True, fill=X, padx=(5, 0))