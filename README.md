# 簡易書籍管理系統（SQLite 版）

## 專案介紹

專案使用 Python 命令列製作簡易書籍管理系統，延續期中專案，將原本使用 JSON、list 與 dict 管理書籍資料的方式，改為使用 SQLite 資料庫儲存及管理書籍資訊。

## 系統功能

1. 顯示全部書籍
2. 新增書籍
3. 查詢書籍
4. 變更借閱狀態
5. 顯示最後 3 筆書籍與統計
6. 匯出書籍資料
7. 離開系統

## 執行方式

1. 安裝 Python。
2. 開啟終端機並切換至專案資料夾。
3. 輸入 `python app.py` 執行程式。
4. 依照選單輸入 1～7 操作系統。

本專案僅使用 Python 標準函式庫，不需額外安裝第三方套件。

## 資料儲存與匯出

- 程式啟動時，會自動建立 `books.db` 資料庫及 `books` 資料表。
- 當資料表沒有書籍資料時，會讀取 `books.json` 並匯入初始資料。
- 新增書籍及變更借閱狀態時，資料會儲存至 SQLite 資料庫。
- 重新啟動程式後，仍會保留先前新增及修改的資料。
- 選擇功能 6「匯出書籍資料」，會將資料庫中的全部書籍資料寫入 `output.json`。
- 匯出時不會修改原始 `books.json`。
- 再次匯出時，會覆寫原本的 `output.json`。

## 資料庫結構

資料庫名稱：`books.db`

資料表名稱：`books`

| 欄位 | 資料型態 | 說明 |
|---|---|---|
| seq | INTEGER | 主鍵、自動遞增 |
| id | TEXT | 書籍編號，不可重複 |
| title | TEXT | 書名 |
| author | TEXT | 作者 |
| price | INTEGER | 大於 0 的整數 |
| borrowed | INTEGER | 借閱狀態，0 為可借閱，1 為已借出 |

## 專案結構

```text
python-book-management-system/
├── app.py
├── books.json
├── README.md
├── .gitignore
├── LICENSE
└── pkg/
    ├── __init__.py
    └── book_tools.py
```

`books.db` 與 `output.json` 由程式自動產生，不需上傳至 GitHub。

## 執行結果

![範例1結果](範例1.png)(範例1_2.png)

![範例2結果](範例2.png)(範例2_2.png)

![範例3結果](範例3.png)

![範例4結果](範例4.png)(範例4_1.png)

## 授權

本專案使用 MIT License。