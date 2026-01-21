import tkinter as tk
from tkinter import messagebox, simpledialog
from library.library import Library
from library.book import PhysicalBook, EBook
from library.member import Member

class LibraryGUI:
    def __init__(self, root):
        self.lib = Library()
        self.lib.load_from_file("data.json")
        
        self.root = root
        self.root.title("Smart Library Management System")
        self.root.geometry("500x400")
        self.root.configure(bg="#f0f0f0")

        # Header
        tk.Label(root, text="Smart Library Dashboard", font=("Arial", 18, "bold"), bg="#34495e", fg="white").pack(fill=tk.X, pady=10)

        # Buttons Frame
        btn_frame = tk.Frame(root, bg="#f0f0f0")
        btn_frame.pack(pady=20)

        # Buttons
        tk.Button(btn_frame, text="Add Physical Book", width=20, command=self.add_p_book).grid(row=0, column=0, padx=10, pady=5)
        tk.Button(btn_frame, text="Add EBook", width=20, command=self.add_e_book).grid(row=0, column=1, padx=10, pady=5)
        tk.Button(btn_frame, text="Add Member", width=20, command=self.add_member).grid(row=1, column=0, padx=10, pady=5)
        tk.Button(btn_frame, text="Borrow Book", width=20, command=self.borrow_book, bg="#3498db", fg="white").grid(row=1, column=1, padx=10, pady=5)
        tk.Button(btn_frame, text="Return Book", width=20, command=self.return_book, bg="#2ecc71", fg="white").grid(row=2, column=0, padx=10, pady=5)
        tk.Button(btn_frame, text="Show All Data", width=20, command=self.show_data).grid(row=2, column=1, padx=10, pady=5)

        # Exit & Save
        tk.Button(root, text="Save & Exit", command=self.on_exit, bg="#e74c3c", fg="white").pack(side=tk.BOTTOM, fill=tk.X)

    def add_p_book(self):
        bid = simpledialog.askstring("Input", "Book ID:")
        title = simpledialog.askstring("Input", "Title:")
        author = simpledialog.askstring("Input", "Author:")
        copies = simpledialog.askinteger("Input", "Copies:")
        if bid and title:
            self.lib.add_book(PhysicalBook(bid, title, author, copies))
            messagebox.showinfo("Success", "Physical Book Added!")

    def add_e_book(self):
        bid = simpledialog.askstring("Input", "Book ID:")
        title = simpledialog.askstring("Input", "Title:")
        author = simpledialog.askstring("Input", "Author:")
        size = simpledialog.askfloat("Input", "File Size (MB):")
        if bid and title:
            self.lib.add_book(EBook(bid, title, author, size))
            messagebox.showinfo("Success", "E-Book Added!")

    def add_member(self):
        mid = simpledialog.askstring("Input", "Member ID:")
        name = simpledialog.askstring("Input", "Name:")
        if mid and name:
            self.lib.add_member(Member(mid, name))
            messagebox.showinfo("Success", "Member Added!")

    def borrow_book(self):
        mid = simpledialog.askstring("Input", "Member ID:")
        bid = simpledialog.askstring("Input", "Book ID:")
        result = self.lib.borrow_book(mid, bid)
        messagebox.showinfo("Result", result)

    def return_book(self):
        mid = simpledialog.askstring("Input", "Member ID:")
        bid = simpledialog.askstring("Input", "Book ID:")
        if self.lib.return_book(mid, bid):
            messagebox.showinfo("Success", "Book Returned!")
        else:
            messagebox.showerror("Error", "Return failed.")

    def show_data(self):
        books = "\n".join([str(b) for b in self.lib._books.values()])
        members = "\n".join([str(m) for m in self.lib._members.values()])
        messagebox.showinfo("Library Data", f"BOOKS:\n{books}\n\nMEMBERS:\n{members}")

    def on_exit(self):
        self.lib.save_to_file("data.json")
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryGUI(root)
    root.mainloop()