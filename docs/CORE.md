# EEF — ElyOn Egregore Framework
## Estudo definitivo universal

**O que é:** metodologia de desenvolvimento agêntico, agnóstica de
linguagem, modelo, agente, vendor e produto. Qualquer pessoa, equipe
ou projeto pode adotar — com ou sem IA, com qualquer ferramenta.

**O que não é:** não é runtime, fila, harness, plataforma, interface
nem feature de produto nenhum. Correções de um projeto específico
nunca fazem parte do framework; elas são apenas *governadas* por ele
quando o projeto o adota.

**Estrutura deste documento, sem mistura:**

- **Parte A — Núcleo universal.** É o framework. Não depende de
  nenhum produto, agente ou ferramenta.
- **Parte B — Adaptadores opcionais.** Como instalar o núcleo em
  ambientes concretos. Adaptador é descartável; o núcleo fica.
- **Parte C — Implementação.** Cards graduais e decisão pedida.

---

# Parte A — Núcleo universal

## A1. Tese

Um projeto quebra quando a verdade sobre ele mora na cabeça de uma
pessoa ou no contexto de um agente. O EEF tira essa verdade da cabeça
e põe em arquivos versionados, com gates mecânicos baratos e prova
no mesmo build. Se toda ferramenta sumir, sobram arquivos legíveis
que continuam governando o projeto.

Três camadas, só a primeira obrigatória:

| Camada | O que é |
|---|---|
| **Núcleo** | Texto versionado: índice único de specs, uma spec por componente, constraints com estado binário, evidência arquivada, supersede explícito |
| **Papéis** | Funções, não pessoas nem modelos (ver A3). Qualquer humano ou agente pode ocupar um papel |
| **Adaptadores** | Integrações opcionais e substituíveis: hospedagem, CI, tracker, painel, ferramenta de agente (Parte B) |

## A2. Egrégora como entidade autorregulada

Egrégora, aqui, é design de sistema sociotécnico: o projeto se
autorregula porque suas regras, memória e sensores estão fora da
cabeça de qualquer indivíduo — inclusive de qualquer agente.

| Órgão | Mecanismo | Sinal saudável | Patologia |
|---|---|---|---|
| Memória | Specs + índice + decisões + evidência | Quem chega explica o sistema só lendo | Memória só no chat |
| Normas | Constraints com dono, estado e supersede | Regra muda com decisão registrada | Regra zumbi contradizendo a vigente |
| Percepção | Testes, logs, telemetria | Regressão aparece antes do usuário | Dashboard sem decisão |
| Imunidade | Gates, regressão selecionada, leitura fria | Gate barra o erro, não a pessoa | Gate vira pedágio burocrático |
| Metabolismo | Deprecação e sunset com prazo | Resíduo tem prazo e contador | Acúmulo eterno "por segurança" |
| Reprodução | Templates e caminho pavimentado | Componente novo nasce no padrão | Copiar-colar o legado errado |
| Fronteira | Licença, governança, donos por área | Quem pode o quê está escrito | Acesso por urgência |
| Homeostase | Métricas sempre em pares | Velocidade e estabilidade juntas | Métrica única virando ídolo |
| Aprendizagem | Post-mortem sem culpa vira constraint | Erro vira imunidade permanente | Erro vira culpa ou esquecimento |

Antídotos: dissenso registrado na spec, toda regra nasce com
condição de revisão, métricas em pares que se vigiam, e a decisão
final de produto continua humana. O framework propõe e impede;
não governa sozinho.

## A3. Papéis: Elephant, Goldfish, Demon

Fusão com o método Demon Elephant and Goldfish. O EEF diz **o quê**
(feature → constraint → spec → teste); os papéis dizem **como não
errar**:

- **Elephant lembra.** Recupera contexto antes de agir: spec do
  componente, constraints, evidências anteriores, skills relevantes.
  Não implementa durante o desenho.
- **Goldfish estranha.** Lê a spec em contexto fresco, sem o
  histórico da conversa, e ataca: regressão, permissão, experiência
  de uso, custo. Achado bloqueante aberto = não despacha. O mesmo
  ator não é Goldfish e executor na mesma fatia relevante.
- **Demon impede.** Admite ou barra: tier de risco, orçamento,
  fronteira de arquivos, regressões selecionadas pelo índice,
  supervisão anti-estagnação, fechamento só com prova.

Tiers proporcionais: **Lite** (correção pequena, sem cerimônia),
**Standard** (Goldfish antes do código), **Heavy** (proposta
escrita curta + aprovação humana antes da fila), **Emergency**
(restaura primeiro, registra depois, sem pular a prova).

Supervisão anti-estagnação é mecanismo do framework, não favor do
coordenador: processo sem avanço registrado em 5 minutos é sinal de
alerta; em 10 minutos, intervenção registrada — reorientar, reduzir
a fatia ou encerrar. Nenhum processo é despachado sem o pacote de
contexto/skills/constraints que o coordenador já tem; ninguém
aprende sozinho o que já se sabe.

## A4. As regras do núcleo

1. **Índice único.** Um só lugar lista specs, estado, consolidações,
   drift, dono e testes. Painel lê do índice; nenhum segundo índice
   nasce.
2. **Spec-on-touch (adoção gradual).** Tocou um componente, descreveu
   como ele é hoje a partir do código atual, registrou o delta,
   provou e atualizou índice no mesmo ciclo. Spec antiga que não
   bate com o sistema atual é atualizada — nunca se deforma o
   sistema para caber nela. Sem spec da área tocada, não despacha.
3. **Código + nome humano, sempre.** Código serve à indexação
   interna; para humano, nunca código sozinho — código acompanhado
   de nome curto e descritivo da feature. É campo obrigatório da
   spec e de todo relatório; relatório só com código é defeito de
   conformidade.
4. **Consolidado é sagrado.** Comportamento aprovado e consolidado
   é registrado com data e aprovador. Alterar exige decisão
   registrada de quem aprovou, no próprio diff da spec.
5. **Supersede explícito.** Regra nova não edita a antiga em
   silêncio: marca a antiga como substituída, com data e decisão.
   Histórico vira histórico de verdade.
6. **Matriz legível.** Uma linha por constraint: código, nome
   humano, spec, teste, estado binário, evidência. Seleção de
   regressão é por arquivos tocados → constraints → testes, não
   pela memória de quem executa.
7. **Prova no mesmo build.** Hash, teste e prova visual (quando há
   tela) do artefato entregue. Teste focal verde, log "pronto" ou
   captura solta não são aprovação.
8. **Gate barato e mecânico.** Um verificador (`egregore-check`)
   roda em segundos no fechamento da fatia e, havendo CI, no PR:
   arquivo tocado pertence a spec indexada ou a fatia cria a spec;
   spec tocada tem estado/evidência atualizados; nenhum link ou
   código quebrado no índice; constraint consolidada alterada exige
   decisão registrada; nenhuma spec/card sem nome humano. Falhou,
   a fatia não fecha.
9. **Nada de runtime paralelo.** O EEF é método + índice + gate
   sobre as ferramentas que o projeto já usa. Não cria fila, banco
   nem plataforma próprios.

## A5. Fluxo agradável (o caminho feliz)

1. Ideia ou defeito entra como feature curta: resultado para quem
   usa + perguntas difíceis.
2. Demon admite: tier, dono, orçamento, fora de escopo.
3. Elephant recupera: spec do componente (ou cria, descrevendo o
   código atual), constraints, evidências.
4. Goldfish lê frio e ataca (Standard em diante).
5. Fatia pequena, atrás de flag quando aplicável; verificador local
   em segundos.
6. Revisão pequena com dono da área; prova no mesmo build.
7. Entrega gradual com forma de desligar; evidência arquivada na
   spec; índice atualizado no mesmo ciclo.
8. Resíduo com prazo: flag removida, depreciado com contador, regra
   revisitada no sunset. Fechar é limpar.

Princípios de fluxo, traduzidos de práticas públicas de grandes
organizações sem copiar a escala delas:

- **Caminho pavimentado, não gaiola.** O caminho certo é o mais
  fácil: template de uma página, verificador rápido, exemplo vivo.
  Sair dele é permitido, registrando o porquê.
- **Observar antes de bloquear.** Regra nova primeiro anota
  (Evaluate), só bloqueia (Active) depois de provar que não é ruído.
- **Catraca no legado.** O existente entra com baseline conhecida;
  proibido é piorar. Cada fatia melhora o trecho que toca.
- **Lotes pequenos, integração cedo.** Mudança grande é mudança
  pequena repetida, cada fatia revisável, revertível e provada.
- **Proporcionalidade.** Lite não pede proposta formal; Heavy não
  passa sem leitura fria e aprovação. Processo mais caro que o
  risco também é defeito.
- **Decisão escrita, dissenso preservado.** Quem decidiu, por quê,
  o que foi rejeitado, quando revisitar — em arquivo.
- **Sem culpa, com consequência.** Post-mortem fecha o buraco do
  sistema com constraint/teste novo, nunca com punição.

## A6. Qualidade em camadas

- **Caracterização antes de alterar legado:** teste que fixa o
  comportamento atual (certo ou errado), revisado como código.
- **Pirâmide com fidelidade:** muitos testes pequenos e rápidos,
  poucos de sistema, contrato nas fronteiras, prova visual onde o
  usuário enxerga.
- **Fitness functions:** características arquiteturais viram
  checagem automática no verificador.
- **Cadeia de suprimento:** dependências fixadas e atualizadas em
  cadência agrupada, licença checada em Evaluate → Active,
  proveniência de release quando houver publicação.
- **Métricas em pares:** entrega (frequência, lead time, falha de
  mudança, recuperação) + experiência de quem desenvolve + saúde do
  método (A9). Métrica é diagnóstico, não prêmio nem punição.

## A7. Legado, migração e deprecação sem trauma

1. Inventariar e caracterizar: mapa, donos, uso real, testes de
   caracterização.
2. Costura antes da troca: fachada na frente do velho, comportamento
   zero muda no primeiro passo.
3. Novo ao lado, atrás de flag, comparável, com desligamento e
   volta sem redeploy.
4. Migrar em fatias por dono/área, automação idempotente, contador
   público de restantes.
5. Depreciar com prazo proporcional à estabilidade da superfície:
   experimental sai sem cerimônia; estável só sai com substituto,
   aviso prévio e caminho de migração testado.
6. Prevenir recaída: verificador barra uso novo do depreciado;
   apagar só com contador zerado — e apagar também é fatia com prova.
7. Uma versão por vez: atualizar em cadência pequena e contínua,
   não em salto traumático.

## A8. Adoção gradual: a escada

| Nível | Nome | Entrada mínima | Saída verificável |
|---|---|---|---|
| 0 | Inventário | Licença clara, README honesto, mapa de áreas/donos | Ninguém pergunta "o que é isso e de quem é" |
| 1 | Spec-on-touch | Índice único + spec ao tocar área | Área tocada tem spec antes do delta |
| 2 | Gates em Evaluate | Verificador anota drift e spec faltante | Ruído medido e baixo |
| 3 | Gates Active nas áreas quentes | Bloqueio só onde há spec e dono | Regressão de consolidado não entra |
| 4 | Caminho pavimentado | Templates, exemplos vivos, deprecação com contador | Componente novo nasce certo sem heroísmo |
| 5 | Governança madura | Multi-dono, auditoria, release com proveniência | Projeto sobrevive à saída de qualquer indivíduo |

Subir é decisão registrada com evidência; descer também é permitido
e honesto. Projeto solo vive bem no nível 1–2. O erro é fingir nível
que não tem, ou exigir nível 5 de quem está no 0 — a adoção morre.

## A9. Saúde do método

Contadores simples, revisados em cadência: drift aberto, cobertura
de spec nas áreas quentes, arquivos sem dono, restantes de cada
deprecação, falso-positivo dos gates, regressões que escaparam,
lead time e falha de mudança, tempo até a primeira fatia provada de
quem chega, e o par humano — quantas vezes foi preciso repetir uma
instrução já dada. Número sem decisão que ele alimenta sai do painel.

## A10. Negativos — o que o EEF não é

- Não é framework de runtime, fila, harness ou plataforma.
- Não exige modelo, agente, vendor ou linguagem específicos.
- Não é burocracia de aprovação: Lite continua Lite.
- Não promete qualidade por documento: sem teste, gate e evidência,
  spec é só intenção.
- Não é misticismo operacional: gate decide por constraint, teste e
  evidência.
- Não substitui julgamento de produto: consolidação é aceite
  humano registrado.
- Não contém correções, telas ou decisões de nenhum projeto que o
  adote. Isso vive nas specs daquele projeto, governadas pelo EEF.

## A11. Open source

- **Licença é decisão tomada cedo.** Proposta para o EEF em si:
  método, templates e verificador sob **Apache-2.0** (permissiva,
  com concessão de patentes; mesma família do Elephant-Goldfish da
  Google, com atribuição/NOTICE). Documentação sob CC-BY-4.0. Nome
  e marca são direito separado. Produtos que adotam o EEF têm
  licença própria, decidida à parte.
- **Contribuição de baixa fricção:** DCO como padrão, SPDX nos
  arquivos, NOTICE preservado.
- **Superfície pública mínima:** README (o que é / o que não é),
  CONTRIBUTING com caminho pavimentado de 15 minutos, SECURITY,
  CODE_OF_CONDUCT, donos por área, templates de issue/PR, changelog
  e política de deprecação.
- **Governança cresce com a comunidade:** mantenedor único →
  mantenedores por área com consenso preguiçoso → fundação quando
  neutralidade importar mais que velocidade. Autoridade conquistada
  por contribuição; decisão em público por padrão.

---


## Regra do commit revertível (Elias, 2026-12-20)
Toda alteração EEF nasce em commit pequeno, revisável e revertível:
verificar antes (testes + egregore-check), incluir no core o que for
regra do método (adaptador nunca guarda regra do núcleo), mensagem
código + nome humano. Reverter um commit nunca apaga spec/índice
consolidado; regressão de funcionalidade consolidada bloqueia merge.
