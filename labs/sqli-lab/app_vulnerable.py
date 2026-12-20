"""Exemplo educacional INTENCIONALMENTE VULNERAVEL para laboratorio local de AppSec.

Uso exclusivo para estudo e demonstracao de SQL Injection em banco SQLite em memoria.
Nao utilize este padrao em aplicacoes reais.
"""

import sqlite3


def init_db() -> sqlite3.Connection:
    """Cria um banco SQLite em memoria com um usuario ficticio de laboratorio."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("admin", "segredo123"),
    )
    conn.commit()
    return conn


def authenticate(conn: sqlite3.Connection, username: str, password: str):
    """Autentica um usuario de forma VULNERAVEL (concatenacao direta na query SQL)."""
    cursor = conn.cursor()
    query = (
        f"SELECT id, username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    return cursor.fetchone()


if __name__ == "__main__":
    db = init_db()
    print("Login valido:", authenticate(db, "admin", "segredo123"))
    print("Login invalido:", authenticate(db, "admin", "errada"))
    db.close()
