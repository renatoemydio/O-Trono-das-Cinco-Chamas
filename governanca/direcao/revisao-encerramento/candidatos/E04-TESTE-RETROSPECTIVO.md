# E04 — Teste retrospectivo controlado
Estado parcial. DEL-032/033. Campanha 1f5b0631-cee3-42a1-aa4a-b7fb67453163. Referência SES-000007; sem efeitos reais.
## Lote 1 — recuperação
Árvore main não truncada, 13 blobs no diretório da sessão. Doze leituras bem-sucedidas, mais duas releituras seletivas. Original.md 363846 bytes ainda não recuperado neste teste. Inventário não equivale a cobertura integral.
|Documento|Blob|Bytes na árvore|
|---|---|---:|
|SESSAO.md|ae6ad364b90f76f40d9560f419f1dd4919d092d4|18711|
|transcricoes/cp1-01/importacao.json|07b50d182e87f537f9f2c477720404179ed66ffb|921|
|OCORRENCIAS.md|16dbceb193ae627dd42864512e6298643f6f8042|40144|
|CONFERENCIA-FICHA-CP4.md|ed80b84a08db5be38c0fd6260196419669a4f3ba|10048|
|CONCILIACAO-FICHA-CP5.md|9f3641ea01c896a7b9483a5040b11a3450d07b18|12347|
|CONSEQUENCIAS-CP6.md|6417ce1be449ae6d91eb5742d05566149d1256e4|9522|
|COPIA-CP7.md|c5e5ec7310ed18f6b4f7a21ca9aff70ef5be92fa|3568|
|AUDITORIA-CP8.md|c36c1a29c042a0f8b1b34036854a043c455967b8|13374|
|MARCO-RETOMADA-CP9.md|424c19b3dbd7cd140367f49791b5137e62309ed8|9814|
|PROPOSTA-RECIBO-CP10.md|e442d09b201276f7e3631a44fa3730059e57f276|9114|
|RECIBO-ENCERRAMENTO-CP10.md|4ed8097f04c0ac8723eea709652941a3f7e67fd8|9261|
|CONTINUIDADE-TEMPORAL-CP11.md|4059ff82999477c382cdf2a9f78cc2fb93f903a0|11745|
CP5 revisão 07-X01 aprovada somente para anotação: 5760 + 300 = 6060 XP de Aelar, não crédito novo. CP10 efetivo e CP11 posterior autorizado confirmados em SESSAO.md. Corte preservado. Não certifica saldo atual.
Métricas: 1 consulta árvore, 14 leituras históricas concluídas, sem erro observado neste lote. Bytes são tamanhos da árvore, não tokens nem tráfego medido. Duração não medida. Verificação integral da transcrição, cobertura causal, cópia e testes adversariais ainda pendentes.
## Próximo lote
Recuperar contratos pertinentes e verificar cobertura CP1–3 por intervalos, conciliação CP4–6, integridade CP7–8, CP9–11 e casos de falha em ambiente documental isolado. Não repetir efeitos. P048 aberta. P049 exige conversa realmente independente; não simular sua ocorrência. Retomar pelo presente registro e RETOMADA.md.

## Lote 2 — indexação estrutural CP1–3
Original recuperado blob cafda0dff239b4bc37d1cda057043785bf0ca0c4, 354370 caracteres JS; árvore e importação declaram 363846 bytes. SHA256 declarado 59a433811c9e286ce898abf2eb0426e07a8c6a26d7dc5e2308121fbdd5d5b0ca, não recalculado. Duas leituras do original, uma de ocorrências e uma do recibo de importação, todas concluídas. Contagem determinística por cabeçalhos Markdown: 425 mensagens (213 prompts, 212 respostas), 59 ocorrências I-000389 a I-000447. Intervalos sem lacuna: 1–50 (50915 caracteres), 51–100 (76182), 101–150 (50854), 151–200 (34279), 201–250 (17373), 251–300 (26699), 301–350 (51573), 351–400 (26591), 401–425 (19493). Contagem estrutural não demonstra cobertura semântica; não se presume conferência causal de cada mensagem. Próximo lote: conferir relações T/ocorrências, apuração CP4–6, prova CP7–8 e limites CP9–11; depois casos adversariais e retomada independente. P048/P049 abertas.

## Lote 3 — cobertura referencial e conciliação documental
13 leituras históricas concluídas neste lote. Contagem independente: 431 referências T, 425 IDs únicos consecutivos 2191–2615, nenhuma lacuna, nenhuma das 59 ocorrências sem referência. Original 9216 linhas. Seis referências excedentes não são prova de efeito duplicado. Cobertura referencial confirmada; cobertura semântica integral ainda não demonstrada. SESSAO registra 22 inversões de timestamp e dois prompts quase idênticos preservados, 19 referências de imagem (14 anexos) sem bytes: preservar ordem física, não inferir duplicação ou completude de mídia.
CP4: prova histórica de revisão 279→280 e oito correções; não repetir nem certificar saldo presente. CP5/CP6: 07-X01 substitui 3180 por 6060 XP (5760+300), cinco participantes, anotação apenas; não aplicar diferença ou somar versões. CP6 ressalva detectada depois do aceite CP5, correção localizada sem reabrir toda a sessão. CP7/8: evidência histórica de 818 entradas, 2210 referências, 15 revisões, ZIP 1445172 bytes; não foi relido ZIP do Drive nem recalculado hash nesta bateria. CP9/10/11: corte I-000447/T-002615, 23 Nightal 1372 CV 8h; proposta distinta de recibo efetivo, autorização posterior CP11, sem novo tempo. CP11 registra cruzamento de quatro núcleos e fontes; não reexecutar processos. Provas nos blobs do lote 1, todos coincidentes nesta releitura. Não há verificação independente integral de cada fonte primária, manifesto ou arbitragem nesta etapa. Próximo: teste adversarial documental e cobertura semântica segmentada, prova de cópia e retomada independente. P048/P049 abertas.

## Lote 4 — integridade externa e início da conferência semântica
Drive metadata do ZIP 1TimABjnGJthfcUHkj5W7IABkcBt46x3d: pasta 10cEcJReTfAbkGvLQiK3p0d8vy3bnO80p, tamanho 1445172, MD5 2ab664b8786bc22bb03f7fb72a038741 e SHA256 2116de9696031b31d48959121516d0c1de9dc91e2ebf8e717a5c3f47a1fd2043 coincidem com CP7. Integridade externa corroborada por metadados atuais; não descompactado novamente, não afirmar auditoria interna independente.
Conferência semântica inicial I-000389–394: recortes finais das mensagens vinculadas sustentam retomada sem contratação, oferta distinta de compra, voo de prova, pagamento declarado, audiência e orientação sem concessão automática. I-000392 distingue relato de aplicação de prova mecânica. I-000391 vínculo entendido como relação narrativa, não aquisição de benefício mecânico. Recortes não equivalem à leitura integral; 6 de 59 ocorrências examinadas parcialmente, nenhuma divergência material identificada nesses recortes. Próximo: leitura integral por ocorrência e intervalos, demais 53 ocorrências, casos adversariais e retomada independente. P048/P049 abertas. Nenhuma alteração histórica.

## Lote 5 — revisão semântica I-000395–403
Três leituras históricas. Recortes T-002237–2262 e texto integral T-002260/2262 confrontados. I395: preço 1400 e contribuição 350 confirmados, aplicação apenas relatada. I396: compra e proposta condicional distintas; recorte confirma preço e condições, modalidade integral de pagamento ainda requer leitura completa T2242. I397–398: planejamento, talentos escolhidos, revisão 259 relatada e estudo escolhido, não aquisição imediata. I399: T2260 confirma propriedade, despesas 58354, inscrição e ofertas; I400–403: T2262 integral confirma mudança, venda, treinamento e dois desejos, despesas próprias dos companheiros, treino coletivo, entrega da pedra e contrato, sem compromisso de construção. Quatro ocorrências compartilham T2261/2262 legitimamente, com objetos distintos; não multiplicar efeitos. Relatos de revisão e saldo não são provas independentes. Nenhuma divergência material nos trechos examinados. Total 15 de 59 ocorrências examinadas ao menos parcialmente; não afirmar cobertura semântica integral. Próximo I404–447 e completar recortes anteriores quando indispensável; testes adversariais, ZIP interno e P049 pendentes. Nenhuma escrita histórica.
