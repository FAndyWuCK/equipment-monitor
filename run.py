# 用法：python run.py 檔名.sql
# 把 .sql 檔裡的每一句 SQL 依序執行，查詢結果印出來。資料存在 devices.db。
import sqlite3
import sys

db = sqlite3.connect("devices.db")
count = 0  # 實際執行了幾句 SQL
text = open(sys.argv[1], encoding="utf-8").read()

# 以分號切成一句一句（簡化做法：資料裡不要出現分號）
for sql in text.split(";"):
    sql = sql.strip()
    # 略過空白或只有註解的段落
    if not "".join(l for l in sql.splitlines() if not l.strip().startswith("--")).strip():
        continue
    cur = db.execute(sql)
    count += 1
    if cur.description:                      # 有結果欄位 = 是查詢
        print("SQL:", sql.splitlines()[-1] if len(sql.splitlines()) == 1 else "(多行)")
        print(" | ".join(c[0] for c in cur.description))
        for row in cur.fetchall():
            print(" | ".join(str(v) for v in row))
        print()
if count == 0:
    print("沒有找到任何 SQL。請確認：1) 已把 SQL 貼進檔案並按存檔  2) 每句結尾有分號 ;")
db.commit()
db.close()
