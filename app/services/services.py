import sqlite3


class NotesService:
    def __init__(self):
        self.conn = sqlite3.connect("notes.db")
        self.create_table()

    def create_table(self):
        self.conn.execute("""CREATE TABLE IF NOT EXISTS notes (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                text TEXT NOT NULL)""")
        self.conn.commit()

    def add_note(self, text):
        if text.strip():
            self.conn.execute("INSERT INTO notes (text) VALUES (?)", (text,))
            self.conn.commit()

    def get_notes(self):
        cursor = self.conn.execute("SELECT text FROM notes ORDER BY id")
        return [row[0] for row in cursor.fetchall()]

    def remove_note(self, index):
        cursor = self.conn.execute("SELECT id FROM notes ORDER BY id")
        ids = [row[0] for row in cursor.fetchall()]
        if 0 <= index < len(ids):
            note_id = ids[index]
            self.conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
            self.conn.commit()
