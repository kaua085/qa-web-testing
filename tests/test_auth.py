import sys
from pathlib import Path
import unittest

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
from auth import validate_login

class TestAuth(unittest.TestCase):
    def test_login_valido(self):
        self.assertEqual(validate_login("qa@demo.com", "Senha123"), (True, "Login realizado"))

    def test_campos_vazios(self):
        self.assertEqual(validate_login("", ""), (False, "Campos obrigatórios"))

    def test_email_invalido(self):
        self.assertEqual(validate_login("qa.demo.com", "Senha123"), (False, "E-mail inválido"))

    def test_senha_curta(self):
        self.assertEqual(validate_login("qa@demo.com", "123"), (False, "Senha deve ter no mínimo 8 caracteres"))

    def test_credenciais_invalidas(self):
        self.assertEqual(validate_login("outro@demo.com", "Senha123"), (False, "Credenciais inválidas"))

if __name__ == "__main__":
    unittest.main()
