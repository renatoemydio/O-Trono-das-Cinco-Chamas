# E05 — Contratos operacionais de microtarefas (definitivo candidato)

**Não adotado.** Campanha 1f5b0631-cee3-42a1-aa4a-b7fb67453163. Reutiliza [contrato comum](E05-PROTOCOLO-COMUM-DEFINITIVO.md), sem repetir suas cláusulas. Fundamento DEL-025, contratos originais D01 §24, matriz E01 §29, DEL-032/033.

## Contrato obrigatório por operação
Entrada: campanha, sessão e corte válidos, ato/CP autorizado, fonte e revisão de origem, proprietário, saída verificada da operação antecedente e dependências causais. Corpo: uma operação delimitada e seu intervalo/lote; registros de fonte/causa; critério verificável. Saída: resultado, cobertura, prova e revisão, pendência e próxima operação, persistência/releitura antes de avanço de marco. Se a saída for histórica/protegida, aplicar contratos do proprietário, não apenas este contrato administrativo. Operações independentes podem ser divididas; efeitos dependentes não se separam artificialmente. A coluna “critério” vale por operação, na mesma ordem das ações. A contagem abaixo é uma tipologia, não número fixo de operações nem limite de lote.

|CP|Entradas específicas|Operações-tipo em sequência|Saída e critério de aceitação técnica|
|---|---|---|---|
|1|Original, identidade e comando finalizar|1 confirmar corte; 2 conferir autoria/ordem/anexos; 3 preservar original/manifesto; 4 reler|Identidade, anomalias, bytes/versão e integridade efetivamente provados|
|2|CP1 aceito, original, Controle|1 segmentar; 2 conciliar IDs; 3 atribuir novos legitimamente; 4 auditar intervalos|T, autoria/posição, intervalos completos, sem duplicação|
|3|CP2 aceito, T, original|1 buscar candidatos; 2 conciliar causas; 3 consolidar I; 4 auditar|I vinculadas a T, fato/relato/hipótese separados, cobertura integral|
|4|CP3 aceito, I/T, ficha quando necessária|1 vínculo/base; 2 recuperar causas; 3 apurar categorias; 4 conciliar aplicado/pendente; 5 validar itens; 6 consolidar|Deltas e causas com prova; quatro estados; só Markdown; nenhuma ficha escrita|
|5|CP4 aceito, feitos/regras/grupo|1 feitos; 2 ND/participantes; 3 calcular XP; 4 decisões declaradas; 5 companheiros; 6 conciliar|XP adquirido segundo LM3.5, sem evolução obrigatória, sem duplicar|
|6|CP5 aceito, I e registros afetados|1 consequências; 2 proprietários; 3 bases; 4 escritas autorizadas; 5 CP11 devido; 6 auditar|Causas, efeitos, revisões relidas e corte preservado|
|7|CP6 aceito, conjunto fechado|1 delimitar; 2 manifesto; 3 cópia; 4 armazenamento; 5 verificação|Integridade integral da cópia no Drive e procedência|
|8|CP7 aceito, provas CP1–7|1 aceites; 2 integridade/cobertura; 3 mecânica; 4 consequências; 5 cópia independente; 6 parecer|Conformidade efetivamente testada, ressalvas/impedimentos delimitados|
|9|CP8 aceito, situação e corte|1 situação; 2 dependências; 3 publicar marco|Marco narrativo relido, pendências/alcance comprovados|
|10|CP9 aceito, registros mecânicos|1 reunir provas; 2 Markdown/registro; 3 proposta e aceite final; 4 publicar recibo; 5 reler/entregar|Não confundir aceite proposto com concedido; efetivo só após releitura|
|11.A|CP10 efetivo + autorização posterior|1 corte; 2 Núcleos; 3 tarefas/eventos; 4 CP6; 5 gatilhos; 6 fila|Inventário cruzado completo, estados e dependências|
|11.B|Fila A e fontes de processos|1 base; 2 intervalo; 3 agentes/meios; 4 impedimentos; 5 arbitrar; 6 efeitos; 7 verificar|Consequência causal até o corte, ou permanência justificada|
|11.C|A/B e contratos/eventos|1 termos; 2 condições; 3 arbitrar; 4 eventos; 5 ocorrência; 6 transmissão; 7 integrar|Compromisso/evento e conhecimento corretos, sem presunções|
|11.D|A–C, CP6/9 e Horizonte|1 conciliar CP6; 2 identificar restante; 3 oportunidade; 4 integrar; 5 horizonte; 6 encaminhar; 7 verificar|Não duplicação, oportunidades, dependências e releituras|

**Tipologia:** 76 operações-tipo preliminares. Lotes e subdivisões reais são condicionados ao contexto, cobertura, integridade e autorizações; a contagem não cria 76 aceites. CP11.A–D são partes do mesmo ato posterior autorizado, não quatro novos CP.

## Critérios de conclusão e transição
Concluído somente se fonte/revisão, autorização, cobertura (inclusive nenhuma alteração justificada), regra, causa/efeito, proprietário, persistência e releitura pertinentes estiverem demonstrados; cenário fictício só prova lógica no seu alcance. Um resultado parcial ou retorno incerto não libera dependente. Ressalva não impeditiva deve registrar motivo e alcance, nunca substituir verificação essencial. Quando houver divergência, reabrir só a unidade afetada e seus dependentes materiais, sem repetir efeitos válidos. Última unidade do CP apresenta prova e solicita aceite humano subsequente; CP10 encerra somente após aceite final + efetivação. Situações sobre insuficiência de preparação, conhecimento narrativo, vínculo da ficha e CP11 seguem contrato comum e instrumentos específicos.

## Controle adversarial mínimo
Verificar obrigatoriamente: ausência/revogação de aceite; mensagens duplicadas; candidato I que confunde hipótese e fato; compra sem pagamento provado; XP duplo; aplicação mecânica incerta; divergência de base; interrupção depois da escrita e antes do marco; retorno incerto; autorizações CP10/CP11; cópia incompleta; conhecimento inacessível ao personagem; retomada de outra conversa; conflito de revisão. Testar resultados sem produzir efeitos reais durante homologação. Não simular falha de serviço e depois chamá-la de falha observada.
