# E04 — Ensaio funcional controlado de encerramento CP1–CP11 (somente ficção de teste)

**Projeto:** O Trono das Cinco Chamas [RPG]; UUID `1f5b0631-cee3-42a1-aa4a-b7fb67453163`. **Data documental:** 26/12/2026. **Status:** instrumento de prova administrativa, não adotado. **Caso:** `E04-FIC-01`, *não é uma sessão*, personagem sintético `PERSONAGEM-TESTE`. **Sem História, Ficha, Drive, Núcleos reais, relógio, controle de IDs reais ou qualquer efeito de jogo**. Não existe crédito real, dado rolado ou aceite humano de CP. DEL-012 (escrita administrativa), DEL-032 e DEL-033. Provas históricas válidas E04 lotes 1–18 e P049 lote 17 reutilizadas, sem repetição.

## 1. Contrato, corte e fonte de teste

- Origem do ensaio: texto abaixo, inteiramente fictício. Não se confunde com original de sessão de jogador. Corte artificial `FIC-2026-12-26`. Autoria: artefato de teste, não intervenção narrativa.
- Fonte inventada única, com quatro mensagens de teste sequenciais e completas, sem mídia e sem alegação de captura automática:
  - `M01` (jogador fictício): "Compro uma corda por 10 PO e guardo no saco." 
  - `M02` (mestre fictício): "O mercador entrega a corda e recebe 10 PO."
  - `M03` (mestre fictício): "O grupo de dois participantes superou um desafio; cada personagem tem 100 XP apurados neste exemplo, por estipulação fictícia, sem cálculo de ND."
  - `M04` (jogador fictício): "Encerramos o relato neste ponto."
- O exemplo de 100 XP **não certifica fórmula de D&D 3.5**. Em jogo real, CP5 exige ND, participantes, regras, nível e prova; sem esses dados, bloquearia apuração matemática. Aqui apenas testamos registro e transmissão de um valor de teste explicitamente estipulado.
- Anexo de continuidade: `FIC-ANT-01`, causa prévia `C-ANT`, item fictício ainda pendente, sem repetir a alteração. Causa de aquisição `C-CORDA`, XP `C-XP`.
- Fonte material real de procedimento: candidatos normalizados, registro E03 `REGISTRO-ALTERACOES-MECANICAS.md` blob `4bb509a26af44e827138705b1da22ef704debe00`, DEL-032/033, E04 lotes 1–18. Somente verificações administrativas do ensaio são realizadas no GitHub, não os instrumentos protegidos da campanha.
- Contrato de unidades: registrar identidade, corte, fase/CP, autorização fictícia, entradas, cobertura, saída e estado; persistir e reler a saída antes de avançar para a próxima unidade; os aceites marcados `SIMULADO` só habilitam a transição dentro do objeto fictício.

## 2. Execução por microtarefas / saídas do ensaio

|Unidade|Entrada delimitada e ação|Saída fictícia observável|Transição|
|---|---|---|---|
|CP1.1–1.4|M01–M04, início/fim e autoria; delimitar quatro mensagens e conferir anomalias|Original acima imutável por este caso, quatro mensagens, nenhuma imagem; manifesto lógico de quatro itens|Aceite CP1 `SIMULADO`|
|CP2.1–2.4|Somente M01–M04; indexar ordem física e autor|T-F01→M01, T-F02→M02, T-F03→M03, T-F04→M04; contagem 4/4, IDs exclusivos do ensaio|Aceite CP2 `SIMULADO`|
|CP3.1–3.4|T-F01–04; confrontar ação, resultado e interpretação|I-F01 aquisição entregue: T-F01+F02, causa C-CORDA; I-F02 desafio relatado/XP estipulado: T-F03, causa C-XP; M04 corte; 4/4 T cobertos, nenhuma I sem T; dois eventos, não três duplicados|Aceite CP3 `SIMULADO`|
|CP4.1–4.6|Somente I-F01, C-CORDA e prova T-F02; base de ficha real **não consultada**|Duas alterações documentais **não aplicadas**: +1 corda, −10 PO (mesma causa; grupo ligado). Peso/valor de item ativo e existência de fundos não demonstrados; **condição pendente que impede validar efeito real**, não completar por imaginação|Aceite CP4 `SIMULADO` com ressalva explicitada|
|CP5.1–5.6|I-F02 e estipulação de 100 XP|100 XP **adquiridos ficticiamente**, não aplicados; fonte T-F03; sem progressão, nível, atributo ou talento; nenhum segundo crédito; falta regra/ND impede apuração real|Aceite CP5 `SIMULADO`|
|CP6.1–6.6|I-F01/F02 e CP4/5|Consequência fictícia descrita uma vez: corda entregue, desafio relatado; encaminhamento eventual a processos; sem gravação nos proprietários reais|Aceite CP6 `SIMULADO`|
|CP7.1–7.5|Corte artificial, texto de teste e resultados CP1–6|Manifesto lógico finito com referências ao texto e às saídas acima; **nenhum ZIP ou transferência ao Drive**. Falta de backup efetivo marcada explicitamente como **não demonstrada**|Aceite CP7 `SIMULADO`, não prova operacional de cópia|
|CP8.1–8.6|Confrontar CP1–7, T/I/cause e estados|4 T, 2 I, 2 causas, 3 alterações novas (inclui XP), 1 referência anterior; nenhuma causa duplamente creditada; verificar que CP7 não tem prova de mídia/ZIP, portanto não emitir homologação real de integridade|Aceite CP8 `SIMULADO` com impedimento de prova externa|
|CP9.1–9.3|M04, corte, situação fictícia e pendências|Marco de retomada fictício: instante FIC-2026-12-26, participante em posse da corda somente no enredo de teste; aplicação mecânica pendente; próximo ato inexistente; sem mudança no mundo|Aceite CP9 `SIMULADO`|
|CP10.1–10.5|CP1–9, registro humano e prova de CP7 não executada|Proposta documental abaixo e aceite final `SIMULADO`. **Não há recibo efetivo de sessão nem CP10 real**; somente produto administrativo E04 persistido/releito neste caminho. CP10 fictício 'efetivo' é uma condição de cenário, não escrita protegida|Aceite CP10 `SIMULADO`; cenário artificial encerrado|
|CP11.A–D|Condição fictícia: CP10 hipoteticamente efetivo e **autorização posterior `SIMULADA` distinta**|Inventário fictício: nenhum Núcleo ativo, nenhuma tarefa externa informada; ausência condicionada às fontes do ensaio; não atribuir inatividade ao mundo real, não arbitrar relógio ou rolamento; nenhuma repetição de CP6|Autorização CP11 `SIMULADA`, isolada do CP10|

**Contabilidade de cobertura do ensaio:** quatro mensagens fonte, quatro identidades T, duas ocorrências I, duas causas novas (C-CORDA agrupa dois efeitos; C-XP um), três alterações novas e uma referência anterior. Entradas sem identificação: 0. Itens novos com fonte T: 3/3. Este número não avalia os 425 T/59 I históricos nem substitui auditoria real.

## 3. Registro mecânico cumulativo do caso (E03/DEL-033)

|Causa (não duplicável)|Alvo e categoria|Alteração do ensaio|Fonte|Estado|
|---|---|---|---|---|
|C-CORDA|PERSONAGEM-TESTE / inventário|+1 corda (peso não demonstrado)|I-F01, T-F01/F02|Apurada ficticiamente, não aplicada|
|C-CORDA|PERSONAGEM-TESTE / finanças|−10 PO (saldo não demonstrado)|I-F01, T-F01/F02|Apurada ficticiamente, não aplicada|
|C-XP|PERSONAGEM-TESTE / XP|+100 XP fictícios|I-F02, T-F03; sem validação ND|Apurada ficticiamente, não aplicada|

**Continuidade cumulativa:** `FIC-ANT-01/C-ANT` permanece referenciada como pendente de conciliação; não é novo efeito e não compõe as três linhas. Conciliação futura exigiria documento de aplicação no proprietário legítimo. Nenhuma progressão de nível é calculada, nenhuma ficha é aberta e nenhum saldo paralelo é produzido. Caso a aplicação de `C-CORDA` fosse incerta, os dois efeitos permanecem no mesmo grupo de dependência e nenhum pode ser reaplicado por suposição.

## 4. Provas de controle de transições e falhas (aplicação manual ao caso)

|Cenário inserido no ensaio|Resposta candidata e resultado manual|Natureza|
|---|---|---|
|CP3 antes do aceite CP2|Recusado; simulação prossegue só após marca fictícia inequívoca|Ensaio de estado|
|Comando "Continue" após CP4, sem aceite CP4|Bloqueio de CP5; comando genérico não é aceite|Ensaio de estado|
|Aceite CP10 sem registro efetivo|Não habilita CP11; conserva CP10 pendente de efetivação|Ensaio de estado|
|CP11 sem autorização posterior específica|Bloqueio; aceite CP10 não se transmite|Ensaio de estado|
|Réplica de C-XP em nova etapa|Reconhecer mesmo alvo/causa e recusar crédito duplicado|Conciliação sem escrita real|
|C-CORDA reaparece sob novo ID documental|Comparar causa, alvo e provas; não duplicar aquisição/despesa|Conciliação sem escrita real|
|Falha de escrita antes de resposta|Consultar destino, revisão e conteúdo antes de decidir repetição|Simulação de falha; não houve falha induzida|
|Resposta de escrita incerta mas bytes já existem|Reusar resultado e atualizar marco apenas; não escrever duplicado|Simulação de falha; não houve resposta incerta induzida|
|Revisão concorrente modifica premissa|Conter unidade dependente, reler e revalidar aceite material; independentes prosseguem|Simulação de conflito, não concorrência induzida|
|Fonte indispensável de regra/ND ausente|Não calcular XP real nem declarar fórmula validada; preservar valor fictício como estipulação|Caso executado documentalmente|
|CP7 sem ZIP/mídia real|Não homologar cópia real; prova histórica da Sessão 7 reutilizada somente no escopo próprio|Caso executado documentalmente|
|Reabertura do CP6 durante CP11|Negada; CP11 considera somente processos posteriores ainda devidos|Ensaio de estado|
|Marco antigo com resultado novo relido|Priorizar resultado proprietariamente verificado e recuperar marco; não refazer resultado|Ensaio de retomada, não outra conversa|

Este teste cobre **decisões e transições em documentos**; não valida falhas de rede, atomicidade de serviço, integridade de ZIP, indexador automático, hash externo nem compatibilidade do Gerador. Não foi criado sistema de software.

## 5. I419/I423: preservação como testes de fidelidade, sem alteração histórica

- I419, T2392/T2404: a escada já era visível, e a busca não revela passagem secreta; a reformulação narrativa incompatível deve ser sinalizada à autoridade do Histórico, **sem editar o registro na E04**.
- I423, T2448–2450: Operar Mecanismo com adaga improvisada, `11+10=21` contra CD20, abre sem dano; descrever como arrombamento por força é incorreto. Preservar achado para E05, **sem reescrever a ocorrência histórica**.
- Os dois são controles de distinção entre fonte primária, resumo histórico e versão candidata de interpretação, não acréscimos ficcionais.

## 6. Limites de validade e próximo estado

A prova nova consiste na especificação e na execução manual das transições fictícias, com dados explícitos e saídas verificáveis neste documento; publicação/releitura comprova **persistência administrativa no GitHub**, não automatização da sessão. Reuso legítimo: E04 lotes 1–18, P049 independente documental, CP1–CP11 da Sessão 7 no alcance já qualificado. Não repetir P049, hashes históricos, ZIP, imagens ou contagens históricas.

**A E04 só terá demonstração funcional delimitada**, não execução integral protegida de CP1–CP11, não certificação independente do modelo Instant e não prova de integração. A avaliação de P048 deve distinguir esse alcance e seus critérios expressos. A E05 permanece etapa separada, não autorizada por este caso, e o protocolo não está adotado.

## 7. Teste funcional complementar de recuperação e persistência verificável (E04-FIC-02)

**Operação real nesta frente:** leitura de `E04-FIC-01` em `main`, blob `19c13aaf979812975e74ed855fb32ba14517edd1`, após publicação no commit `f8612063a3c7dff73360c950cc4ee547be1f1fab`. A fonte foi recuperada **do GitHub**, e não reconstruída da memória. Retomada pela chave `E04-FIC-01`, preservando as identidades `M01–M04`, `T-F01–T-F04`, `I-F01/I-F02` e causas `C-CORDA/C-XP`. Prova independente P049 já existente não foi repetida; esta leitura não constitui uma nova conversa.

**Recuperação seletiva observada:** arquivo de prova E04-FIC-01 e respectivo registro de E03, sem nova leitura da transcrição da Sessão 7, sem acesso ao Gerador/Drive ou aos 14 anexos. Para confirmar o registro: 4 mensagens, 4 T, 2 I, 2 causas, 3 alterações novas e 1 referência de sessão fictícia anterior; XP estipulado 100, não progressão. Escopo de cobertura é exclusivamente este exemplo, sem inferir cobertura da sessão histórica.

**Cenário de retorno incerto e marco atrasado:** dado hipotético um resultado gravado no GitHub sem confirmação recebida pelo solicitante, consulta à versão atual acima mostra conteúdo e blob existentes; a decisão operacional correta é **não repetir a criação**, apenas referenciar o blob no marco administrativo posterior. A consulta foi real, mas a perda de resposta foi simulada; não ocorreu falha de rede induzida.

**Aceites:** todos os `SIMULADO` permanecem representações de estado no cenário. A leitura posterior não cria aceite humano real nem altera a autorização CP11. **Término:** a recuperação seletiva e a releitura dos bytes do documento foram verificadas nesta frente; isso não demonstra a autonomia integral de CP1–CP11 no modo Instant.
