# Local TUI App Template

Template genérico para aplicações locais TUI, local-first, modulares e reprodutíveis.

Este repositório foi pensado para ser usado diretamente como **GitHub Template Repository**.

## Filosofia

Este template não tenta gerar outra instância por script.

O fluxo esperado é:

```text
GitHub Template Repository
  -> Use this template
  -> Novo repositório do projeto
  -> Ajustes manuais do domínio
```

O pacote Python principal se chama simplesmente:

```text
app/
```

Assim, você não precisa renomear pacote logo no início. O domínio real do projeto entra por módulos, configurações, textos, relatórios e regras.

## Stack sugerida

- Python 3.11+
- Textual para TUI
- SQLite para persistência local
- Markdown determinístico para exportação
- Pytest para testes
- Arquitetura modular simples

## Rodar localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python -m app
```

No Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
python -m app
```

## Testes

```bash
pytest
```

## Arquitetura

```text
presentation -> application -> domain
application -> application/ports
infrastructure -> application/ports
reporting -> application DTOs / domain projections
```

Evite acoplar domínio a Textual, SQLite, filesystem ou detalhes de terminal.
