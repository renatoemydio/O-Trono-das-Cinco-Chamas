# SES-000008 — CP8.02 — transcrição, índice T/I e intervalos

Projeto: O Trono das Cinco Chamas [RPG]  
UUID: `1f5b0631-cee3-42a1-aa4a-b7fb67453163`  
Repositório: `renatoemydio/O-Trono-das-Cinco-Chamas` · ramo `main`  
Contrato: E05 adotada por referência; CP8.02 verifica integridade estrutural e proveniência, sem reexecutar a validação física dos 236 registros T/I.

## Fontes e revisão diretamente relidas

- Original: `historico/SES-000008/transcricoes/cp1-01/original.md`, blob `ac2bca7343b89ad910db24ba62a0336761916710`.
- Índice CP2: `historico/SES-000008/transcricoes/cp1-01/indice-cp2.json`, blob `ff6ce4398bd7c636c6219535f1d342deb38e6bc5`.
- Manifesto CP1: blob `7dc8147033dd5987b185db70bf6bc6671a8f616f`.
- Aceite CP2: `historico/SES-000008/cp3/aceites/cp2.json`, blob `c9a1ec5ee15ec44d94bb83088b3a0bada5cde462`.
- Commit de consolidação CP2 declarado no aceite: `28c83925f6f2b8ba617942fe4fbc83b478899a9d`; consultado diretamente. Inclui o índice CP2 e registros/índices T relacionados à faixa final.

## Verificação estrutural direta nesta execução

A releitura integral do texto do original e do JSON do índice permitiu verificar diretamente:

| Controle | Resultado |
|---|---:|
| Entradas do índice | 132 |
| Posições sequenciais e únicas | 132/132 |
| IDs T únicos | 132/132 |
| Faixa de IDs | T-002616 a T-002747 |
| Mensagens do jogador | 66 |
| Mensagens do Mestre | 66 |
| Caminho de origem igual ao original | 132/132 |
| Sessão identificada como SES-000008 | 132/132 |
| Campos de offset original iguais aos offsets indexados | 132/132 |
| Adjacências de intervalos contíguas | 131/131 |
| Início do primeiro intervalo | byte 411 |
| Fim exclusivo do último intervalo | byte 100763 |
| Preâmbulo | [0, 411) |
| Rodapé | [100763, 100833) |
| Linhas do original | 2.056 |

A sequência de posições vai de 1 a 132; os códigos vão de T-002616 a T-002747 sem repetição. Cada intervalo começa exatamente onde termina o anterior. O original e o índice foram relidos com os blobs acima. A cadeia de origem é coerente: o SHA-256 do original declarado no manifesto CP1 (`97167c93e24068b5548d0593b91c940f57312a5530e156ba6f1a01cf1344b357`) coincide com o valor do manifesto, com o campo `sha256` do índice e com `source_sha256` no aceite CP2.

**Limite da verificação direta:** nesta execução não foi recalculado SHA-256 de cada intervalo bruto nem foram reabertos os 236 arquivos de identidade. A inspeção estrutural do JSON não é apresentada como prova criptográfica individual.

## Validação técnica complementar atribuída ao coordenador

O coordenador informou validação integral no corte Git `98221747f8d08e834994b46e378aec5312856c65`, sem necessidade de repetir as leituras:

1. **T:** 132/132 arquivos físicos, códigos T-002616 a T-002747; Código, Classe, Estado, Proprietário, posição, caminho, linhas, bytes e SHA-256 coincidentes com o índice.
2. **I:** 104/104 arquivos físicos, I-000448 a I-000551; blob e tamanho conferidos contra os recibos; classe, estado, proprietário, código, destino e referências T coerentes; 104/104 âncoras localizadas nos lotes.
3. **Intervalos:** 132 hashes brutos recalculados e idênticos aos do índice; continuidade sem lacunas, com 131 adjacências; 66 mensagens do jogador e 66 do Mestre; preâmbulo [0,411), rodapé [100763,100833), original com 100.833 bytes.
4. **Semântica dos offsets:** campos de linha excluem o separador em branco; intervalos de bytes incluem o separador, conforme contrato CP2.
5. **CP3:** 12/12 aceites vinculam recibos; `transaction_payload_pending=false`; 104 I únicas. Nove lotes de análise registram 132 posições únicas, 104 ocorrências e nove chaves históricas de candidatos; quatro candidatos foram resolvidos durante a análise e cinco reconciliados no lote 10. Lotes 11–12 são auditoria/consolidação, sem novas ocorrências.
6. **Efeitos:** recibos CP3 consultados pelo coordenador declaram `effect_execution=false`.

Esses seis itens são prova técnica atribuída ao coordenador, não recálculo independente nesta execução. A solicitação expressa de não repetir as 236 leituras foi respeitada.

## Achados e discrepâncias

- Não encontrei divergência estrutural no índice diretamente relido: contagem, sequência, papéis, IDs, origem e continuidade dos offsets são coerentes.
- O valor `index_sha256` nos registros de aceite/autorização CP2/CP3 identifica o hash do índice; não deve ser confundido com o blob Git do arquivo de índice (`ff6ce439...`) nem com o campo `sha256` interno, que identifica o original. A diferença de representação não constitui, por si, discrepância.
- Os dois artefatos externos de imagem permanecem referências sem bytes no original/cópia, conforme ressalva do CP1 e do recibo CP7. A integridade textual não prova disponibilidade nem autenticidade das mídias.
- A atribuição documental de mensagens a “jogador” e “Mestre” decorre dos rótulos do exportador e do vínculo do arquivo entregue; não autentica criptograficamente a autoria humana nem demonstra que o exportador incluiu conversas externas/omitidas.
- O original possui 100.833 bytes segundo manifesto e validação do coordenador; a leitura textual desta execução retornou o conteúdo e os limites de offset informados, mas não recalculou SHA-256 localmente.

## Conclusão CP8.02

Resultado: **estrutura do índice diretamente verificada; validação integral de T/I e hashes de intervalos aceita apenas como prova técnica atribuída ao coordenador**. Não foi encontrada contradição estrutural objetiva nos campos diretamente inspecionados. A prova integral de 236 identidades e 132 hashes não foi repetida nem reclassificada como cálculo próprio.

Nenhuma identidade foi reescrita, nenhum ID criado, nenhuma fonte original alterada e nenhum efeito mecânico aplicado. As lacunas de autoridade registradas em CP8.01 permanecem abertas e não são sanadas por esta verificação de integridade.
