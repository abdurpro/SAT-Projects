from library import Library
from person import Student, Librarian
from book import Book


# ===========================
# Create Library Object
# ===========================

library = Library()


# Load Existing Data

library.load_books()
library.load_students()



# ===========================
# Add Default Data (First Run)
# ===========================

if not library.students:

    student1 = Student(
        101,
        "Ali",
        "ali@gmail.com"
    )

    student2 = Student(
        102,
        "Sara",
        "sara@gmail.com"
    )


    library.register_student(student1)
    library.register_student(student2)



if not library.books:


    book1 = Book(
        "1001",
        "Python Programming",
        "Ali Khan",
        "Programming",
        5
    )


    book2 = Book(
        "1002",
        "Data Science",
        "Ahmed Raza",
        "Technology",
        3
    )


    book3 = Book(
        "1003",
        "SQL Basics",
        "John Smith",
        "Database",
        4
    )


    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)



# Librarian

librarian = Librarian(
    1,
    "Ahmed",
    "ahmed@gmail.com"
)



# ===========================
# Main Menu
# ===========================

while True:


    print("\n========== SMART LIBRARY SYSTEM ==========")

    print("1. Login as Student")
    print("2. Login as Librarian")
    print("3. Exit")


    choice = input(
        "Enter choice: "
    )



    # ===========================
    # Student Menu
    # ===========================

    if choice == "1":


        while True:


            print("\n========== STUDENT MENU ==========")

            print("1. Search Book")
            print("2. Borrow Book")
            print("3. Return Book")
            print("4. View Borrowed Books & Fine")
            print("5. Logout")


            student_choice = input(
                "Enter choice: "
            )



            if student_choice == "1":

                keyword = input(
                    "Enter book title or author: "
                )

                library.search_book(keyword)



            elif student_choice == "2":

                try:

                    student_id = int(
                        input("Enter Student ID: ")
                    )

                    isbn = input(
                        "Enter Book ISBN: "
                    )


                    library.borrow_book(
                        student_id,
                        isbn
                    )


                except ValueError:

                    print(
                        "Invalid Student ID"
                    )



            elif student_choice == "3":


                try:

                    student_id = int(
                        input("Enter Student ID: ")
                    )


                    isbn = input(
                        "Enter Book ISBN: "
                    )


                    library.return_book(
                        student_id,
                        isbn
                    )


                except ValueError:

                    print(
                        "Invalid Student ID"
                    )



            elif student_choice == "4":


                student_id = int(
                    input("Enter Student ID: ")
                )


                if student_id in library.students:

                    library.students[
                        student_id
                    ].view_borrowed_books()


                else:

                    print(
                        "Student not found"
                    )



            elif student_choice == "5":

                print(
                    "Student Logout"
                )

                break



            else:

                print(
                    "Invalid Choice"
                )




    # ===========================
    # Librarian Menu
    # ===========================

    elif choice == "2":



        while True:


            print("\n========== LIBRARIAN MENU ==========")

            print("1. Add New Book")
            print("2. Remove Book")
            print("3. View All Books")
            print("4. View All Students")
            print("5. View Genres")
            print("6. Sort Books")
            print("7. View Overdue Books")
            print("8. Search Book")
            print("9. Logout")



            librarian_choice = input(
                "Enter choice: "
            )



            if librarian_choice == "1":


                try:


                    isbn = input(
                        "ISBN: "
                    )

                    title = input(
                        "Title: "
                    )

                    author = input(
                        "Author: "
                    )

                    genre = input(
                        "Genre: "
                    )

                    copies = int(
                        input("Copies: ")
                    )



                    book = Book(
                        isbn,
                        title,
                        author,
                        genre,
                        copies
                    )


                    library.add_book(book)



                except ValueError:

                    print(
                        "Invalid Copies"
                    )



            elif librarian_choice == "2":


                isbn = input(
                    "Enter ISBN to remove: "
                )

                library.remove_book(isbn)



            elif librarian_choice == "3":

                library.view_all_books()



            elif librarian_choice == "4":

                library.view_all_students()



            elif librarian_choice == "5":

                library.view_genres()



            elif librarian_choice == "6":

                library.sort_books()



            elif librarian_choice == "7":

                library.view_overdue_books()



            elif librarian_choice == "8":

                keyword = input(
                    "Enter title or author: "
                )

                library.search_book(keyword)



            elif librarian_choice == "9":

                print(
                    "Librarian Logout"
                )

                break



            else:

                print(
                    "Invalid Choice"
                )




    # ===========================
    # Exit Program
    # ===========================

    elif choice == "3":


        library.save_books()

        library.save_students()


        print(
            "\nData Saved Successfully"
        )


        print(
            "Thank you for using Smart Library System"
        )


        break



    else:

        print(
            "Invalid Choice"
        )