# VI-21-ACESSO-R01 — Verificação de acesso protegido à ficha

07/12/2026, America/Sao_Paulo. Campanha O Trono das Cinco Chamas, UUID 1f5b0631-cee3-42a1-aa4a-b7fb67453163; repositório renatoemydio/O-Trono-das-Cinco-Chamas, main. Corte autorizado bec1fee07ec69955638fe41a379148a373cdd636; pai real 04b87c34dc3508047bae28d46bae9fb7b5b29c22, árvore 610cacfbba7833ae6cde4bf7e9682c3e9337d49f. Ordem governanca/direcao/PROMPT-VI-21-ACESSO-R01.md (blob 9439c5d951b67bc5a6e66b30233ec6c3c8fcded2). [Ato do árbitro](../../../../governanca/atos/decisao-calendario-encerramento-2026-12-07.md) e [recepção VI-21](../../../../governanca/direcao/LOTE-VI-21-RECEBIMENTO.md) recuperados. Calendário e regime CP1–CP10, consolidação por sessão e CP11 aprovados; não reabertos. Homologação técnica documental e preparação VI-21 recebidas. Escopo exclusivo: leitura protegida da ficha existente, sem abertura de sessão.

## 1. Ingresso e acesso

Chat, no Projeto existente, continuidade da mesma conversa do Mestre particular que executou VI-21. Pacote publicado v0.6.25, plugin ID plugins_6b16037c95b48191825de5b795fc1b93, release pluginrel_6b16037e653c8191b1449ca6cc530bcf; campanha.json publicado e versionado coincidentes, papel mestre, mesmo UUID, ramo, fontes, instalação e escopo; habilidades e conexões pertinentes disponíveis no contexto. Conector GitHub com leitura e escrita comprovadas. Reserva única e prefixo conferidos; entrada, perfil, mandato operacional e decisão superveniente preservados. Comparação corte autorizado/pai: 1 commit(s) à frente, 0 atrás; revisão da central que reserva esta verificação. Nenhuma necessidade de Work.

Identificação viva por identificar_instalacao_ficha: modo conta; installation_id appgprj_6b12f3b1c5b081919b2becf8804d763f; contract_version 1; app_revision 64; URL https://gerador-de-fichas-2.renatoemydio.chatgpt.site. App asdk_app_sites_74935e4ae4dc8191859346a784471162. Coincidem instalação, contrato, escopo e proprietário com perfil, entrada e pacote do Mestre. Mantém-se a observação histórica de revisão 59 do manifesto de referência versus 64 efetivamente observada, sem incompatibilidade demonstrada nesta leitura. Não se fixa a versão do serviço como condição permanente.

O proprietário disponibilizou expressamente o código de Mestre desta campanha em mensagem da conversa. Uso exclusivamente nas chamadas de ler_ficha_2 do vínculo autorizado. Nenhum código ou credencial incluído neste documento, no registro, em arquivos ou no GitHub. Não se solicitou acesso de Gerador, nem se criou novo acesso, instalação, ficha ou campanha.

## 2. Prova de leitura oficial

A operação oficial ler_ficha_2 foi chamada com os IDs do vínculo e acesso do escopo. Resposta de leitura bem-sucedida, seguida de releitura dirigida para calcular a prova de integridade do checkpoint recebido; a revisão e a identidade coincidiram nas duas respostas.

| Campo | Valor observado |
| --- | --- |
| id técnico / character_id | 3ad564a8-ebff-41eb-8cb2-a8e7c1d6f70a |
| campaign_id / escopo | 1f5b0631-cee3-42a1-aa4a-b7fb67453163 |
| installation_id | appgprj_6b12f3b1c5b081919b2becf8804d763f |
| Resumo do serviço | Aelar Valethor, Elfo do Sol, Ranger, nível 1, tipo jogador |
| Revisão atual da ficha | seq 11 |
| Checkpoint retornado | string base64 de 76.156 caracteres, decodificada em 57.116 bytes |
| Formato observado | cabeçalho gzip DEFLATE confirmado (1f 8b 08) |
| SHA-256 independente dos bytes gzip decodificados | 70ce9cf998b12527d24ccf89352bb1475fa11241a32923473fdcbdd8a7458b7a |

O cálculo SHA-256 dos bytes comprimidos ocorreu em memória, com implementação verificada pelo vetor conhecido SHA-256 de abc. A resposta não forneceu um stateHash separado; o hash acima é calculado independentemente a partir do checkpoint efetivamente recebido, não atribuído ao serviço. O trailer gzip declara CRC32 e56dfa72 e tamanho descomprimido 547.389 bytes; são campos declarados pelo formato, não verificação da descompressão/CRC. A leitura recuperou o checkpoint completo no transporte; não foi descompactado nem inspecionado seu conteúdo mecânico nesta reserva, nem houve teste de restauração ou uso de motor para cálculo. Não se armazenou o checkpoint bruto, o código ou qualquer valor de inventário no GitHub. A prova é da leitura e da integridade identificável dos bytes recebidos, não uma auditoria mecânica ou garantia de disponibilidade futura.

A revisão 2 e o hash histórico 87b9bd39e979ce731303c178f6f9dc9b1595fbcfdb14f71d2fc7d8b050f9a7dd pertencem à prova anterior de vínculo em PES-II-F. A revisão 11 é a leitura vigente agora; não se atribui causa, autoria ou conteúdo às revisões intermediárias, nem se declara efeito de jogo. Não há consolidação inicial de sessão constituída previamente. A presente leitura confirma a capacidade de recuperação da ficha canônica para a base inicial no ato de abertura, com o mesmo ID e escopo. A base inicial deverá ser constituída no corte efetivo da abertura autorizada, com leitura pertinente e prova atual segundo Consolidacao-da-Ficha-por-Sessao.md; não se fixa o seq 11 contra eventual revisão posterior legítima nem se duplica estado/saldo. A descompressão ou cálculo mecânico é pertinente quando a operação real o exigir. Nenhuma consulta de inventário, carga, saldo ou build por rotina.

## 3. Parecer à central

**Conferência residual de acesso protegido concluída com êxito.** Identidade, escopo, instalação viva, revisão e resposta protegida oficial comprovados. Não subsiste o impedimento de falta de acesso identificado em VI-21-PREPARACAO-R01 no alcance desta verificação. A data inicial e o regime de encerramento estão decididos no ato humano de 07/12. Consideradas a homologação técnica documental, a preparação inicial recebida e a verificação ora concluída, o parecer de prontidão é favorável à decisão posterior de autorização expressa de início, preservadas as revalidações pertinentes à abertura real, o vínculo e as retenções específicas já homologadas. Não é autorização de jogo, garantia de funcionamento futuro ou base inicial formalmente constituída.

Nenhuma gravação de ficha, sessão/log, identidade, CP, efeito/XP, decisão ficcional, narração ou avanço de relógio. Nenhuma nova preparação, arte ou consulta de outras campanhas. Publicação administrativa limitada a VERIFICACAO-ACESSO.md e REGISTRO.md no prefixo exclusivo, por commit com pai real e expected_sha, sem força; confirmação efetiva por releitura posterior. Central recebe o resultado e somente o árbitro humano pode autorizar expressamente o jogo em ato separado.

## 4. Fontes e revisões

- governanca/direcao/PROMPT-VI-21-ACESSO-R01.md — blob 9439c5d951b67bc5a6e66b30233ec6c3c8fcded2
- governanca/atos/decisao-calendario-encerramento-2026-12-07.md — blob 5ef18d7a80302bec32d287112fc01e1853926d1d
- configuracao/entrada-operacional.json — blob 93204ebe489c5d20416d39b62fe792f46c29c5f7
- configuracao/perfil-campanha.json — blob 618327bf23aef745d4b32b46f3ea715777c2f23c
- configuracao/CONFIGURACAO.md — blob 598936967d5b8c45fda9380db1be9d511c947b4e
- configuracao/operacional/INSTRUCOES-PROJETO.md — blob 6c928484ec76eaec723b76ee30b279eae1f1cb42
- configuracao/operacional/PROCEDIMENTOS.md — blob 0dadda759cc544811f8eca2ec9bffbd0c9dd03c5
- configuracao/operacional/VINCULACAO-E-FONTES.md — blob 6ea2220157709719d394f4a8d3b252593b174606
- governanca/MANIFESTO-ADOTADOS.md — blob e333cdbca15988845f9f441b4df64378032af624
- governanca/direcao/RETOMADA.md — blob b92cf3e64cc6ea68646b39c2e571fea1e6b18bc4
- governanca/atos/homologacao-tecnica-preparacao-2026-12-07.md — blob 5838fd39896efc1204224cd87ab6d57e9790f0ac
- governanca/direcao/LOTE-VI-21-RECEBIMENTO.md — blob 58f35cef4127ed4a4880ac09686218d9188b861a
- preparacao/producao/integracoes/VI-21-PREPARACAO-R01/VERIFICACAO-OPERACIONAL.md — blob 5eb1cc2115faf27091700d2273a42f5a229547ec
- instrumentos/documentacao/Consolidacao-da-Ficha-por-Sessao.md — blob 536e64b7e4598096cb26f335dcd8280f4a01a66a
- instrumentos/documentacao/Integracao-Ficha-2.0.md — blob f5c9296c627bcd7f129879caada44748d2462e33
- plugins/mestre-o-trono-das-cinco-1f5b0631cee342a1aa4ab7fb67453163/campanha.json — blob a8d4c4dbc5f8359fd4572942873ccc55f38bebd5
