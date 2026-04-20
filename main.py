import tkinter as tk
from PIL import Image, ImageTk
from register import open_register_window
from login import open_login_window
from pathlib import Path
from tkinter import messagebox

def open_primary_window():
    main = tk.Tk()
    main.title("♥Books App♥")
    main.geometry("500x250")
    main.resizable(False, False)

    # ✅ Ֆոնային նկարը
    image_path = Path(r"C:\Users\marin\OneDrive\Рабочий стол\Emilia\Emilia_Hakobyan\Emilia-2025-new-project\photo-1432821596592-e2c18b78144f.jpg")

    if not image_path.exists():
        messagebox.showerror("Error", f"Image not found:\n{image_path}")
        return

    bg_image = Image.open(image_path)
    bg_image = bg_image.resize((500, 250))
    bg_photo = ImageTk.PhotoImage(bg_image)

    bg_label = tk.Label(main, image=bg_photo)
    bg_label.image = bg_photo
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    def go_register():
        main.destroy()
        open_register_window()

    def go_login():
        main.destroy()
        open_login_window()

    tk.Button(main, text="Log in", command=go_login,
              bg="#ffffff", fg="black", font=("Arial", 11, "bold")).place(x=180, y=100, width=120, height=30)

    tk.Button(main, text="Register", command=go_register,
              bg="#ffffff", fg="black", font=("Arial", 11, "bold")).place(x=180, y=150, width=120, height=30)

    main.mainloop()

# ✅ ՍԱ ՇԱՏ ԿԱՐԵՎՈՐ Է - սա է որոշում թե ինչ կբացվի առաջինը
if __name__ == "__main__":
    open_primary_window()  # Բացում է գլխավոր պատուհանը երկու կոճակներով