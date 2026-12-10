import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
import json

from logic import add_record, find_records, set_completed
from logic import delete_record, statistics
from storage import load_records, save_records


def refresh_table(items):
    for item in table.get_children():
        table.delete(item)

    for record in sorted(items, key=lambda record: record["id"]):
        if record["completed"]:
            status = "Completed"
        else:
            status = "Not completed"

        table.insert("", "end", values=(
            record["id"],
            record["title"],
            record["category"],
            record["amount"],
            status
        ))


def show_all():
    search_entry.delete(0, tk.END)
    refresh_table(records)


def add_book():
    title = title_entry.get().strip()
    category = category_entry.get().strip()

    if title == "" or category == "":
        messagebox.showerror("Error", "Fields cannot be empty")
        return

    try:
        amount = int(pages_entry.get())

        if amount < 0:
            raise ValueError("Pages cannot be negative")

        add_record(records, title, category, amount)

    except ValueError as error:
        messagebox.showerror("Error", str(error))
        return

    title_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    pages_entry.delete(0, tk.END)

    show_all()


def search_books():
    query = search_entry.get().strip()

    if query == "":
        messagebox.showerror("Error", "Search query cannot be empty")
        return

    selected = find_records(records, query)

    refresh_table(selected)

    if len(selected) == 0:
        messagebox.showinfo("Search", "No matching books")


def get_selected_id():
    selected = table.selection()

    if len(selected) == 0:
        messagebox.showwarning("Warning", "Select a book")
        return None

    values = table.item(selected[0], "values")

    return int(values[0])


def change_status():
    record_id = get_selected_id()

    if record_id is None:
        return

    for record in records:
        if record["id"] == record_id:
            completed = not record["completed"]

            set_completed(records, record_id, completed)
            break

    show_all()


def delete_book():
    record_id = get_selected_id()

    if record_id is None:
        return

    answer = messagebox.askyesno(
        "Delete book",
        "Are you sure you want to delete this book?"
    )

    if answer:
        delete_record(records, record_id)
        show_all()


def show_statistics():
    stats = statistics(records)

    text = f"Total books: {stats['total']}\n"
    text += f"Completed: {stats['completed']}\n"
    text += f"Not completed: {stats['incomplete']}\n"
    text += f"Total pages: {stats['total_amount']}\n"

    text += "\nPages by category:\n"

    categories = stats["categories"]

    for category in sorted(categories):
        text += f"{category}: {categories[category]}\n"

    messagebox.showinfo("Statistics", text)


def save_data():
    try:
        save_records(path, records)

    except (OSError, ValueError) as error:
        messagebox.showerror("Save error", str(error))
        return False

    messagebox.showinfo("Save", "Data saved successfully")

    return True


def close_window():
    answer = messagebox.askyesnocancel(
        "Exit",
        "Save before exit?"
    )

    if answer is None:
        return

    if answer:
        if not save_data():
            return

    root.destroy()


if __name__ == "__main__":
    path = Path(__file__).with_name("data.json")

    root = tk.Tk()
    root.title("Reading List")
    root.geometry("900x500")
    root.minsize(800, 450)

    try:
        records = load_records(path)

    except FileNotFoundError:
        records = []

    except UnicodeDecodeError:
        messagebox.showerror("Error", "Invalid file encoding")
        root.destroy()
        exit()

    except json.JSONDecodeError as error:
        messagebox.showerror("Invalid JSON", str(error))
        root.destroy()
        exit()

    except (ValueError, OSError) as error:
        messagebox.showerror("Error", str(error))
        root.destroy()
        exit()


    ttk.Label(
        root,
        text="Reading List",
        font=("Arial", 20, "bold")
    ).pack(pady=10)


    input_frame = ttk.Frame(root, padding=10)
    input_frame.pack(fill="x")

    ttk.Label(input_frame, text="Title").grid(
        row=0, column=0, sticky="w"
    )

    title_entry = ttk.Entry(input_frame, width=30)
    title_entry.grid(row=1, column=0, padx=5)

    ttk.Label(input_frame, text="Category").grid(
        row=0, column=1, sticky="w"
    )

    category_entry = ttk.Entry(input_frame, width=25)
    category_entry.grid(row=1, column=1, padx=5)

    ttk.Label(input_frame, text="Pages").grid(
        row=0, column=2, sticky="w"
    )

    pages_entry = ttk.Entry(input_frame, width=10)
    pages_entry.grid(row=1, column=2, padx=5)

    ttk.Button(
        input_frame,
        text="Add book",
        command=add_book
    ).grid(row=1, column=3, padx=5)


    search_frame = ttk.Frame(root, padding=10)
    search_frame.pack(fill="x")

    search_entry = ttk.Entry(search_frame, width=40)
    search_entry.pack(side="left", padx=5)

    ttk.Button(
        search_frame,
        text="Search",
        command=search_books
    ).pack(side="left", padx=5)

    ttk.Button(
        search_frame,
        text="Show all",
        command=show_all
    ).pack(side="left", padx=5)

    table_frame = ttk.Frame(root, padding=10)
    table_frame.pack(fill="both", expand=True)

    columns = ("id", "title", "category", "pages", "status")

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        selectmode="browse"
    )

    table.heading("id", text="ID")
    table.heading("title", text="Title")
    table.heading("category", text="Category")
    table.heading("pages", text="Pages")
    table.heading("status", text="Status")

    table.column("id", width=50, anchor="center")
    table.column("title", width=250)
    table.column("category", width=180)
    table.column("pages", width=80, anchor="center")
    table.column("status", width=150)

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    table.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    table.pack(fill="both", expand=True)

    button_frame = ttk.Frame(root, padding=10)
    button_frame.pack(fill="x")

    ttk.Button(
        button_frame,
        text="Change status",
        command=change_status
    ).pack(side="left", padx=5)

    ttk.Button(
        button_frame,
        text="Delete book",
        command=delete_book
    ).pack(side="left", padx=5)

    ttk.Button(
        button_frame,
        text="Statistics",
        command=show_statistics
    ).pack(side="left", padx=5)

    ttk.Button(
        button_frame,
        text="Save",
        command=save_data
    ).pack(side="left", padx=5)

    ttk.Button(
        button_frame,
        text="Exit",
        command=close_window
    ).pack(side="right", padx=5)

    root.protocol("WM_DELETE_WINDOW", close_window)

    refresh_table(records)

    root.mainloop()
