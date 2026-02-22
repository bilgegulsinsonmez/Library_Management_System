
import mysql.connector
from colorama import Fore

# Bağlantı ayarları (kendi bilgine göre düzenle)
config = {
    "user": "root",
    "password": "",  # Şifre yoksa boş bırak
    "host": "localhost",
    "database": "LibraryDB"
}

def search_books():
    keyword = input("Enter title, author, or genre keyword: ")
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
    query = f"""
        SELECT Book_ID, Title, Author, Genre, Copies_Available
        FROM Books
        WHERE Title LIKE '%{keyword}%' OR Author LIKE '%{keyword}%' OR Genre LIKE '%{keyword}%';
    """
    cursor.execute(query)
    results = cursor.fetchall()
    if results:
        print(Fore.GREEN + "\nSearch Results:")
        for book in results:
            print(f"ID: {book[0]} | Title: {book[1]} | Author: {book[2]} | Genre: {book[3]} | Copies: {book[4]}")
    else:
        print(Fore.RED + "No books found.")
    cursor.close()
    conn.close()

def borrow_book():
    student_id = input("Enter your Student ID: ")
    book_id = input("Enter the Book ID to borrow: ")
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
    try:
        query = """
        INSERT INTO Borrowing (Book_ID, Student_ID, Borrow_Date, Status)
        VALUES (%s, %s, CURDATE(), 'borrowed');
        """
        cursor.execute(query, (book_id, student_id))
        conn.commit()
        print(Fore.GREEN + "Book borrowed successfully!")
    except mysql.connector.Error as err:
        print(Fore.RED + f"Error: {err}")
    cursor.close()
    conn.close()

def return_book():
    borrow_id = input("Enter the Borrow ID to return: ")
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
    try:
        query = """
        UPDATE Borrowing
        SET Return_Date = CURDATE(), Status = 'returned'
        WHERE Borrow_ID = %s;
        """
        cursor.execute(query, (borrow_id,))
        conn.commit()
        print(Fore.GREEN + "Book returned successfully!")
    except mysql.connector.Error as err:
        print(Fore.RED + f"Error: {err}")
    cursor.close()
    conn.close()

def list_overdue_books():
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
    try:
        cursor.callproc('ListOverdueBooks')
        for result in cursor.stored_results():
            overdue_books = result.fetchall()
            if overdue_books:
                print(Fore.YELLOW + "\nOverdue Books:")
                for row in overdue_books:
                    print(f"Borrow_ID: {row[0]} | Book_ID: {row[1]} | Title: {row[2]} | Borrow_Date: {row[4]}")
            else:
                print(Fore.GREEN + "No overdue books found.")
    except mysql.connector.Error as err:
        print(Fore.RED + f"Error: {err}")
    cursor.close()
    conn.close()
