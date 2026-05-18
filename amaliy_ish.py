import tkinter as tk
from tkinter import messagebox

# 1. Kitob klassi (Ma'lumotlar modeli)
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def __str__(self):
        status = "🔴 Band" if self.is_borrowed else "🟢 Mavjud"
        return f"{self.title} ({self.author}) - {status}"

# 2. Asosiy Ilova klassi (Grafik Interface)
class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Kutubxona Boshqaruv Tizimi")
        self.root.geometry("500x550")
        self.root.configure(bg="#f0f0f0")
        
        # Boshlang'ich kitoblar ro'yxati
        self.books = [
            Book("O'tkan kunlar", "Abdulla Qodiriy"),
            Book("Yulduzli tunlar", "Pirimqul Qodirov")
        ]

        # --- UI Elementlari ---
        tk.Label(root, text="📚 KUTUBXONA TIZIMI", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

        # Kitob qo'shish qismi
        input_frame = tk.LabelFrame(root, text="Yangi kitob qo'shish", padx=10, pady=10, bg="#f0f0f0")
        input_frame.pack(padx=20, pady=10, fill="x")

        tk.Label(input_frame, text="Nomi:", bg="#f0f0f0").grid(row=0, column=0, sticky="w")
        self.entry_title = tk.Entry(input_frame, width=30)
        self.entry_title.grid(row=0, column=1, pady=5)

        tk.Label(input_frame, text="Muallifi:", bg="#f0f0f0").grid(row=1, column=0, sticky="w")
        self.entry_author = tk.Entry(input_frame, width=30)
        self.entry_author.grid(row=1, column=1, pady=5)

        tk.Button(input_frame, text="Qo'shish", command=self.add_book, bg="#4CAF50", fg="white").grid(row=2, column=1, pady=10)

        # Kitoblar ro'yxati qismi
        tk.Label(root, text="Kitoblar ro'yxati:", font=("Arial", 10, "bold"), bg="#f0f0f0").pack()
        self.listbox = tk.Listbox(root, width=60, height=12, font=("Courier", 10))
        self.listbox.pack(padx=20, pady=5)
        
        # Tugmalar qismi
        action_frame = tk.Frame(root, bg="#f0f0f0")
        action_frame.pack(pady=10)

        tk.Button(action_frame, text="Tanlangan kitobni olish", command=self.borrow_book, bg="#2196F3", fg="white", padx=10).pack(side=tk.LEFT, padx=5)
        tk.Button(action_frame, text="O'chirish", command=self.delete_book, bg="#f44336", fg="white", padx=10).pack(side=tk.LEFT, padx=5)

        self.update_listbox()

    def update_listbox(self):
        """Ro'yxatni yangilash funksiyasi"""
        self.listbox.delete(0, tk.END)
        for book in self.books:
            self.listbox.insert(tk.END, str(book))

    def add_book(self):
        """Yangi kitob qo'shish"""
        title = self.entry_title.get()
        author = self.entry_author.get()
        if title and author:
            self.books.append(Book(title, author))
            self.update_listbox()
            self.entry_title.delete(0, tk.END)
            self.entry_author.delete(0, tk.END)
        else:
            messagebox.showwarning("Xato", "Iltimos, nomi va muallifini kiriting!")

    def borrow_book(self):
        """Kitobni ijaraga olish"""
        try:
            index = self.listbox.curselection()[0]
            book = self.books[index]
            if not book.is_borrowed:
                book.is_borrowed = True
                self.update_listbox()
                messagebox.showinfo("Muvaffaqiyat", f"'{book.title}' kitobini oldingiz.")
            else:
                messagebox.showwarning("Band", "Bu kitob allaqachon olingan!")
        except IndexError:
            messagebox.showwarning("Xato", "Kitobni tanlang!")

    def delete_book(self):
        """Kitobni ro'yxatdan o'chirish"""
        try:
            index = self.listbox.curselection()[0]
            del self.books[index]
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Xato", "O'chirish uchun kitobni tanlang!")

# Dasturni ishga tushirish
if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()


