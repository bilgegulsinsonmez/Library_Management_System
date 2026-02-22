
import os
import time
from colorama import init, Fore
from db_utils import search_books, borrow_book, return_book, list_overdue_books
from review_utils import add_review

init(autoreset=True)

def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

def pause():
    input(Fore.LIGHTBLACK_EX + "\nPress Enter to continue...")

def welcome_screen():
    clear()
    print(Fore.CYAN + """

    ███████╗██╗     ██╗██████╗ ███████╗██████╗ 
    ██╔════╝██║     ██║██╔══██╗██╔════╝██╔══██╗
    █████╗  ██║     ██║██████╔╝█████╗  ██████╔╝
    ██╔══╝  ██║     ██║██╔═══╝ ██╔══╝  ██╔═══╝ 
    ██║     ███████╗██║██║     ███████╗██║     
    ╚═╝     ╚══════╝╚═╝╚═╝     ╚══════╝╚═╝     
    """)
    print(Fore.YELLOW + "Welcome to the Library Management System\n")
    student = input(Fore.LIGHTBLUE_EX + "Please enter your name or student ID: ")
    return student

def main_menu(student_name):
    while True:
        clear()
        print(Fore.GREEN + f"Hello, {student_name}! What would you like to do?")
        print(Fore.MAGENTA + """
        1. 📚 Search for a book
        2. 👜 Borrow a book
        3. 🔁 Return a book
        4. ⏰ List overdue books
        5. 💬 Leave a review
        0. ❌ Exit
        """)
        choice = input(Fore.LIGHTBLUE_EX + "Select an option: ")

        if choice == '1':
            search_books()
            pause()
        elif choice == '2':
            borrow_book()
            pause()
        elif choice == '3':
            return_book()
            pause()
        elif choice == '4':
            list_overdue_books()
            pause()
        elif choice == '5':
            book_id = int(input("Enter Book ID: "))
            student_id = int(input("Enter Student ID: "))
            review_text = input("Enter review text: ")
            rating = int(input("Enter rating (1–5): "))
            add_review(book_id, student_id, review_text, rating)
            pause()
        elif choice == '0':
            print(Fore.YELLOW + "Goodbye! 👋")
            break
        else:
            print(Fore.RED + "Invalid option, try again.")
            pause()

if __name__ == "__main__":
    user = welcome_screen()
    main_menu(user)
