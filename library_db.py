import sqlite3
from datetime import datetime

class Book:
    def __init__(self, book_id, title, author, total, available):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total = total
        self.available = available

class User:
    def __init__(self, username, password, role):
        self.username = username
        self.password = password
        self.role = role

class LibraryDB:
    def __init__(self, db_path="library.db"):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.c = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.c.execute("""CREATE TABLE IF NOT EXISTS users (
                          username TEXT PRIMARY KEY,
                          password TEXT,
                          role TEXT
                          )""")
        self.c.execute("""CREATE TABLE IF NOT EXISTS books (
                          book_id TEXT PRIMARY KEY,
                          title TEXT,
                          author TEXT,
                          total INTEGER,
                          available INTEGER
                          )""")
        self.c.execute("""CREATE TABLE IF NOT EXISTS borrow (
                          book_id TEXT,
                          user TEXT,
                          date TEXT
                          )""")
        # Default users
        self.c.execute("INSERT OR IGNORE INTO users VALUES ('admin','admin123','admin')")
        self.c.execute("INSERT OR IGNORE INTO users VALUES ('user','user123','user')")
        self.conn.commit()

    # ---------- USERS ----------
    def get_user(self, username):
        self.c.execute("SELECT username, password, role FROM users WHERE username=?", (username,))
        data = self.c.fetchone()
        if data:
            return User(*data)
        return None

    # ---------- BOOKS ----------
    def add_book(self, book):
        self.c.execute("INSERT OR REPLACE INTO books VALUES (?,?,?,?,?)",
                       (book.book_id, book.title, book.author, book.total, book.available))
        self.conn.commit()

    def get_books(self):
        self.c.execute("SELECT * FROM books")
        return [Book(*row) for row in self.c.fetchall()]

    def borrow_book(self, book_id, username):
        self.c.execute("SELECT available FROM books WHERE book_id=?", (book_id,))
        b = self.c.fetchone()
        if not b:
            return False, "Book not found"
        if b[0] <= 0:
            return False, "No copies available"
        self.c.execute("UPDATE books SET available=available-1 WHERE book_id=?", (book_id,))
        self.c.execute("INSERT INTO borrow VALUES (?,?,?)",
                       (book_id, username, datetime.now().strftime("%d-%m-%Y %H:%M")))
        self.conn.commit()
        return True, "Book borrowed successfully"

    def return_book(self, book_id, username):
        self.c.execute("DELETE FROM borrow WHERE book_id=? AND user=?", (book_id, username))
        self.c.execute("UPDATE books SET available=available+1 WHERE book_id=?", (book_id,))
        self.conn.commit()
        return True

    def get_borrow_records(self):
        self.c.execute("SELECT * FROM borrow")
        return self.c.fetchall()
