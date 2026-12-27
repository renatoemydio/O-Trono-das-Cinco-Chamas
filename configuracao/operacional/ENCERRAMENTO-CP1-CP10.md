# Encerramento de sessão — modelo V5

## Norma particular E05 — DEL-036/037

Após o recibo final verificado, prevalece o [índice normativo E05](PROTOCOLO-ENCERRAMENTO-E05.md). CP1–CP10: aplicar integralmente ENC, COM, CON, MEC, PUB e RET. O fluxo V5 abaixo permanece como registro anterior, não como procedimento concorrente. CP1 por comando; CP2–9 por aceite anterior; CP10 proposta e aceite final, revalidação, recibo e releitura; CP11 separado. CP4/5 apuram e CP10 entrega registro Markdown cumulativo, sem aplicação automática.


Este fluxo é proposto para a campanha que o adotar. A adoção, a identidade da sessão e o proprietário de cada efeito devem ser comprovados. “Finalize a sessão” autoriza somente CP1. Cada etapa informa resultado, prova, pendência e próxima etapa e **para**; aceite expresso em nova mensagem libera apenas a seguinte. Não solicitar aceite por lote de texto nem transformar silêncio ou passagem de tempo em aprovação.

Para cada vínculo de ficha pertinente, aplicar a [consolidação por sessão](../../instrumentos/documentacao/Consolidacao-da-Ficha-por-Sessao.md) a partir do par personagem e ficha, do escopo registrado na abertura e dos efeitos comprovados do intervalo.

| Etapa | Trabalho |
| --- | --- |
| CP1 | Receber o Markdown exportado pelo jogador; identificar campanha, sessão e corte; preservar bytes, nome, tamanho, origem e SHA-256; conferir autoria, ordem, variantes, truncamento e anexos; importar e reler literalmente. |
| CP2 | Consolidar identidades T por mensagem comprovada e sua posição na transcrição; não emitir códigos fictícios nem duplicar ocorrências. |
| CP3 | Registrar ocorrências I seletivas, com evidências e vínculos; uma ocorrência pode envolver várias mensagens. |
| CP4 | Conferir ficha e recursos na autoridade mecânica adotada. Comparar o esperado a partir da abertura e das alterações comprovadas da sessão com o estado canônico no corte. Para o inventário, [verificar peso e valor unitários positivos](PROCEDIMENTOS.md#registrar-itens-no-inventário) em todos os itens ativos. |
| CP5 | Conciliar XP, progressão e companheiros pelo mesmo recorte, com prova dos feitos, do estado apurado e da releitura das escritas devidas. Revalidar o inventário após cada gravação e explicitar pendências sem lançar zeros. |
| CP6 | Registrar consequências, agentes, processos e pendências no proprietário pertinente, sem decidir futuras ações do jogador. |
| CP7 | Produzir e conferir cópia finita do corte e da trilha; exportação/restauração de ficha requer capacidade e autorização próprias. |
| CP8 | Auditar provas, dependências e sigilo do fechamento, sem repetir revisão geral da narração. |
| CP9 | Registrar marco de retomada, continuidade, cobertura e pendências; não criar aventura nova automaticamente. |
| CP10 | Apresentar o recibo proposto com as referências das consolidações e suas eventuais ressalvas. Após aceite final expresso, gravar e reler o fechamento e emitir o recibo efetivo com o escopo consolidado em cada vínculo de ficha. |

Uma resposta ou recibo planejado não é mensagem enviada. O original é imutável e derivados apontam a ele. Reimportação concilia posições e efeitos antes de acrescentar faltantes; textos iguais podem ser ocorrências diferentes. Corte anterior a falha não apaga material posterior nem desfaz automaticamente efeitos. Ausência de arquivo, prova ou proprietário contém somente a parte dependente.

Após o fechamento efetivo e o recibo de CP10, quando a campanha adotar o [CP11 — continuidade temporal](CP11-CONTINUIDADE-TEMPORAL.md), registrar a etapa como pendente e iniciá-la somente após obter o ato de autorização que a norma da campanha exigir. Não presumir que o aceite de CP10 dispense esse ato nem inferir autorização de silêncio ou prazo. CP6 conserva suas competências; CP11 concilia os resultados e não aplica novamente o mesmo efeito.
