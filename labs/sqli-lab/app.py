"""Versao corrigida e segura do laboratorio local de AppSec.

Correcoes aplicadas:
1. Consulta SQL parametrizada com placeholder '?' (mitiga CWE-89 / SQL Injection).
2. Armazenamento de senha com PBKDF2-HMAC-SHA256 + salt aleatorio de 16 bytes (mitiga CWE-256 / CWE-916).
3. Comparacao de hash em tempo constante via hmac.compare_digest.
4. Validacao basica de tipo e tamanho das entradas.
"""

import hashlib
import hmac
import secrets
import sqlite3

PBKDF2_ITERATIONS = 200_000


def hash_password(password: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    """Deriva hash PBKDF2-HMAC-SHA256 com salt aleatorio de 16 bytes."""
    if not isinstance(password, str) or not password:
        raise ValueError("Senha invalida")
    salt_bytes = salt if salt is not None else secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt_bytes,
        PBKDF2_ITERATIONS,
    )
    return salt_bytes, digest


def init_db() -> sqlite3.Connection:
    """Cria um banco SQLite em memoria com usuario ficticio usando hash + salt."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            salt BLOB NOT NULL,
            password_hash BLOB NOT NULL
        )
        """
    )
    salt, password_hash = hash_password("segredo123")
    cursor.execute(
        "INSERT INTO users (username, salt, password_hash) VALUES (?, ?, ?)",
        ("admin", salt, password_hash),
    )
    conn.commit()
    return conn


def authenticate(conn: sqlite3.Connection, username: str, password: str):
    """Autentica usuario usando consulta parametrizada e hash PBKDF2-HMAC-SHA256."""
    if not isinstance(username, str) or not isinstance(password, str):
        return None
    if not username or len(username) > 64 or not password or len(password) > 128:
        return None

    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username, salt, password_hash FROM users WHERE username = ?",
        (username,),
    )
    row = cursor.fetchone()
    if row is None:
        return None

    user_id, found_username, salt, expected_hash = row
    _, candidate_hash = hash_password(password, salt=salt)
    if hmac.compare_digest(candidate_hash, expected_hash):
        return (user_id, found_username)
    return None


if __name__ == "__main__":
    db = init_db()
    print("Login valido:", authenticate(db, "admin", "segredo123"))
    print("Login invalido:", authenticate(db, "admin", "errada"))
    db.close()
