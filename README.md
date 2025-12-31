

# Digital Library System

A Digital Library System that allows users to borrow and return books, and allows the admin to manage books and track borrow records. Built using Python, SQLite, and Streamlit.

## Features

### 1. **User Login System**

* **Admin** and **User** roles.
* Admin can add books to the library.
* Users can borrow and return books.

### 2. **Dashboard**

* Overview of total books, available books, and borrowed books.

### 3. **Add Book (Admin Only)**

* Admin can add new books with book details (Book ID, Title, Author, Copies).

### 4. **Borrow Book**

* Users can borrow books if available.
* Users will see a message for successful borrow or if no copies are available.

### 5. **Return Book**

* Users can return borrowed books to the library.

### 6. **View Books**

* Displays a list of all books in the library with their details (ID, Title, Author, Total Copies, Available Copies).

### 7. **Records**

* Shows a record of all borrowed books (Book ID, User, Date).

### 8. **Logout**

* Logout option for users.

---

## Setup Instructions

### Prerequisites

1. **Python 3.x** - Make sure you have Python 3 installed.
2. **SQLite** - SQLite is used to store the library data.
3. **Streamlit** - Streamlit is used to create the web interface.

### Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/yourusername/digital-library.git
   cd digital-library
   ```

2. **Install the required libraries:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**

   ```bash
   streamlit run app.py
   ```

### Database Setup

* The database is automatically created as **`library.db`** when you run the application for the first time.
* It includes tables for `users`, `books`, and `borrow` records.

---

## File Structure

```bash
digital-library/
│
├── app.py                # Main Streamlit app file
├── library_db.py         # Contains SQLite database handling functions
├── requirements.txt      # List of dependencies (Streamlit, SQLite3, pandas)
└── README.md             # This file
```

---

## Usage

1. **Login**: Use the following credentials:

   * Admin:
     Username: `admin`
     Password: `admin123`
   * User:
     Username: `user`
     Password: `user123`

2. **Dashboard**: View a summary of the total, available, and borrowed books.

3. **Add Book**: Only accessible by admins to add new books to the library.

4. **Borrow Book**: Users can borrow books if there are available copies.

5. **Return Book**: Users can return borrowed books.

6. **View Books**: View all books in the library with their details.

7. **Records**: View records of borrowed books and their users.

8. **Logout**: End your session securely.

---

## License

This project is open source and available under the [MIT License](LICENSE).

---

### Notes:

* Ensure that you have SQLite installed on your machine for database operations.
* If any issues arise during setup, check the `requirements.txt` for the exact versions of libraries needed.


