class Person:

    def __init__(self, person_id, name, email):

        self.person_id = person_id
        self.name = name
        self.email = email


    def display_info(self):

        print("\n------ Person Information ------")
        print(f"ID    : {self.person_id}")
        print(f"Name  : {self.name}")
        print(f"Email : {self.email}")



class Student(Person):

    def __init__(self, person_id, name, email):

        super().__init__(person_id, name, email)

        self.borrowed_books = []
        self.fine = 0.0



    def view_borrowed_books(self):

        if len(self.borrowed_books) == 0:

            print("\nNo books borrowed.")

        else:

            print("\n===== Borrowed Books =====")

            for book in self.borrowed_books:

                print(book)


        print(f"Fine: Rs. {self.fine}")



    # Convert Student Object to JSON

    def to_dict(self):

        return {

            "person_id": self.person_id,
            "name": self.name,
            "email": self.email,
            "borrowed_books": self.borrowed_books,
            "fine": self.fine

        }



    # Load Student from JSON

    @classmethod
    def from_dict(cls, data):

        student = cls(

            data["person_id"],
            data["name"],
            data["email"]

        )

        student.borrowed_books = data.get(
            "borrowed_books",
            []
        )

        student.fine = data.get(
            "fine",
            0.0
        )

        return student




class Librarian(Person):

    def __init__(self, person_id, name, email):

        super().__init__(
            person_id,
            name,
            email
        )

        self.permissions = [
            "Add Book",
            "Remove Book"
        ]



    def display_permissions(self):

        print("\n===== Permissions =====")

        for permission in self.permissions:

            print(permission)