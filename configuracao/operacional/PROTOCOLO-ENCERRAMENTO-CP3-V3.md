# E05 / CP3 v3 — protocolo de encerramento escalável (modelo versionado)

## Finalidade e estatuto
Modelo permanente, reutilizável, não instância. Substitui-se a organização operacional do CP3, não o conteúdo do histórico nem os CP1–CP11. A sessão 9 é evidência de aprendizado, não limite nem destino desta revisão. Todos os chats de análise, crítica, revisão e integração devem ser **Instant**. Operações de código determinístico, GitHub, hashing, leitura, validação e transação são atos técnicos do coordenador, não chats de raciocínio alto. Não iniciar Work/Codex, abrir sessão ou alterar instância existente. Adoção condicionada à referência expressa à versão e ao plano de cada sessão.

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
- Extração local: posição/T/hash, candidatos identificados provisoriamente, classe FATO/RELATO/INTENÇÃO/HIPÓTESE/DECISÃO/EFEITO_CANDIDATO/CONTEXTO, citação literal (offsets e hashes derivados pelo coordenador), justificativa, vínculos e lacunas. Nenhum I, estado, efeito aplicado ou julgamento definitivo de novidade. Ausência explicitamente justificada. Candidatos de fragmento não certificam a posição central.
- Revisão: IDs de registros, parecer conforme/ajuste obrigatório/retido, evidência e motivo curto, exclusivamente divergências materiais. Revisor diferente, com bytes necessários anexados, conector selecionado antes de envio. Dividir resultados longos em grupos de até 25 IDs e revisar simultaneamente em chats distintos, cada grupo com comprovante; reconciliar todas as respostas antes de liberar L03. Não pedir 75 respostas detalhadas numa conversa única.
- Reconciliação: manter identidade provisória estável, chaves causais justificadas, pendências e referências cruzadas. Componentes por chaves comprovadas podem ser lidos em paralelo. Componentes grandes conservam sequência e contexto comum. Vínculos desconhecidos ou ambíguos não são automaticamente separados: a etapa global final resolve ou retém. Reduzir repetição de leitura: fases referenciais consomem ledger e consultam o original somente quando houver dúvida.
- Conclusão de cada etapa só após recibo verificado e lease liberada. Sem reexecutar efeitos se resposta estiver incerta. Nenhum chat pode operar sem autorização viva, fonte, gatilho, dependências, lock ou lease. Arquivar somente após recibo persistido.

## 3. Aceleração da coordenação
- Iniciar todas as tarefas elegíveis, dentro da capacidade global efetivamente homologada. Hoje a subida operacional autorizada é 8→16→24, sendo 24 condicionado a uma coorte real sem falhas; capacidade é lida do registro vivo, não declarada neste modelo. Não criar espera entre recortes independentes.
- Resposta terminal → validação determinística → revisão ou sucessor em fila. Meta operacional a medir: menos de 3 minutos da resposta à liberação/despacho quando houver vaga e fonte; não prometer eventos ou agendamento de 30 segundos se indisponível. Fallback de agenda existente, não nova agenda por modelo. Separar tempo de processamento do chat, tempo de fila, conferência técnica e espera de decisão.
- Se o conector não entregar ferramentas, fornecer o recorte previamente verificado e manter a tarefa/tentativa; registrar a limitação. Não forçar raciocínio alto nem criar worker duplicado.

## 4. Garantias do executor V3
Adoção autorizada para sessões novas (>=10). O executor V2 permanece intacto. O novo executor verifica um ato humano de plano CP3 completo, vinculado à campanha, sessão, CP2, índice, originais, versão e recortes; rejeita versão ou fonte divergente. A preparação L05 mantém o escritor oficial em ambiente isolado; L09 exige revisão independente real e verificável, vinculada ao candidato exato. L10 consolida pelo workflow técnico protegido após prova do artefato oficial, pai/base, bytes, blobs, recibo, ausência de efeitos e grupos de revisão. A publicação é fast-forward atômico, com selo técnico distinto de ato humano, seguida de L12. Decisões materiais exigem ato humano específico. O estado legado "approved" é somente compatibilidade estrutural do controle; a referência aponta ato técnico e não aceite do jogador. Antes do CP4 exige-se aceite final humano explícito validado pelo gate próprio. Nenhuma alteração de ficha, saldo ou mundo no CP3.

A revisão semântica em Instant é comprovada pela coordenação com recibo privado e hash; o workflow verifica a vinculação e a cobertura, não autentica sozinho a identidade de um chat. Se houver dúvida, ausência de evidência, conflito ou retorno incerto, reter e reconciliar sem repetir.
## 5. Critérios de homologação
- Testes de 1, 143, 200, 400, 1.000 mensagens; bytes e T exatos, 100% cobertura central única, fragmentos sem perda, fronteiras, falsos hashes, duplicidade, falsas citações e efeitos, ausência de autorização e retomada sem repetir.
- Verificar grafo e reducer real com capacidade homologada, sem antecipar L04 ou L05. Repetir usando a fonte CP2 aprovada somente em leitura, sem escrita no histórico. Medir tempos e qualidade em piloto de ponta a ponta com chats Instant antes de adoção. No executor novo, ensaiar falhas de versão/base/receipt, conflito de identidade, execução interrompida e autorização divergente; impedir publicação ou efeitos.
- Indicadores permanentes: central revisada/N, candidatos/pendências/causas, recortes e microtarefas concluídos, componentes abertos, lotes técnicos, tempo de resposta e espera do coordenador, tempo total, retries, amostras de divergências e aprovação final.
- Dados privados somente nos destinos autorizados; repositório Kanban público contém modelo e provas opacas. Nenhuma conversão de contexto em cobertura central, nenhuma deduplicação de fatos distintos sem prova, nenhuma mudança silenciosa de modelo em execução.

## Vinculação ao modelo
[README e evidências](README.md). O executor e suas provas são versionados no repositório da campanha. V2 preservado; primeira execução real V3 medida e supervisionada.


Normative adoption: cp3-v3-adocao.json. Model: https://github.com/renatoemydio/Kanban-Gepeto/tree/fad72dd42083be0d06040d9e009670fbf9312192/templates/trono/e05-v3. CI: https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/actions/runs/52851662107.
