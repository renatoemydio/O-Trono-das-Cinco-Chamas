# E05 — Registro cumulativo de alterações mecânicas por sessão

**Estado:** instrumento documental definitivo candidato, **não adotado**. Projeto 1f5b0631-cee3-42a1-aa4a-b7fb67453163. DEL-032/033; conteúdo original aprovado em [E03](REGISTRO-ALTERACOES-MECANICAS.md). Nenhuma interface, importação/exportação, JSON técnico, produtor, motor ou teste do Gerador integra esta revisão.

## Finalidade e proprietário
Documento Markdown humano, escrito e recuperável no Histórico da sessão somente após futura adoção e execução autorizada. Consolidar aquilo que CP4/5 apurarem e entregar em CP10; o documento registra fatos/alterações, **não altera a ficha**. Ficha 2.0 é autoridade mecânica e mantém sua revisão; Controle guarda vínculo e prova, nunca saldo paralelo; evidências do ocorrido permanecem no Histórico. Registro de sessão subsequente pode **referenciar** efeitos anteriores não conciliados; não recriar como novo lançamento.

## Contrato de produção
CP4: apurar, por causa, recursos, inventário, equipamento, magias, consumíveis, condições e diferenças com o estado canônico comprovado no corte, consultando a ficha só quando necessário e com vínculo/escopo/revisão. CP5: apurar XP **adquirido**, fonte, ND, participantes, regras, atribuição por personagem, recompensas de história, e efeitos dos companheiros; não calcular progressão obrigatoriamente nem decidir evolução de Aelar. CP10: entregar ao jogador o Markdown consolidado com referência aos resultados CP4/5 aceitos, corte e recibo efetivo, **sem aplicação**.

### Modelo obrigatório
1. Identidade: projeto UUID, sessão, corte ficcional, autoria e revisões do CP4/CP5; vínculo do personagem e última base válida quando pertinente.
2. Ocorrências novas: ID de causa/ocorrência, referências T/I, categoria, resultado factual ou mecânico, quantidade/unidade quando comprovada, regra e fontes/revisões, proprietário, estado de apuração/aplicação, dependências e pendências.
3. XP: adquirido **nesta** sessão por cada participante elegível, com base de cálculo/decisão, sem saldo cumulativo artificial, sem progressão automática; retificação de recompensa anterior cita e substitui causa original, nunca duplica crédito.
4. Quatro estados distintos: **comprovadamente aplicada** (com recibo/revisão), **apurada não aplicada**, **pendente de apuração** (faltam dados essenciais) e **aplicação incerta** (retorno sem prova). O estado histórico pode mudar apenas mediante evidência posterior, sem eliminar trilha.
5. Referências cumulativas: sessão e causa de cada efeito de sessões anteriores ainda não conciliado, último status provado e dependência. Não somar nem recreditar novamente.
6. Pendências de apuração separadas das de aplicação; indicar motivo, prova faltante, efeito dependente e próximo passo. A ausência de alterações precisa de declaração fundamentada.
7. Entrega CP10: referência de caminho e revisão/hash documental quando efetivamente verificado; comprovação de fornecimento ao jogador. Não condicionar CP10 à aplicação posterior da ficha, salvo se a lacuna comprometer a validade factual/mecânica essencial do próprio fechamento.

### Conciliação e segurança
Mesmo ID causal + alvo + evento não pode originar novo efeito por reimportação/reabertura, nem mesmo se o saldo coincidir. Sem comprovante, aplicação permanece pendente/incerta, nunca “realizada”; consequência histórica não substitui recibo da ficha. Regras vigentes de peso e valor unitário positivos requerem fonte/medição/estimativa fundamentada; não inventar zeros, preços, ouro ou peso. Uma ordem de anotar sem lançar é respeitada. O presente protocolo **não** define formato de intercâmbio, importador, exportador, validação de esquema, autorização do Gerador ou teste de integração.

### Caso fictício de verificação documental
|Causa|Categoria|Resultado|Estado|Prova|
|---|---|---|---|---|
|X1|XP|+100 XP adquirido, sem evolução decidida|Apurada não aplicada|CP5 fictício|
|X2|Recursos|−10 PO|Apurada não aplicada|CP4 fictício|
|X3|Inventário|+1 corda, dados unitários ainda por conferir|Pendente de apuração|CP4 fictício|
|X4|Consumível|−1 uso, já comprovado|Comprovadamente aplicada|Recibo fictício R4|
|X5|Equipamento|mudança relatada, gravação sem retorno|Aplicação incerta|CP4 fictício|

O efeito anterior S-ANT/X9 permanece **apenas referenciado**, não novo evento. Caso sintético demonstra distinção documental dos estados e ausência de saldo paralelo, **não comprova aplicação, importação, XP real ou Instant**.
