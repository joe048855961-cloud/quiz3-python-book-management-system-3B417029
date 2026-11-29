import json
import sqlite3
def connect_db(db_name: str) -> sqlite3.Connection:
    """
    建立 SQLite 資料庫連線

    參數：
        db_name (str)：資料庫檔案名稱

    回傳：
        sqlite3.Connection：資料庫連線物件
    """
    conn = sqlite3.connect(db_name)
    conn.row_factory = sqlite3.Row

    return conn
def create_table(conn: sqlite3.Connection) -> None:
    """
    建立 books 資料表，若已存在則不重複建立

    參數：
        conn：SQLite 資料庫連線物件

    回傳：
        None
    """
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            seq INTEGER PRIMARY KEY AUTOINCREMENT,
            id TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            price INTEGER NOT NULL
                CHECK (typeof(price) = 'integer' AND price > 0),
            borrowed INTEGER NOT NULL DEFAULT 0
                CHECK (borrowed IN (0, 1))
        )
    """)
    conn.commit()
def count_books(conn: sqlite3.Connection) -> int:
    """
    查詢資料庫中的書籍總數

    參數：
        conn：SQLite 資料庫連線物件

    回傳：
        書籍總筆數
    """
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM books")

    return cursor.fetchone()[0]
def import_books(conn: sqlite3.Connection,file_name: str) -> int:
    """
    讀取 JSON 檔案並將初始書籍匯入資料庫

    參數：
        conn：SQLite 資料庫連線物件
        file_name：JSON 檔案名稱

    回傳：
        成功匯入的書籍筆數
    """
    with open(file_name, "r", encoding="utf-8") as file:
        books = json.load(file)

    cursor = conn.cursor()

    try:
        for book in books:
            cursor.execute(
                """
                INSERT INTO books
                    (id, title, author, price, borrowed)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    book["id"],
                    book["title"],
                    book["author"],
                    book["price"],
                    int(book["borrowed"])
                )
            )

        conn.commit()

    except sqlite3.Error:
        conn.rollback()
        raise

    return len(books)
def show_books(conn: sqlite3.Connection) -> None:
    """
    查詢並顯示資料庫中的全部書籍

    參數：
        conn：SQLite 資料庫連線物件

    回傳：
        None
    """
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title, author, price, borrowed
        FROM books
        ORDER BY seq ASC
    """)

    books = cursor.fetchall()

    if not books:
        print("目前沒有書籍資料")
        return

    print("\n--- 全部書籍 ---")
    print("編號  書籍編號  書名  作者  價格  狀態")

    for index, book in enumerate(books, start=1):
        status = "已借出" if book["borrowed"] == 1 else "可借閱"
        print(
    f"{index:>4}  "
    f"{book['id']:<8}  "
    f"{book['title']:<16}  "
    f"{book['author']:<8}  "
    f"{book['price']:>8,}  "
    f"{status}"
                )

def add_book(conn: sqlite3.Connection) -> None:
    """
    新增書籍至資料庫，並驗證使用者輸入的資料

    參數：
        conn：SQLite 資料庫連線物件

    回傳：
        None
    """
    cursor = conn.cursor()

    # 輸入書籍編號
    while True:
        book_id = input("請輸入書籍編號：").strip()

        if not book_id:
            print("書籍編號不可空白，請重新輸入。")
            continue

        cursor.execute(
            "SELECT id FROM books WHERE id = ?",
            (book_id,)
        )

        if cursor.fetchone() is not None:
            print("書籍編號已存在，請重新輸入。")
            continue

        break

    # 輸入書名
    while True:
        title = input("請輸入書名：").strip()

        if not title:
            print("書名不可空白，請重新輸入。")
        else:
            break

    # 輸入作者
    while True:
        author = input("請輸入作者：").strip()

        if not author:
            print("作者不可空白，請重新輸入。")
        else:
            break

    # 輸入價格
    while True:
        try:
            price = int(input("請輸入價格：").strip())

            if price <= 0:
                print("價格須為大於 0 的整數，請重新輸入。")
                continue

            break

        except ValueError:
            print("價格須為大於 0 的整數，請重新輸入。")

    # 新增書籍
    cursor.execute(
        """
        INSERT INTO books (id, title, author, price)
        VALUES (?, ?, ?, ?)
        """,
        (book_id, title, author, price)
    )

    conn.commit()
    print("新增成功。")
def search_books(conn: sqlite3.Connection) -> None:
    """
    根據書名關鍵字查詢並顯示符合的書籍

    參數：
        conn：SQLite 資料庫連線物件

    回傳：
        None
    """
    cursor = conn.cursor()

    while True:
        keyword = input("請輸入書名關鍵字：").strip()

        if not keyword:
            print("關鍵字不可空白，請重新輸入。")
        else:
            break

    cursor.execute(
        """
        SELECT id, title, author, price, borrowed
        FROM books
        WHERE title LIKE ?
        ORDER BY seq ASC
        """,
        (f"%{keyword}%",)
    )

    books = cursor.fetchall()

    if not books:
        print("查無符合的書籍。")
        return

    print("\n--- 查詢結果 ---")
    print("編號  書籍編號  書名  作者  價格  狀態")

    for index, book in enumerate(books, start=1):
        status = "已借出" if book["borrowed"] == 1 else "可借閱"

        print(
            f"{index:>4}  "
            f"{book['id']}  "
            f"{book['title']}  "
            f"{book['author']}  "
            f"{book['price']:>8,}  "
            f"{status}"
        )
def change_borrowed(conn: sqlite3.Connection) -> None:
    """
    根據書籍編號切換書籍的借閱狀態

    參數：
        conn：SQLite 資料庫連線物件

    回傳：
        None
    """
    cursor = conn.cursor()

    book_id = input("請輸入書籍編號：").strip()

    cursor.execute(
        """
        SELECT title, borrowed
        FROM books
        WHERE id = ?
        """,
        (book_id,)
    )

    book = cursor.fetchone()

    if book is None:
        print("查無此書籍編號。")
        return

    new_borrowed = 0 if book["borrowed"] == 1 else 1

    cursor.execute(
        """
        UPDATE books
        SET borrowed = ?
        WHERE id = ?
        """,
        (new_borrowed, book_id)
    )

    conn.commit()

    status = "已借出" if new_borrowed == 1 else "可借閱"

    print(f"「{book['title']}」的狀態已變更為：{status}")    
def show_statistics(conn: sqlite3.Connection) -> None:
    """
    顯示最後新增的 3 筆書籍及全部書籍的統計資料

    參數：
        conn：SQLite 資料庫連線物件

    回傳：
        None
    """
    cursor = conn.cursor()

    # 查詢最後 3 筆書籍
    cursor.execute("""
        SELECT id, title, author, price, borrowed
        FROM books
        ORDER BY seq DESC
        LIMIT 3
    """)

    books = cursor.fetchall()

    if not books:
        print("目前沒有書籍資料")
        return

    # 反轉順序，由較早新增的書籍開始顯示
    books.reverse()

    print("\n--- 最後 3 筆書籍 ---")
    print("編號  書籍編號  書名  作者  價格  狀態")

    for index, book in enumerate(books, start=1):
        status = "已借出" if book["borrowed"] == 1 else "可借閱"

        print(
            f"{index:>4}  "
            f"{book['id']}  "
            f"{book['title']}  "
            f"{book['author']}  "
            f"{book['price']:>8,}  "
            f"{status}"
        )

    # 統計全部書籍
    cursor.execute("""
        SELECT
            COUNT(*) AS total,
            COUNT(CASE WHEN borrowed = 0 THEN 1 END) AS available,
            COUNT(CASE WHEN borrowed = 1 THEN 1 END) AS borrowed_count,
            SUM(price) AS total_price,
            AVG(price) AS average_price
        FROM books
    """)

    stats = cursor.fetchone()

    print("\n--- 書籍統計 ---")
    print(f"書籍總數：{stats['total']}")
    print(f"可借閱：{stats['available']}")
    print(f"已借出：{stats['borrowed_count']}")
    print(f"價格合計：{stats['total_price']:,} 元")
    print(f"平均價格：{stats['average_price']:.2f} 元")
def write_books( conn: sqlite3.Connection,file_name: str) -> None:
    """
    將資料庫中的全部書籍匯出為 JSON 檔案

    參數：
        conn：SQLite 資料庫連線物件
        file_name：匯出的 JSON 檔案名稱

    回傳：
        None
    """
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title, author, price, borrowed
        FROM books
        ORDER BY seq ASC
    """)

    rows = cursor.fetchall()

    books = []

    for row in rows:
        book = {
            "id": row["id"],
            "title": row["title"],
            "author": row["author"],
            "price": row["price"],
            "borrowed": bool(row["borrowed"])
        }

        books.append(book)

    try:
        with open(file_name, "w", encoding="utf-8") as file:
            json.dump(
                books,
                file,
                ensure_ascii=False,
                indent=4
            )

        print(f"已匯出 {len(books)} 筆書籍資料至 {file_name}。")

    except OSError as e:
        print(f"錯誤：匯出書籍資料失敗：{e}")