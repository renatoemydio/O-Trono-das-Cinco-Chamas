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
