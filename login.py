import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from pathlib import Path
from my_sql_connection import db
from books_window import open_books_window


def open_login_window():
    login = tk.Tk()
    login.title("♥ Log In ♥")
    login.geometry("500x300")
    login.resizable(False, False)

    # -----------------------------
    # Ֆոնային նկարը - սա Path օբյեկտ է
    # -----------------------------
    # ✅ Ճիշտ տարբերակը՝ Path() ֆունկցիայի մեջ դնել նկարի ճանապարհը
    image_path = Path(
        r"C:\Users\marin\OneDrive\Рабочий стол\Emilia\Emilia_Hakobyan\Emilia-2025-new-project\photo-103753848.jpg")

    # Եթե նկարը jpg չէ, կարող է png լինի, փորձեք սա.
    # image_path = Path(r"C:\Users\marin\OneDrive\Рабочий стол\Emilia\Emilia_Hakobyan\Emilia-2025-new-project\photo-103753848.png")

    # Ստուգում, որ ֆայլը գոյություն ունի
    if not image_path.exists():
        messagebox.showerror("Error",
                             f"Image not found:\n{image_path}\nPlease check if the file exists and has the correct extension (.jpg or .png)")
        return

    bg_image = Image.open(image_path)
    bg_image = bg_image.resize((500, 300))
    bg_photo = ImageTk.PhotoImage(bg_image)

    bg_label = tk.Label(login, image=bg_photo)
    bg_label.image = bg_photo
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    # -----------------------------
    # Մուտքագրման դաշտեր
    # -----------------------------
    # Ֆոնի համար օգտագործեք գույն, որը համապատասխանում է ձեր նկարին
    label_bg = "#f0f0f0"  # կամ փոխեք ըստ ձեր նկարի ֆոնի գույնի

    tk.Label(login, text="First Name:", font=("Arial", 10, "bold"), bg=label_bg).place(x=180, y=50)
    entry_name = tk.Entry(login)
    entry_name.place(x=180, y=70)

    tk.Label(login, text="Last Name:", font=("Arial", 10, "bold"), bg=label_bg).place(x=180, y=100)
    entry_surname = tk.Entry(login)
    entry_surname.place(x=180, y=120)

    tk.Label(login, text="Password:", font=("Arial", 10, "bold"), bg=label_bg).place(x=180, y=150)
    entry_password = tk.Entry(login, show="*")
    entry_password.place(x=180, y=170)

    # -----------------------------
    # Log in-ի ստուգման ֆունկցիա
    # -----------------------------
    def check_login():
        name = entry_name.get().strip()
        surname = entry_surname.get().strip()
        password = entry_password.get().strip()

        if not name or not surname or not password:
            messagebox.showwarning("Warning", "Please fill in all fields!")
            return

        try:
            cursor = db.cursor(dictionary=True)
            cursor.execute(
                "SELECT id FROM users WHERE First_name=%s AND Last_name=%s AND Password=%s",
                (name, surname, password)
            )
            user = cursor.fetchone()
            cursor.close()

            if user:
                messagebox.showinfo("Success", f"Welcome back, {name} {surname}!")
                login.destroy()  # Փակում ենք login պատուհանը
                open_books_window(user["id"])  # Բացում ենք գրքերի պատուհանը
            else:
                messagebox.showerror("Error", "Invalid credentials! Please try again.")
        except Exception as e:
            messagebox.showerror("Database Error", f"Error connecting to database: {e}")

    # -----------------------------
    # Log In կոճակ
    # -----------------------------
    tk.Button(
        login,
        text="Log in",
        command=check_login,
        bg="#ffffff",
        fg="black",
        font=("Arial", 11, "bold")
    ).place(x=210, y=240, width=80, height=30)

    login.mainloop()