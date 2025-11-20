import sqlite3

DATABASE = 'tasks.db'

class Task:
    def __init__(self, id=None, title=None, description=None, due_date=None, status='pending'):
        self.id = id
        self.title = title
        self.description = description
        self.due_date = due_date
        self.status = status

    @staticmethod
    def get_db():
        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row
        return conn

    @staticmethod
    def init_db():
        db = Task.get_db()
        db.execute('''CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            due_date TEXT,
            status TEXT DEFAULT 'pending'
        )''')
        db.commit()

    @classmethod
    def get_all(cls):
        db = cls.get_db()
        tasks = db.execute('SELECT * FROM tasks').fetchall()
        return [cls(**dict(task)) for task in tasks]

    @classmethod
    def get_by_id(cls, task_id):
        db = cls.get_db()
        task = db.execute('SELECT * FROM tasks WHERE id = ?', (task_id,)).fetchone()
        if task:
            return cls(**dict(task))
        return None

    def save(self):
        db = self.get_db()
        if self.id:
            db.execute('UPDATE tasks SET title = ?, description = ?, due_date = ?, status = ? WHERE id = ?',
                       (self.title, self.description, self.due_date, self.status, self.id))
        else:
            cursor = db.execute('INSERT INTO tasks (title, description, due_date, status) VALUES (?, ?, ?, ?)',
                                (self.title, self.description, self.due_date, self.status))
            self.id = cursor.lastrowid
        db.commit()

    def delete(self):
        if self.id:
            db = self.get_db()
            db.execute('DELETE FROM tasks WHERE id = ?', (self.id,))
            db.commit()