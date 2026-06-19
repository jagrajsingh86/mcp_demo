"""Create and seed sales.db for the data-explorer demo. Re-run any time to reset."""
import os, sqlite3
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sales.db")

ROWS = [
    # region, quarter, product, amount
    ("APAC","Q1",  "Platform", 120000), ("APAC","Q1","Services", 80000),
    ("APAC","Q2",  "Platform", 150000), ("APAC","Q2","Services", 95000),
    ("EMEA","Q1",  "Platform", 100000), ("EMEA","Q1","Services", 70000),
    ("EMEA","Q2",  "Platform", 130000), ("EMEA","Q2","Services", 110000),
    ("Americas","Q1","Platform",180000),("Americas","Q1","Services",140000),
    ("Americas","Q2","Platform",210000),("Americas","Q2","Services",160000),
]
con = sqlite3.connect(DB); cur = con.cursor()
cur.execute("DROP TABLE IF EXISTS sales")
cur.execute("""CREATE TABLE sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    region TEXT, quarter TEXT, product TEXT, amount INTEGER)""")
cur.executemany("INSERT INTO sales (region,quarter,product,amount) VALUES (?,?,?,?)", ROWS)
con.commit()
print(f"Seeded {len(ROWS)} rows into {DB}")
con.close()
