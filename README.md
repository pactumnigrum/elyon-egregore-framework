<div align="center">

# EEF — ElyOn Egregore Framework

### Desenvolvimento agêntico sem quebrar o que já funciona

**Feature → constraint → spec → teste**, com memória fora da cabeça
de qualquer pessoa ou agente.

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-0.1.0-purple.svg)](CHANGELOG.md)
[![Status](https://img.shields.io/badge/status-early%20but%20usable-orange.svg)](#estado-do-projeto)

</div>

---

## Por que o EEF existe

Um projeto quebra quando a verdade sobre ele mora na cabeça de uma pessoa
ou no contexto de um agente. O EEF tira essa verdade da cabeça e põe em
**arquivos versionados**, com gates mecânicos baratos e **prova no mesmo
build**. Se toda ferramenta sumir, sobram arquivos legíveis que continuam
governando o projeto.

O EEF é uma **metodologia universal e agnóstica**: linguagem, modelo,
agente, vendor e produto não importam. Qualquer pessoa, equipe ou projeto
pode adotar — com ou sem IA, com qualquer ferramenta.

> **O que o EEF não é:** não é runtime, fila, harness, plataforma,
> interface nem feature de produto nenhum. Correções de um projeto
> específico nunca fazem parte do framework; elas são apenas *governadas*
> por ele quando o projeto o adota.

## Os três papéis

Papéis são funções, não pessoas nem modelos. Qualquer humano ou agente
pode ocupar um papel — só não pode ser juiz e executor da mesma fatia
relevante.

| Papel | Lema | O que faz |
|---|---|---|
| 🐘 **Elephant** | *lembra* | Recupera contexto antes de agir: spec, constraints, evidências, skills. Não implementa durante o desenho. |
| 🐠 **Goldfish** | *estranha* | Lê a spec em contexto fresco, sem o histórico, e ataca: regressão, permissão, experiência, custo. Achado bloqueante aberto = não despacha. |
| 😈 **Demon** | *impede* | Admite ou barra: tier de risco, orçamento, fronteira de arquivos, regressões selecionadas, supervisão anti-estagnação, fechamento só com prova. |

Tiers proporcionais ao risco: **Lite** (correção pequena, sem cerimônia),
**Standard** (Goldfish antes do código), **Heavy** (proposta curta +
aprovação humana antes da fila) e **Emergency** (restaura primeiro,
registra depois, sem pular a prova).

## As regras do núcleo (resumo)

1. **Índice único** — um só lugar lista specs, estado, consolidações,
   drift, dono e testes. Nenhum segundo índice nasce.
2. **Spec-on-touch** — tocou um componente, descreveu como ele é hoje a
   partir do código atual antes de alterar. Spec antiga que não bate com
   o sistema é atualizada; nunca se deforma o sistema para caber nela.
3. **Código + nome humano, sempre** — código indexa; para humano, nunca
   código sozinho. Relatório só com código é defeito de conformidade.
4. **Consolidado é sagrado** — comportamento aprovado só muda com decisão
   registrada de quem aprovou, no próprio diff da spec.
5. **Supersede explícito** — regra nova marca a antiga como substituída,
   com data e decisão. Nada é editado em silêncio.
6. **Matriz legível** — uma linha por constraint: código, nome humano,
   spec, teste, estado binário, evidência.
7. **Prova no mesmo build** — hash, teste e prova visual (quando há tela)
   do artefato entregue. Teste focal verde não é aprovação.
8. **Supervisão anti-estagnação (regra 5/10)** — 5 minutos sem avanço de
   microtarefa é alerta; 10 minutos é intervenção: reorientar, reduzir a
   fatia ou encerrar. Ninguém é despachado sem o pacote de
   contexto/skills/constraints que o coordenador já tem.
9. **Toda alteração em commit pequeno e revertível** — cada feature e
   cada constraint em commit próprio, verificado antes, para qualquer
   alteração indesejada ser desfeita com um revert. Push é decisão do
   mantenedor.

O texto normativo completo está em [`docs/CORE.md`](docs/CORE.md).

## Começo em 15 minutos

```bash
# 1. Copie os templates para o seu projeto
mkdir -p docs/specs
cp templates/SPEC-template.md templates/CONSTRAINTS-template.md \
   templates/DEPRECATION.md templates/index.json docs/specs/

# 2. Registre cada componente no índice único (código + nome humano),
#    substituindo a entrada de exemplo, e escreva a primeira spec a
#    partir do código atual (spec-on-touch). Exemplo pronto em
#    examples/minimal/specs/ — o verificador passa nele com zero problemas.

# 3. Rode o verificador — Evaluate (só relata) e Active (áreas quentes)
python3 tools/egregore_check.py docs/specs
python3 tools/egregore_check.py docs/specs --active
```

Adoção é **gradual**: você não precisa documentar o sistema inteiro.
Cada componente que você toca entra no framework naquele ciclo —
descrito como ele é hoje, indexado, com constraints e testes. O resto
continua funcionando intocado.

## Mapa do repositório

| Caminho | O que é |
|---|---|
| [`docs/CORE.md`](docs/CORE.md) | O núcleo normativo: tese, papéis, regras, fluxo, qualidade, legado, escada de adoção, saúde |
| [`docs/CARDS.md`](docs/CARDS.md) | Cards EEF-01…EEF-12 (código + nome humano) e estado de cada um |
| [`docs/README.md`](docs/README.md) | Índice da documentação |
| [`templates/`](templates/) | Spec, constraints, deprecação e índice — o ponto de partida |
| [`tools/egregore_check.py`](tools/egregore_check.py) | Verificador Evaluate/Active, sem dependências |
| [`tests/`](tests/) | Testes do verificador (`python3 -m unittest discover tests`) |
| [`adapters/`](adapters/) | Ponteiros para adaptadores — o código deles vive em projeto separado |

## Adaptadores

O núcleo não depende de nenhum ambiente. Adaptadores opcionais e
descartáveis conectam o EEF a ferramentas concretas (agentes, trackers,
painéis) e vivem em **projeto separado**, consumindo o core por versão
fixada. Adaptador é substituível; o núcleo fica.

## Estado do projeto

Versão **0.1.0**: núcleo, templates, verificador, protocolo de
deprecação, caminho de contribuição e governança entregues e testados.
Perfis de ambiente (adaptadores) são aceitos nos seus ambientes, não
neste repositório. Veja [`CHANGELOG.md`](CHANGELOG.md) e
[`docs/CARDS.md`](docs/CARDS.md) para o estado card a card.

## Contribuindo

Leia [`CONTRIBUTING.md`](CONTRIBUTING.md): issue com código + nome
humano, fatia pequena, spec-on-touch, testes e `egregore-check` verdes,
commit revertível. Segurança: [`SECURITY.md`](SECURITY.md).
Conduta: [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

## Licença

Core público open source, contribuição à comunidade: [Apache-2.0](LICENSE), licença permissiva. Use, modifique e distribua — inclusive
comercialmente — mantendo licença, atribuição e marcação de arquivos
modificados. Veja também [`NOTICE`](NOTICE).
