import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from my_sql_connection import db
from books_window import open_books_window

def open_register_window():
    register = tk.Tk() #Toplevel
    register.title("♥Create your personal account♥")
    register.geometry("500x250")
    register.resizable(False, False)

    bd_path = r"C:\Users\marin\OneDrive\Рабочий стол\Emilia\Emilia_Hakobyan\Emilia-2025-new-project\photo-1529539795054-3c162aab037a.jpg"
    bd_image = Image.open(bd_path).resize((500, 250))
    bd_photo = ImageTk.PhotoImage(bd_image)
    bd_label = tk.Label(register, image=bd_photo)
    bd_label.place(x=0, y=0, relwidth=1, relheight=1)
    register.bd_photo = bd_photo

    tk.Label(register, text="First_name:", font=("Arial", 10)).pack(pady=5)
    entry_name = tk.Entry(register)
    entry_name.pack()
    tk.Label(register, text="Last_name:", font=("Arial", 10)).pack(pady=5)
    entry_surname = tk.Entry(register)
    entry_surname.pack()
    tk.Label(register, text="Password:", font=("Arial", 10)).pack(pady=5)
    entry_password = tk.Entry(register, show="*")
    entry_password.pack()
    tk.Label(register, text="Mail:", font=("Arial", 10)).pack(pady=5)
    entry_mail = tk.Entry(register)
    entry_mail.pack()

    def check_register():
        name = entry_name.get().strip()
        surname = entry_surname.get().strip()
        password = entry_password.get().strip()
        mail = entry_mail.get().strip()
        if not name or not surname or not password or not mail:
            messagebox.showwarning("Error", "Please fill in all fields!")
            return

        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO users (First_name, Last_name, Password, Email) VALUES (%s, %s, %s, %s)",
            (name, surname, password, mail)
        )
        db.commit()
        user_id = cursor.lastrowid
        cursor.close()
        messagebox.showinfo("Success", "Registration successful!")
        register.destroy()
        open_books_window(user_id)


    tk.Button(register, text="Register", command=check_register).pack(pady=15)