import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pandas as pd
from my_sql_connection import db

# Բեռնում ենք CSV տվյալները
books_df = pd.read_csv(
    r"C:\Users\marin\OneDrive\Рабочий стол\Emilia\Emilia_Hakobyan\Emilia-2025-new-project\Books.csv",
    encoding='latin1',
    delimiter=',',
    low_memory=False,
    on_bad_lines='skip'
)

print("CSV Columns:", list(books_df.columns))

# Ձեռքով նշանակում ենք սյունակների անունները
books_df.columns = ['ISBN', 'Title', 'Author', 'Year', 'Publisher', 'Thumb', 'Medium', 'Large']

print("New Columns:", list(books_df.columns))


def save_book_to_db(user_id, title, author):
    """Պահպանում է գիրքը տվյալների բազայում"""
    try:
        cursor = db.cursor()

        cursor.execute(
            "SELECT id FROM books WHERE user_id = %s AND title = %s AND author = %s",
            (user_id, title, author)
        )

        if cursor.fetchone() is None:
            cursor.execute(
                "INSERT INTO books (user_id, title, author) VALUES (%s, %s, %s)",
                (user_id, title, author)
            )
            db.commit()
            return True
        return False
    except Exception as e:
        print(f"Database error: {e}")
        return False
    finally:
        cursor.close()


def open_books_window(user_id):
    books_win = tk.Tk()
    books_win.title("♥Books from your heart♥")
    books_win.geometry("800x500")  # ✅ Մեծացված չափեր
    books_win.resizable(False, False)

    # Ֆոնի նկար
    image_path = r"C:\Users\marin\OneDrive\Рабочий стол\Emilia\Emilia_Hakobyan\Emilia-2025-new-project\istockphoto-949118068-612x612.jpg"
    try:
        bg_image = Image.open(image_path).resize((800, 500))  # ✅ Նկարի չափերը մեծացված
        bg_photo = ImageTk.PhotoImage(bg_image)
        bg_label = tk.Label(books_win, image=bg_photo)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        books_win.bg_photo = bg_photo
    except:
        books_win.configure(bg="pink")

    # ✅ Վերնագիր
    title_label = tk.Label(
        books_win,
        text="📚 Find Your Next Adventure 📚",
        font=("Arial", 28, "bold"),
        fg="#ffffff",
        bg="#333333",
        padx=20,
        pady=8
    )
    title_label.place(x=400, y=25, anchor="center")

    # ✅ Ոգեշնչող արտահայտություն
    inspiration_label = tk.Label(
        books_win,
        text='"Books are a uniquely portable magic." — Stephen King',
        font=("Georgia", 12, "italic"),
        fg="#a103fc",
        bg=None,
        padx=10,
        pady=5
    )
    inspiration_label.place(x=400, y=75, anchor="center")

    # ✅ Որոնման դաշտ
    tk.Label(books_win, text="Author Name:", font=("Arial", 12, "bold"), bg="#f0f0f0").place(x=200, y=120)
    entry = tk.Entry(books_win, width=40, font=("Arial", 11))
    entry.place(x=320, y=120)

    # ✅ Տեքստային տարածք՝ գրքերի վերնագրերը ցուցադրելու համար
    output_text = tk.Text(books_win, width=80, height=10, font=("Arial", 11), wrap=tk.WORD)
    output_text.place(x=50, y=200)

    # ✅ Scrollbar
    scrollbar = tk.Scrollbar(books_win, command=output_text.yview)
    scrollbar.place(x=750, y=200, height=160)
    output_text.config(yscrollcommand=scrollbar.set)

    current_books = []  # Ընթացիկ որոնման արդյունքները

    def search_books():
        nonlocal current_books
        author_input = entry.get().strip()

        if not author_input:
            messagebox.showwarning("Warning", "♥Please enter the name of the author♥")
            return

        print(f"Searching for author: {author_input}")

        matching_books = books_df[books_df['Author'].fillna('').str.lower().str.contains(author_input.lower())]

        print(f"Found {len(matching_books)} books")

        output_text.delete(1.0, tk.END)
        current_books = []

        if not matching_books.empty:
            count = 0
            for index, row in matching_books.head(5).iterrows():
                title = str(row['Title']).strip()
                author = str(row['Author']).strip()

                print(f"Book {count + 1}: {title}")

                output_text.insert(tk.END, title + "\n")
                current_books.append((title, author))
                count += 1

            messagebox.showinfo("Success", f"Found {count} books by '{author_input}'!")
        else:
            output_text.insert(tk.END, f"No books found by '{author_input}'")
            messagebox.showinfo("Not Found", f"Sorry, no books found by '{author_input}'. ♥")

    def save_selected_book():
        """Պահպանում է ընտրված գիրքը"""
        try:
            selected_text = output_text.get(tk.SEL_FIRST, tk.SEL_LAST).strip()

            if not selected_text:
                messagebox.showwarning("Warning", "♥Please select a book title first♥")
                return

            selected_book = None
            for title, author in current_books:
                if title == selected_text:
                    selected_book = (title, author)
                    break

            if selected_book:
                title, author = selected_book
                if save_book_to_db(user_id, title, author):
                    messagebox.showinfo("Success", f"✓ '{title}' was saved to your library!")
                else:
                    messagebox.showinfo("Info", "This book is already in your library!")
            else:
                messagebox.showerror("Error", "Could not find the selected book.")

        except:
            messagebox.showwarning("Warning", "♥Please select a book title by dragging the mouse over it♥")

    def show_my_books():
        """Ցույց է տալիս օգտագործողի պահպանած գրքերը"""
        try:
            cursor = db.cursor()
            cursor.execute("SELECT title FROM books WHERE user_id = %s", (user_id,))
            books = cursor.fetchall()
            cursor.close()

            if books:
                book_list = "\n".join([f"• {book[0]}" for book in books])
                messagebox.showinfo("My Library", f"Your saved books:\n\n{book_list}")
            else:
                messagebox.showinfo("My Library", "You haven't saved any books yet. ♥")
        except Exception as e:
            messagebox.showerror("Error", f"Could not load your books: {e}")

    # ✅ Կոճակներ (մեծացված և գեղեցիկ)
    tk.Button(
        books_win,
        text="🔍 Search",
        command=search_books,
        bg="#ff69b4",
        fg="white",
        width=12,
        font=("Arial", 11, "bold"),
        relief="raised",
        bd=3
    ).place(x=250, y=160)

    tk.Button(
        books_win,
        text="💾 Save",
        command=save_selected_book,
        bg="#4caf50",
        fg="white",
        width=12,
        font=("Arial", 11, "bold"),
        relief="raised",
        bd=3
    ).place(x=400, y=160)

    tk.Button(
        books_win,
        text="📚 My Library",
        command=show_my_books,
        bg="#2196f3",
        fg="white",
        width=12,
        font=("Arial", 11, "bold"),
        relief="raised",
        bd=3
    ).place(x=550, y=160)

    books_win.mainloop()