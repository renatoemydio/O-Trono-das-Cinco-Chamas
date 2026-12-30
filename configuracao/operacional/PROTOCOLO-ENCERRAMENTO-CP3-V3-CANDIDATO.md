# E05 / CP3 v3 — protocolo de encerramento escalável (candidato)

## Finalidade e estatuto
Modelo permanente, reutilizável, não instância. Substitui-se a organização operacional do CP3, não o conteúdo do histórico nem os CP1–CP11. A sessão 9 é evidência de aprendizado, não limite nem destino desta revisão. Todos os chats de análise, crítica, revisão e integração devem ser **Instant**. Operações de código determinístico, GitHub, hashing, leitura, validação e transação são atos técnicos do coordenador, não chats de raciocínio alto. Não iniciar Work/Codex, abrir sessão ou alterar instância existente. Adoção futura requer homologação e referência expressa à versão.

## 1. Entrada e cobertura
- CP2 aceito: identidade, original e índice canônicos, revisão, SHA-256 dos bytes e posição/T exatos. Fixar corte uma vez. Reutilizar a validação oficial de índice/registro T; o novo adaptador adicional confere bytes, offsets, hashes e cobertura.
- Planejar automaticamente 1..N, sem número fixo de microtarefas. Recortes centrais até 10 mensagens e 24 KiB UTF-8 por padrão; contextos de até 12 KiB com referências, offsets e hash para recuperar trecho omitido. Bytes são uma heurística de carga, não limite de tokens certificado. Mensagem longa é dividida em fragmentos de bytes válidos UTF-8 e posições só contam após integração de todos os fragmentos. Contexto nunca conta duas vezes.
- Planos de análise até 64 posições por macrolote; não limitar número de lotes por conveniência. Limite técnico atual de 99 lotes do executor: rejeitar explicitamente plano excedente e reestruturar sem truncar. Não confundir as 3 fases referenciais com novas mensagens.
- Toda posição recebe classificação explícita, inclusive ausência de ocorrência ou pendência. As referências causais distantes necessárias são recuperáveis; uma falta de contexto jamais autoriza concluir fato, novidade ou continuidade.

## 2. Fluxo de trabalho (6 fases)
| Fase | Método | Dependência |
|---|---|---|
| A - fonte/manifesto | Determinístico, índice e recortes preparados uma vez | CP2 aceito |
| B - extração | Instant por recorte (ou fragmento); resultado provisório | A; todos os recortes locais elegíveis |
| C - validação | Código checa posição/T/hash, citações literais, duplicidade, cobertura; revisores Instant distintos com lotes de até 25 registros | Cada B, sem esperar o conjunto |
| D - reconciliação | Ledger compacto, grupos de causas com chaves comprovadas; grupos diferentes podem ser examinados em paralelo; grupos conectados subdivididos sequencialmente | C relevante + fronteiras; fechamento causal global e precedência canônica preservados |
| E - pacote/controle | Executor protegido; validação automática de entrada, escopo, arquivos, pai, blobs, recibo; revisão semântica Instant focalizada | D e recibos predecessores exigidos |
| F - auditoria/CP3-04 | Reconciliação referencial, auditoria de identidade, consolidação e cobertura global; aceite formal CP3 antes de CP4 | Integridade dos recibos e resultado integral |

### Contratos dos trabalhadores
- Extração local: posição/T/hash, candidatos identificados provisoriamente, classe FATO/RELATO/INTENÇÃO/HIPÓTESE/DECISÃO/EFEITO_CANDIDATO/CONTEXTO, citação literal + offsets relativos, justificativa, vínculos e lacunas. Nenhum I, estado, efeito aplicado ou julgamento definitivo de novidade. Ausência explicitamente justificada. Candidatos de fragmento não certificam a posição central.
- Revisão: IDs de registros, parecer conforme/ajuste obrigatório/retido, evidência e motivo curto, exclusivamente divergências materiais. Revisor diferente, com bytes necessários anexados, conector selecionado antes de envio. Dividir resultados longos em grupos de até 25 IDs e revisar simultaneamente em chats distintos, cada grupo com comprovante; reconciliar todas as respostas antes de liberar L03. Não pedir 75 respostas detalhadas numa conversa única.
- Reconciliação: manter identidade provisória estável, chaves causais justificadas, pendências e referências cruzadas. Componentes por chaves comprovadas podem ser lidos em paralelo. Componentes grandes conservam sequência e contexto comum. Vínculos desconhecidos ou ambíguos não são automaticamente separados: a etapa global final resolve ou retém. Reduzir repetição de leitura: fases referenciais consomem ledger e consultam o original somente quando houver dúvida.
- Conclusão de cada etapa só após recibo verificado e lease liberada. Sem reexecutar efeitos se resposta estiver incerta. Nenhum chat pode operar sem autorização viva, fonte, gatilho, dependências, lock ou lease. Arquivar somente após recibo persistido.

## 3. Aceleração da coordenação
- Iniciar todas as tarefas elegíveis, dentro da capacidade global efetivamente homologada. Hoje a subida operacional autorizada é 8→16→24, sendo 24 condicionado a uma coorte real sem falhas; capacidade é lida do registro vivo, não declarada neste modelo. Não criar espera entre recortes independentes.
- Resposta terminal → validação determinística → revisão ou sucessor em fila. Meta operacional a medir: menos de 3 minutos da resposta à liberação/despacho quando houver vaga e fonte; não prometer eventos ou agendamento de 30 segundos se indisponível. Fallback de agenda existente, não nova agenda por modelo. Separar tempo de processamento do chat, tempo de fila, conferência técnica e espera de decisão.
- Se o conector não entregar ferramentas, fornecer o recorte previamente verificado e manter a tarefa/tentativa; registrar a limitação. Não forçar raciocínio alto nem criar worker duplicado.

## 4. Garantias e limite atual do escritor
O planejador implementado usa o reducer global e o executor V2 compatíveis: L04 causal, L05 preparação oficial, L09 validação independente, L10 escrita protegida e L12 releitura permanecem na cadeia de cada macrolote. Não forjar GITHUB_ACTOR ou aceite humano. Recibo técnico, aceite pessoal e autorização de efeito são distintos. O modelo não altera o workflow V2 nem dispensa o ato que ele efetivamente exige. Nunca misturar efeitos de ficha ou mundo ao CP3.

**Migração normativa proposta para a versão definitiva:** autorização expressa do jogador para o plano CP3 completo, vinculada a CP2, índice, corte, versão e escopo; autorização separada, quando houver mudança material/reserva de competência. Todos os lotes têm verificação técnica distinta e encadeada, com base/pai e recibo do lote anterior, mas nenhuma aprovação humana administrativa por conveniência. Manter o aceite formal consolidado de CP3 antes de CP4. Para isso o executor protegido precisa reconhecer um novo tipo de ato de plano e recibo técnico verificável (não atribuído ao jogador). Alterar e testar provas.py, cobertura.py, controle.py, contratos/pedido, workflow e publicador em versão separada; não remover verificações, não alterar V2 nem aceitar uma declaração do coordenador como prova independente. A política de aceites excepcionalmente reservados deve permanecer. Até homologação, usar exigências V2 intactas. O planejador v3 candidato já acelera recortes e revisões sem essa migração; a mudança de autoridade do executor é etapa de implementação ainda não homologada.

## 5. Critérios de homologação
- Testes de 1, 143, 200, 400, 1.000 mensagens; bytes e T exatos, 100% cobertura central única, fragmentos sem perda, fronteiras, falsos hashes, duplicidade, falsas citações e efeitos, ausência de autorização e retomada sem repetir.
- Verificar grafo e reducer real com capacidade homologada, sem antecipar L04 ou L05. Repetir usando a fonte CP2 aprovada somente em leitura, sem escrita no histórico. Medir tempos e qualidade em piloto de ponta a ponta com chats Instant antes de adoção. No executor novo, ensaiar falhas de versão/base/receipt, conflito de identidade, execução interrompida e autorização divergente; impedir publicação ou efeitos.
- Indicadores permanentes: central revisada/N, candidatos/pendências/causas, recortes e microtarefas concluídos, componentes abertos, lotes técnicos, tempo de resposta e espera do coordenador, tempo total, retries, amostras de divergências e aprovação final.
- Dados privados somente nos destinos autorizados; repositório Kanban público contém modelo e provas opacas. Nenhuma conversão de contexto em cobertura central, nenhuma deduplicação de fatos distintos sem prova, nenhuma mudança silenciosa de modelo em execução.

## Vinculação ao modelo Kanban
Implementação candidata do planejador e testes: https://github.com/renatoemydio/Kanban-Gepeto/tree/3cb44ae26e2954d5cc8c9e3a4863a961af83f192/templates/trono/e05-v3 .
A norma E05 vigente, o original adotado, todas as aprovações de sessão e o executor V2 permanecem intactos. Este documento não altera a autoridade de qualquer ato e não autoriza a migração da sessão 9. A promoção da revisão dependerá da homologação funcional do novo fluxo, versão do executor, ensaios positivos/negativos e publicação do recibo normativo correspondente.
