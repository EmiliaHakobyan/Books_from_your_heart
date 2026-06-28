import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from pathlib import Path
from my_sql_connection import db
from books_window import open_books_window


def open_login_window():
    login = tk.Tk()
    login.title("♥ Log In ♥")
    login.geometry("800x500")  # ✅ Մեծացված չափեր
    login.resizable(False, False)

    # -----------------------------
    # Ֆոնային նկարը - սա Path օբյեկտ է
    # -----------------------------
    image_path = Path(
        r"C:\Users\marin\OneDrive\Рабочий стол\Emilia\Emilia_Hakobyan\Emilia-2025-new-project\photo-103753848.jpg")

    if not image_path.exists():
        messagebox.showerror("Error",
                             f"Image not found:\n{image_path}\nPlease check if the file exists and has the correct extension (.jpg or .png)")
        return

    bg_image = Image.open(image_path)
    bg_image = bg_image.resize((800, 500))  # ✅ Նկարի չափերը մեծացված
    bg_photo = ImageTk.PhotoImage(bg_image)

    bg_label = tk.Label(login, image=bg_photo)
    bg_label.image = bg_photo
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    # -----------------------------
    # Մուտքագրման դաշտեր
    # -----------------------------
    label_bg = "#f0f0f0"

    tk.Label(login, text="First Name:", font=("Arial", 12, "bold"), bg=label_bg).place(x=330, y=80)
    entry_name = tk.Entry(login, font=("Arial", 11), width=25)
    entry_name.place(x=330, y=105)

    tk.Label(login, text="Last Name:", font=("Arial", 12, "bold"), bg=label_bg).place(x=330, y=150)
    entry_surname = tk.Entry(login, font=("Arial", 11), width=25)
    entry_surname.place(x=330, y=175)

    tk.Label(login, text="Password:", font=("Arial", 12, "bold"), bg=label_bg).place(x=330, y=220)
    entry_password = tk.Entry(login, show="*", font=("Arial", 11), width=25)
    entry_password.place(x=330, y=245)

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
                login.destroy()
                open_books_window(user["id"])
            else:
                messagebox.showerror("Error", "Invalid credentials! Please try again.")
        except Exception as e:
            messagebox.showerror("Database Error", f"Error connecting to database: {e}")

    # -----------------------------
    # Log In կոճակ
    # -----------------------------
    tk.Button(
        login,
        text="🔑 Log in",
        command=check_login,
        bg="#ffffff",
        fg="black",
        font=("Arial", 13, "bold"),
        relief="raised",
        bd=4
    ).place(x=325, y=320, width=150, height=45)  # ✅ Կոճակը մեծացված

    login.mainloop()