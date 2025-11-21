
import pytest
from library import Library, User, Book

@pytest.fixture
def setup_library():
    library = Library()
    # 添加一些用户和书籍
    user1 = User("U001", "Alice")
    user2 = User("U002", "Bob")
    book1 = Book("B001", "Python Basics", "John Doe", 2)
    book2 = Book("B002", "Advanced Algorithms", "Jane Smith", 1)
    book3 = Book("B003", "Empty Stock Book", "Author X", 0) # 用于测试库存为0

    library.add_user(user1)
    library.add_user(user2)
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)
    return library

# --- 正常情况测试 ---

def test_borrow_book_success(setup_library):
    """
    测试正常借书成功的情况。
    """
    library = setup_library
    initial_available = library.books["B001"].available_copies
    
    # 执行借书
    message = library.borrow_book("U001", "B001")
    
    # 验证结果
    assert "成功借阅" in message
    assert library.books["B001"].available_copies == initial_available - 1
    assert library.books["B001"] in library.users["U001"].borrowed_books

def test_borrow_book_multiple_copies(setup_library):
    """
    测试借阅多本同一种书籍。
    """
    library = setup_library
    initial_available = library.books["B001"].available_copies

    library.borrow_book("U001", "B001")
    library.borrow_book("U002", "B001") # 另一个用户借阅同一本书

    assert library.books["B001"].available_copies == initial_available - 2
    assert library.books["B001"] in library.users["U001"].borrowed_books
    assert library.books["B001"] in library.users["U002"].borrowed_books

# --- 异常情况测试 ---

def test_borrow_book_user_not_found(setup_library):
    """
    测试用户不存在时抛出异常。
    """
    library = setup_library
    with pytest.raises(ValueError, match="用户 'U999' 不存在。"):
        library.borrow_book("U999", "B001")

def test_borrow_book_not_found(setup_library):
    """
    测试书籍不存在时抛出异常。
    """
    library = setup_library
    with pytest.raises(ValueError, match="书籍 'B999' 不存在。"):
        library.borrow_book("U001", "B999")

def test_borrow_book_no_stock(setup_library):
    """
    测试书籍库存为0时抛出异常。
    """
    library = setup_library
    with pytest.raises(ValueError, match="已无库存，无法借阅。"):
        library.borrow_book("U001", "B003") # B003 初始库存为 0

def test_borrow_book_after_all_borrowed(setup_library):
    """
    测试书籍库存耗尽后再次尝试借阅时抛出异常。
    """
    library = setup_library
    # 借完所有 B002
    library.borrow_book("U001", "B002") 
    
    # 再次尝试借阅，此时库存为 0
    with pytest.raises(ValueError, match="已无库存，无法借阅。"):
        library.borrow_book("U002", "B002")