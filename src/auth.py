def validate_login(email: str, password: str) -> tuple[bool, str]:
    if not email or not password:
        return False, "Campos obrigatórios"
    if "@" not in email or "." not in email.split("@")[-1]:
        return False, "E-mail inválido"
    if len(password) < 8:
        return False, "Senha deve ter no mínimo 8 caracteres"
    if email == "qa@demo.com" and password == "Senha123":
        return True, "Login realizado"
    return False, "Credenciais inválidas"
