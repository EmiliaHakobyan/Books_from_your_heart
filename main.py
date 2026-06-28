import tkinter as tk
from PIL import Image, ImageTk
from register import open_register_window
from login import open_login_window
from pathlib import Path
from tkinter import messagebox

def open_primary_window():
    main = tk.Tk()
    main.title("♥Books App♥")
    main.geometry("800x500")
    main.resizable(False, False)

    # ✅ Ֆոնային նկարը
    image_path = Path(r"C:\Users\marin\OneDrive\Рабочий стол\Emilia\Emilia_Hakobyan\Emilia-2025-new-project\photo-1432821596592-e2c18b78144f.jpg")

    if not image_path.exists():
        messagebox.showerror("Error", f"Image not found:\n{image_path}")
        return

    bg_image = Image.open(image_path)
    bg_image = bg_image.resize((800, 500))
    bg_photo = ImageTk.PhotoImage(bg_image)

    bg_label = tk.Label(main, image=bg_photo)
    bg_label.image = bg_photo
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    # ✅ Վերնագիր մեջտեղում (մեծ չափսերով)
    title_label = tk.Label(
        main,
        text="✨ Books App ✨",
        font=("Arial", 36, "bold"),
        fg="#000000",
        #bg="#333333",
        padx=30,
        pady=10
    )
    title_label.place(x=400, y=50, anchor="center")

    # ✅ Ոգեշնչող արտահայտություն սև գույնով, առանց ֆոնի
    inspiration_label = tk.Label(
        main,
        text='"A room without books is like a body without a soul."\n— Marcus Tullius Cicero',
        font=("Georgia", 14, "italic"),
        fg="#000000",  # ✅ Սև գույն
        #bg=None,       # ✅ Առանց ֆոնի
        padx=20,
        pady=12
    )
    inspiration_label.place(x=400, y=120, anchor="center")

    def go_register():
        main.destroy()
        open_register_window()

    def go_login():
        main.destroy()
        open_login_window()

    tk.Button(main, text="🔑 Log in", command=go_login,
              bg="#ffffff", fg="black", font=("Arial", 13, "bold"),
              relief="raised", bd=4).place(x=325, y=220, width=150, height=45)

    tk.Button(main, text="📝 Register", command=go_register,
              bg="#ffffff", fg="black", font=("Arial", 13, "bold"),
              relief="raised", bd=4).place(x=325, y=290, width=150, height=45)

    main.mainloop()

if __name__ == "__main__":
    open_primary_window()