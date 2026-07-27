import json
import os
from datetime import datetime, timedelta

from book import Book
from person import Student


# ------------------------
# Decorator
# ------------------------
def log_action(func):

    def wrapper(*args, **kwargs):

        print("\n========== LIBRARY LOG ==========")
        print(f"Action: {func.__name__}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        return func(*args, **kwargs)

    return wrapper



class Library:

    def __init__(self):

        self.books = {}
        self.students = {}


    # ------------------------
    # Add Book
    # ------------------------
    def add_book(self, book):

        self.books[book.isbn] = book
        print(f"\n'{book.title}' added successfully!")



    # ------------------------
    # Remove Book
    # ------------------------
    def remove_book(self, isbn):

        if isbn in self.books:

            removed = self.books.pop(isbn)

            print(f"\n'{removed.title}' removed successfully!")

        else:

            print("\nBook not found.")



    # ------------------------
    # View All Books
    # ------------------------
    def view_all_books(self):

        if not self.books:

            print("\nNo books available.")
            return


        print("\n========== BOOK LIST ==========")


        for book in self.books.values():

            book.display_book()
            print("-"*30)



    # ------------------------
    # Register Student
    # ------------------------
    def register_student(self, student):

        self.students[student.person_id] = student

        print(
            f"\nStudent '{student.name}' registered successfully!"
        )



    # ------------------------
    # View All Students
    # ------------------------
    def view_all_students(self):

        if not self.students:

            print("\nNo students registered.")
            return


        print("\n========== STUDENTS ==========")


        for student in self.students.values():

            student.display_info()

            print(
                f"Borrowed Books: {len(student.borrowed_books)}"
            )

            print(
                f"Fine: Rs. {student.fine}"
            )

            print("-"*30)



    # ------------------------
    # Unique Genres (SET)
    # ------------------------
    def view_genres(self):

        genres = set()


        for book in self.books.values():

            genres.add(book.genre)



        print("\n========== GENRES ==========")


        for genre in sorted(genres):

            print(genre)



    # ------------------------
    # Sort Books (LAMBDA)
    # ------------------------
    def sort_books(self):

        sorted_books = sorted(
            self.books.values(),
            key=lambda book: book.title
        )


        print("\n========== SORTED BOOKS ==========")


        for book in sorted_books:

            book.display_book()
            print("-"*30)



    # ------------------------
    # Search Book
    # ------------------------
    def search_book(self, keyword):

        found = False


        for book in self.books.values():


            if (
                keyword.lower() in book.title.lower()
                or
                keyword.lower() in book.author.lower()
            ):

                book.display_book()
                found = True



        if not found:

            print("\nBook not found.")



    # ------------------------
    # Borrow Book
    # ------------------------
    @log_action
    def borrow_book(self, student_id, isbn):


        if student_id not in self.students:

            print("\nStudent not found.")
            return



        if isbn not in self.books:

            print("\nBook not found.")
            return



        student = self.students[student_id]

        book = self.books[isbn]



        if len(student.borrowed_books) >= 3:

            print("\nMaximum 3 books allowed.")
            return



        if book.copies_available <= 0:

            print("\nBook not available.")
            return



        issue_date = datetime.now()

        due_date = issue_date + timedelta(days=14)



        student.borrowed_books.append(

            (
                isbn,
                issue_date.strftime("%Y-%m-%d"),
                due_date.strftime("%Y-%m-%d")
            )

        )


        book.copies_available -= 1


        print("\nBook Issued Successfully!")

        print(
            f"Issue Date: {issue_date.strftime('%Y-%m-%d')}"
        )

        print(
            f"Due Date: {due_date.strftime('%Y-%m-%d')}"
        )



    # ------------------------
    # Return Book
    # ------------------------
    def return_book(self, student_id, isbn):


        if student_id not in self.students:

            print("\nStudent not found.")
            return



        student = self.students[student_id]

        book = self.books[isbn]



        for index, record in enumerate(student.borrowed_books):


            if record[0] == isbn:


                due = datetime.strptime(
                    record[2],
                    "%Y-%m-%d"
                )


                today = datetime.now()



                if today > due:


                    days = (today - due).days

                    fine = days * 5

                    student.fine += fine


                    print(
                        f"Fine: Rs. {fine}"
                    )



                student.borrowed_books.pop(index)

                book.copies_available += 1


                print("\nBook Returned Successfully!")

                return



        print("\nBook record not found.")



    # ------------------------
    # List Comprehension
    # ------------------------
    def view_overdue_books(self):

        today = datetime.now()


        overdue = [

            record

            for student in self.students.values()

            for record in student.borrowed_books

            if datetime.strptime(
                record[2],
                "%Y-%m-%d"
            ) < today

        ]


        print("\n========== OVERDUE BOOKS ==========")


        if not overdue:

            print("No overdue books.")

        else:

            for book in overdue:

                print(book)



    # ------------------------
    # Recursive Binary Search
    # ------------------------
    def binary_search(self, books, title, left, right):


        if left > right:

            return None



        mid = (left + right)//2



        if books[mid].title.lower() == title.lower():

            return books[mid]



        elif title.lower() < books[mid].title.lower():

            return self.binary_search(
                books,
                title,
                left,
                mid-1
            )


        else:

            return self.binary_search(
                books,
                title,
                mid+1,
                right
            )



    # ------------------------
    # Save Books
    # ------------------------
    def save_books(self):

        os.makedirs("data", exist_ok=True)


        data = [
            book.to_dict()
            for book in self.books.values()
        ]


        with open(
            "data/books.json",
            "w"
        ) as file:

            json.dump(data,file,indent=4)



    # ------------------------
    # Load Books
    # ------------------------
            # ------------------------
    # Load Books
    # ------------------------
    def load_books(self):

        if not os.path.exists("data/books.json"):
            return

        try:

            with open("data/books.json", "r") as file:

                content = file.read()

                if content.strip() == "":
                    return

                books_data = json.loads(content)

                for data in books_data:

                    book = Book.from_dict(data)

                    self.books[book.isbn] = book


        except json.JSONDecodeError:

            print("books.json is empty or invalid.")

        except Exception as e:

            print("Error loading books:", e)
    def load_students(self):

        try:

            if os.path.exists("data/students.json"):

                with open(
                    "data/students.json",
                    "r"
                ) as file:


                    for item in json.load(file):

                        student = Student.from_dict(item)

                        self.students[student.person_id] = student


        except Exception as e:

            print(e)