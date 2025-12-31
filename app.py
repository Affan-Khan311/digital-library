import streamlit as st
import pandas as pd
from library_db import LibraryDB, Book

# Initialize database
db = LibraryDB()

# ---------- PAGE CONFIG ----------
st.set_page_config("Digital Library", "📚", layout="wide")

# ---------- LOGIN ----------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🔐 Library Login")
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")

    if st.button("Login"):
        user = db.get_user(u)
        if user and user.password == p:
            st.session_state.logged_in = True
            st.session_state.user = u
            st.session_state.role = user.role
            st.rerun()
        else:
            st.error("Invalid login ❌")
    st.stop()

# ---------- SIDEBAR ----------
st.sidebar.success(f"Logged in as {st.session_state.user}")
menu = st.sidebar.radio(
    "Menu",
    ["🏠 Dashboard", "➕ Add Book", "📖 Borrow", "↩️ Return", "📋 View Books", "🧾 Records", "🚪 Logout"]
)

# ---------- DASHBOARD ----------
st.title("📚 Digital Library System")
if menu == "🏠 Dashboard":
    books = db.get_books()
    total_books = len(books)
    available = sum([b.available for b in books])
    db.c.execute("SELECT COUNT(*) FROM borrow")
    borrowed = db.c.fetchone()[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("📘 Total Books", total_books)
    col2.metric("📗 Available", available)
    col3.metric("📕 Borrowed", borrowed)

# ---------- ADD BOOK ----------
elif menu == "➕ Add Book":
    if st.session_state.role != "admin":
        st.error("Only admin can add books")
    else:
        bid = st.text_input("Book ID")
        title = st.text_input("Title")
        author = st.text_input("Author")
        copies = st.number_input("Copies", min_value=1)
        if st.button("Add"):
            book = Book(bid, title, author, copies, copies)
            db.add_book(book)
            st.success("Book added ✅")

# ---------- BORROW ----------
elif menu == "📖 Borrow":
    bid = st.text_input("Book ID")
    if st.button("Borrow"):
        success, msg = db.borrow_book(bid, st.session_state.user)
        if success:
            st.success(msg)
        else:
            st.warning(msg)

# ---------- RETURN ----------
elif menu == "↩️ Return":
    bid = st.text_input("Book ID")
    if st.button("Return"):
        if bid.strip() == "":
            st.warning("Please enter a Book ID to return 📌")
        else:
            db.return_book(bid, st.session_state.user)
            st.success("Book returned ↩️")

# ---------- VIEW BOOKS ----------
elif menu == "📋 View Books":
    books = db.get_books()
    data = [[b.book_id, b.title, b.author, b.total, b.available] for b in books]
    df = pd.DataFrame(data, columns=["Book ID", "Title", "Author", "Total", "Available"])
    st.dataframe(df, use_container_width=True)

# ---------- RECORDS ----------
elif menu == "🧾 Records":
    records = db.get_borrow_records()
    df_records = pd.DataFrame(records, columns=["Book ID", "User", "Date"])
    st.dataframe(df_records, use_container_width=True)

# ---------- LOGOUT ----------
elif menu == "🚪 Logout":
    st.session_state.logged_in = False
    st.rerun()
