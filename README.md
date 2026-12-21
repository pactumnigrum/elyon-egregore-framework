# EEF — ElyOn Egregore Framework

Metodologia universal e agnóstica de desenvolvimento agêntico: feature → constraint → spec → teste, com Elephant (lembra), Goldfish (estranha em contexto fresco) e Demon (impede regressão/estagnação). Não é runtime, fila nem produto; governa como o trabalho é feito em qualquer projeto, com qualquer agente ou sem IA.

## Começo em 15 minutos
1. Copie `templates/` para `docs/specs/` do seu projeto.
2. Registre cada componente no índice único (`index.json`) com código + nome humano.
3. Rode `python3 tools/egregore_check.py docs/specs` (Evaluate) e depois `--active` nas áreas quentes.
4. Spec-on-touch: ao tocar componente sem spec, descreva o comportamento atual a partir do código antes de alterar.

Regras do núcleo, escada de adoção, deprecação e saúde: `docs/CORE.md`. Cards: `docs/CARDS.md`. Licença Apache-2.0.
