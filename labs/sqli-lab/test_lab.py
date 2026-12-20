"""Testes locais do laboratorio SQLi (antes x depois da mitigacao)."""

import unittest

import app
import app_vulnerable


class TestSqliLab(unittest.TestCase):
    """Valida comportamento legitimo e bloqueio de SQL Injection em memoria."""

    PAYLOAD = "' OR '1'='1"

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
            result = app_vulnerable.authenticate(conn, self.PAYLOAD, self.PAYLOAD)
            self.assertIsNotNone(result, "Esperava bypass didatico na versao vulneravel.")
        finally:
            conn.close()

    def test_fixed_version_allows_valid_and_rejects_wrong(self) -> None:
        conn = app.init_db()
        try:
            self.assertEqual(app.authenticate(conn, "admin", "segredo123"), (1, "admin"))
            self.assertIsNone(app.authenticate(conn, "admin", "senha_errada"))
        finally:
            conn.close()

    def test_fixed_version_blocks_sqli_bypass(self) -> None:
        conn = app.init_db()
        try:
            result = app.authenticate(conn, self.PAYLOAD, self.PAYLOAD)
            self.assertIsNone(result, "A versao corrigida deveria bloquear o payload de SQL Injection.")
        finally:
            conn.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
