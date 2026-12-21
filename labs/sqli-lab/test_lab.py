"""Testes locais do laboratorio SQLi e armazenamento seguro de senhas (antes x depois)."""

import unittest

import app
import app_vulnerable


class TestSqliLab(unittest.TestCase):
    """Valida comportamento legitimo, bloqueio de SQLi e hash seguro em memoria."""

    PAYLOADS = (
        "' OR '1'='1",
        "' OR '1'='1' -- ",
        "admin' -- ",
        "' OR 1=1 --",
    )

    def test_vulnerable_version_allows_valid_and_rejects_wrong(self) -> None:
        conn = app_vulnerable.init_db()
        try:
            self.assertEqual(app_vulnerable.authenticate(conn, "admin", "segredo123"), (1, "admin"))
            self.assertIsNone(app_vulnerable.authenticate(conn, "admin", "senha_errada"))
        finally:
            conn.close()

    def test_vulnerable_version_suffers_sqli_bypass(self) -> None:
        conn = app_vulnerable.init_db()
        try:
            result = app_vulnerable.authenticate(conn, self.PAYLOADS[0], self.PAYLOADS[0])
            self.assertIsNotNone(result, "Esperava bypass didatico na versao vulneravel.")
        finally:
            conn.close()

    def test_fixed_version_allows_valid_and_rejects_wrong(self) -> None:
        conn = app.init_db()
        try:
            self.assertEqual(app.authenticate(conn, "admin", "segredo123"), (1, "admin"))
            self.assertIsNone(app.authenticate(conn, "admin", "senha_errada"))
            self.assertIsNone(app.authenticate(conn, "nao_existe", "segredo123"))
        finally:
            conn.close()

    def test_fixed_version_blocks_sqli_payloads(self) -> None:
        conn = app.init_db()
        try:
            for payload in self.PAYLOADS:
                with self.subTest(payload=payload):
                    result = app.authenticate(conn, payload, payload)
                    self.assertIsNone(
                        result,
                        f"A versao corrigida deveria bloquear o payload: {payload}",
                    )
        finally:
            conn.close()

    def test_fixed_version_rejects_invalid_inputs(self) -> None:
        conn = app.init_db()
        try:
            self.assertIsNone(app.authenticate(conn, "", "segredo123"))
            self.assertIsNone(app.authenticate(conn, "admin", ""))
            self.assertIsNone(app.authenticate(conn, "a" * 65, "segredo123"))
            self.assertIsNone(app.authenticate(conn, "admin", "x" * 129))
        finally:
            conn.close()

    def test_fixed_version_hashes_password_with_salt(self) -> None:
        conn = app.init_db()
        try:
            salt, digest = conn.execute(
                "SELECT salt, password_hash FROM users WHERE username = ?",
                ("admin",),
            ).fetchone()
            self.assertEqual(len(salt), 16)
            self.assertEqual(len(digest), 32)
            self.assertNotIn(b"segredo123", digest)
        finally:
            conn.close()

    def test_hash_password_generates_unique_salts(self) -> None:
        salt_a, digest_a = app.hash_password("segredo123")
        salt_b, digest_b = app.hash_password("segredo123")
        self.assertNotEqual(salt_a, salt_b)
        self.assertNotEqual(digest_a, digest_b)


if __name__ == "__main__":
    unittest.main(verbosity=2)
