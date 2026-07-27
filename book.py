class Book:

    def __init__(self, isbn, title, author, genre, copies_available):

        self.isbn = isbn
        self.title = title
        self.author = author
        self.genre = genre
        self.copies_available = copies_available


    # Display Book Information
    def display_book(self):

        print("\n------ Book Details ------")
        print(f"ISBN      : {self.isbn}")
        print(f"Title     : {self.title}")
        print(f"Author    : {self.author}")
        print(f"Genre     : {self.genre}")
        print(f"Available : {self.copies_available}")



    # Convert Object to Dictionary (JSON)
    def to_dict(self):

        return {

            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "copies_available": self.copies_available

        }



    # Convert Dictionary to Object
    @classmethod
    def from_dict(cls, data):

        return cls(

            data["isbn"],
            data["title"],
            data["author"],
            data["genre"],
            data["copies_available"]

        )