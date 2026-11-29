import json
import sqlite3

from pkg.book_tools import (
    connect_db,
    create_table,
    count_books,
    import_books,
    show_books,
    add_book,
    search_books,
    change_borrowed,
    show_statistics,
    write_books
)
conn = None
try:
    conn = connect_db("books.db")

    create_table(conn)

    if count_books(conn) == 0:
        count = import_books(conn, "books.json")
        print(f"已匯入 {count} 筆初始書籍資料。")

    while True:
        print("\n--- 簡易書籍管理系統 ---")
        print("1. 顯示全部書籍")
        print("2. 新增書籍")
        print("3. 查詢書籍")
        print("4. 變更借閱狀態")
        print("5. 顯示最後 3 筆書籍與統計")
        print("6. 匯出書籍資料")
        print("7. 離開系統")
        print("------------------------")
        choice = input("請選擇功能：").strip()
        try:
            if choice == "1":
                show_books(conn)
            elif choice == "2":
                add_book(conn)
            elif choice == "3":
                search_books(conn)
            elif choice == "4":
                change_borrowed(conn)
            elif choice == "5":
                show_statistics(conn)
            elif choice == "6":
                write_books(conn,"output.json")
            elif choice == "7":
                print("系統已退出")
                break
            else:
                print("請輸入 1～7 的有效選項")
        except sqlite3.Error as e:
            conn.rollback()
            print(f"錯誤：資料庫操作失敗：{e}")

except FileNotFoundError:
    print("錯誤：找不到 books.json 檔案。")

except json.JSONDecodeError as e:
    print(f"錯誤：JSON 格式不正確：{e}")

except OSError as e:
    print(f"錯誤：無法讀取初始資料：{e}")

except sqlite3.Error as e:
    print(f"錯誤：資料庫操作失敗：{e}")

finally:
    if conn is not None:
        conn.close()