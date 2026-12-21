# Adaptadores EEF

Adaptadores são **opcionais e descartáveis**: conectam o núcleo universal
a um ambiente concreto (agente, tracker, painel, CI) sem misturar
comportamento de produto no framework. O código dos adaptadores vive em
**projeto separado** (`elyon-egregore-plugins`), consumindo o core por
versão fixada; esta pasta guarda apenas ponteiros e o contrato mínimo.

## Contrato de um adaptador

- Referencia o core por versão fixada; atualizar a versão é commit próprio.
- Não vendoriza cópia do núcleo nem redefine regras dele.
- Memória/contexto do ambiente é informação, nunca permissão.
- Desinstalar o adaptador não apaga specs, índice nem evidências do projeto.
- Nenhum segredo, dado pessoal ou endpoint interno no adaptador.

| Ponteiro | Ambiente |
|---|---|
| [`generic/`](generic/README.md) | Qualquer projeto/agente — templates + verificador |
| [`music/`](music/README.md) | Muse (skill interna) |
| [`lucifer/`](lucifer/README.md) | ElyOn OS / Lucifer (plugin) |
