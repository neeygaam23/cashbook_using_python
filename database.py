import sqlite3

class Database:
    def __init__(self):
        self.conn = sqlite3.connect("cashbook.db")
        self.create_table()
    
    def create_table(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT,
                description TEXT,
                amount REAL,
                type TEXT
            )
        """)
        self.conn.commit()
    
    def add_transaction(self, date, description, amount, type):
        self.conn.execute(
            "INSERT INTO transactions (date, description, amount, type) VALUES (?,?,?,?)",
            (date, description, amount, type)
        )
        self.conn.commit()
    
    def get_all(self):
        return self.conn.execute("SELECT * FROM transactions ORDER BY date").fetchall()
    
    def delete_transaction(self, id):
        self.conn.execute("DELETE FROM transactions WHERE id=?", (id,))
        self.conn.commit()