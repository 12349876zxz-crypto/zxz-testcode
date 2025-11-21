# library.py

class Book:
    def __init__(self, book_id, title, author, total_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def __repr__(self):
        return f"Book(id={self.book_id}, title='{self.title}', available={self.available_copies})"

class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.borrowed_books = []

    def __repr__(self):
        return f"User(id={self.user_id}, name='{self.name}')"

class Library:
    def __init__(self):
        self.books = {}  # book_id -> Book object
        self.users = {}  # user_id -> User object

    def add_book(self, book):
        self.books[book.book_id] = book

    def add_user(self, user):
        self.users[user.user_id] = user

    def borrow_book(self, user_id, book_id):
       
        # 1. 用户是否存在
        if user_id not in self.users:
            raise ValueError(f"用户 '{user_id}' 不存在。")
        user = self.users[user_id]

        # 2. 书籍是否存在
        if book_id not in self.books:
            raise ValueError(f"书籍 '{book_id}' 不存在。")
        book = self.books[book_id]

        # 3. 书籍是否可借 (库存是否大于0)
        if book.available_copies <= 0:
            raise ValueError(f"书籍 '{book.title}' (ID: {book_id}) 已无库存，无法借阅。")

        # 4. 借书后库存减少
        book.available_copies -= 1
        user.borrowed_books.append(book)
        return f"用户 '{user.name}' 成功借阅书籍 '{book.title}'。"