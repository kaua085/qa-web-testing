# Casos de Teste

| ID | Cenário | Entrada | Resultado esperado |
|---|---|---|---|
| CT-001 | Login válido | qa@demo.com / Senha123 | Login realizado |
| CT-002 | Campos vazios | vazio / vazio | Campos obrigatórios |
| CT-003 | E-mail inválido | qa.demo.com / Senha123 | E-mail inválido |
| CT-004 | Senha curta | qa@demo.com / 123 | Aviso de 8 caracteres |
| CT-005 | Usuário inválido | outro@demo.com / Senha123 | Credenciais inválidas |
