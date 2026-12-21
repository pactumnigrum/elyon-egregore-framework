# Adaptador genérico

Instale copiando `templates/` e `tools/` para o seu projeto. Qualquer
humano ou agente lê [`../../docs/CORE.md`](../../docs/CORE.md), registra
componentes no índice único (código + nome humano) e roda o verificador:

```bash
python3 tools/egregore_check.py docs/specs           # Evaluate: só relata
python3 tools/egregore_check.py docs/specs --active  # Active: áreas quentes
```

Aceite: o exemplo mínimo passa em Active com zero problemas.
