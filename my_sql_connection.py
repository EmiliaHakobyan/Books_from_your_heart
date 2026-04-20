from logging import basicConfig
import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1111",  # Ձեր գաղտնաբառը
    database="books_from_your_heart"
)