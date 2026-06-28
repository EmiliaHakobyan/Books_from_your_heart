import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from my_sql_connection import db
from books_window import open_books_window


def open_register_window():
    register = tk.Tk()
    register.title("♥Create your personal account♥")
    register.geometry("800x500")  # ✅ Մեծացված չափեր
    register.resizable(False, False)

    # ✅ Ֆոնային նկար
    bd_path = r"C:\Users\marin\OneDrive\Рабочий стол\Emilia\Emilia_Hakobyan\Emilia-2025-new-project\photo-1529539795054-3c162aab037a.jpg"
    bd_image = Image.open(bd_path).resize((800, 500))  # ✅ Նկարի չափերը մեծացված
    bd_photo = ImageTk.PhotoImage(bd_image)
    bd_label = tk.Label(register, image=bd_photo)
    bd_label.place(x=0, y=0, relwidth=1, relheight=1)
    register.bd_photo = bd_photo

    # ✅ Վերնագիր
    title_label = tk.Label(
        register,
        text="✨ Create Your Account ✨",
        font=("Arial", 28, "bold"),
        fg="#ffffff",
        bg="#333333",
        padx=20,
        pady=8
    )
    title_label.place(x=400, y=30, anchor="center")

    # ✅ Ոգեշնչող արտահայտություն
    inspiration_label = tk.Label(
        register,
        text='"Today a reader, tomorrow a leader."',
        font=("Georgia", 12, "italic"),
        fg="#a103fc",
        bg=None,
        padx=10,
        pady=5
    )
    inspiration_label.place(x=400, y=80, anchor="center")

    # ✅ Մուտքագրման դաշտեր
    label_bg = "#f0f0f0"

    tk.Label(register, text="First Name:", font=("Arial", 12, "bold"), bg=label_bg).place(x=330, y=130)
    entry_name = tk.Entry(register, font=("Arial", 11), width=25)
    entry_name.place(x=330, y=155)

    tk.Label(register, text="Last Name:", font=("Arial", 12, "bold"), bg=label_bg).place(x=330, y=195)
    entry_surname = tk.Entry(register, font=("Arial", 11), width=25)
    entry_surname.place(x=330, y=220)

    tk.Label(register, text="Password:", font=("Arial", 12, "bold"), bg=label_bg).place(x=330, y=260)
    entry_password = tk.Entry(register, show="*", font=("Arial", 11), width=25)
    entry_password.place(x=330, y=285)

    tk.Label(register, text="Email:", font=("Arial", 12, "bold"), bg=label_bg).place(x=330, y=325)
    entry_mail = tk.Entry(register, font=("Arial", 11), width=25)
    entry_mail.place(x=330, y=350)

    def check_register():
        name = entry_name.get().strip()
        surname = entry_surname.get().strip()
        password = entry_password.get().strip()
        mail = entry_mail.get().strip()

        if not name or not surname or not password or not mail:
            messagebox.showwarning("Error", "Please fill in all fields!")
            return

        try:
            cursor = db.cursor()
            cursor.execute(
                "INSERT INTO users (First_name, Last_name, Password, Email) VALUES (%s, %s, %s, %s)",
                (name, surname, password, mail)
            )
            db.commit()
            user_id = cursor.lastrowid
            cursor.close()
            messagebox.showinfo("Success", "Registration successful! 🎉")
            register.destroy()
            open_books_window(user_id)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")

    # ✅ Register կոճակ
    tk.Button(
        register,
        text="📝 Register",
        command=check_register,
        bg="#ffffff",
        fg="black",
        font=("Arial", 13, "bold"),
        relief="raised",
        bd=4
    ).place(x=325, y=410, width=150, height=45)

    register.mainloop()