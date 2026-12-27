# E05 — P050 · Matriz de rastreabilidade, auditoria e parecer de integridade

**Data:** 27/12/2026. **Projeto:** O Trono das Cinco Chamas [RPG]. **UUID:** 1f5b0631-cee3-42a1-aa4a-b7fb67453163. **Repositório:** renatoemydio/O-Trono-das-Cinco-Chamas, ramo main. **Estado:** auditoria documental do protocolo **candidato**, sem adoção; fontes DEL-001–034, DIAGNOSTICO §§13–33, E04 F02, P049 lote 17, originais E02, contrato comum E05 e documentos E05. DEL-032/033 limitam matéria mecânica ao registro Markdown humano. P048 foi resolvida **com ressalva** por DEL-034; P049 está resolvida apenas quanto à continuidade documental.

## 1. Inventário de instrumentos definitivos candidatos
|Sigla|Instrumento de E05|Competência única|
|---|---|---|
|COM|[E05-PROTOCOLO-COMUM-DEFINITIVO.md](E05-PROTOCOLO-COMUM-DEFINITIVO.md)|Autoridade, aceite, contexto, fronteiras e prova|
|ENC|[E05-ENCERRAMENTO-CP1-CP10.md](E05-ENCERRAMENTO-CP1-CP10.md)|Sequência e responsabilidades do fechamento|
|TEM|[E05-CP11-CONTINUIDADE-TEMPORAL.md](E05-CP11-CONTINUIDADE-TEMPORAL.md)|Continuidade causal após CP10 e autorização própria|
|CON|[E05-CONTRATOS-MICROTAREFAS.md](E05-CONTRATOS-MICROTAREFAS.md)|Entradas, 76 operações-tipo, saídas e critérios de microtarefas|
|MEC|[E05-REGISTRO-ALTERACOES-MECANICAS.md](E05-REGISTRO-ALTERACOES-MECANICAS.md)|Apuração documental cumulativa CP4/5 e entrega CP10|
|PUB|[E05-PUBLICACAO-PERSISTENCIA.md](E05-PUBLICACAO-PERSISTENCIA.md)|N0–N3, proprietários, persistência, verificação e falhas|
|RET|[E05-COMANDOS-RETOMADA.md](E05-COMANDOS-RETOMADA.md)|Comandos e três retomadas distintas|

Cada instrumento referencia COM, sem incorporar novamente textos históricos integrais ou especificação de importador/produtor. Os sete originais desta E05 coexistem com seis candidatos E02 e o registro E03, preservados como prova e não como operação concorrente. A palavra “definitivo” significa redação pronta para decisão, **não** norma vigente.

## 2. Matriz requisito → decisão → instrumento → evidência → alcance

|Requisito aprovado|Decisões|Instrumento|Evidência recuperada e verificação|Alcance|
|---|---|---|---|---|
|Identidade, fontes e autoridade|001–012, 025, 029|COM, PUB, RET|Entrada operacional aeea4713, MANIFESTO 2d00098a, HEAD GitHub, conta autenticada; 7/7 textos UUID|Identidade e escrita administrativa confirmadas, sem adoção|
|CP1 original imutável, CP2 T fiel e cobertura|014, 025|ENC, CON|E04 retrospectivo: 425 mensagens, 425 T, divergências de timestamp, original recuperado; F02 documento/índice fictício|Estrutura demonstrada em fonte histórica, não nova semântica integral|
|CP3 I, fatos/hipóteses e causas|015|ENC, CON|E04: 59 ocorrências confrontadas ao menos parcialmente, I419/I423|Cobertura parcial retrospectiva, candidato normalizado|
|CP4 recursos e quatro estados|016, 032–033|ENC, MEC, CON|Registro E03 blob 4bb509a, demonstração fictícia; 4 estados nos instrumentos E05|Documental; sem escrita/aplicação na ficha|
|CP5 XP e companheiros|017, RC-002, 032–033|ENC, MEC, CON|07-X01: 6060 XP no registro histórico, substitui 3180; exemplo fictício|Regra de XP adquirido e não duplicação; sem progressão obrigatória|
|CP6 consequências, proprietários, CP11 sem repetição|018, 024|ENC, TEM, CON|CP6/CP11 históricos e lote 13 F02/retrospectivo; cotejo textual 15/15|Regra coerente; sem nova arbitragem ficcional|
|CP7 cópia finita verificável e CP8 auditoria independente integral|019|ENC, PUB, CON|F02: 9/9 verificados por dois métodos; 23 documentos reconferidos; prova histórica 818 entradas/2210 refs reutilizada|Demonstração real de cópia fictícia + prova retrospectiva, não teste novo Drive/ZIP real|
|CP9 narrativo, CP10 aceite final/recibo, CP11 separado|020, 021–024, 028|ENC, TEM, COM, RET|F02 sequência fictícia; teste estático 15/15, lotes 13/17|Documental e fictício; aceites reais permanecem do jogador|
|Núcleos, agentes, compromissos, eventos, conhecimento e oportunidades|021–024|TEM, CON|C01–C04 e ensaio E04, orientação temporal adotada|Desenho completo; sem CP11 real repetido|
|Contratos, cobertura e tipologia flexível|025|CON, COM|76 operações-tipo, 15 asserções estáticas aprovadas|Critérios formais; não 76 execuções medidas|
|N0–N3, marco e persistência por lote|026|PUB, RET, COM|GitHub: sete instrumentos gravados/releram, marco atualizado por unidade; F02 23 documentos|Operação administrativa real; futura adoção DEL-026 pendente|
|Autorização, falha e conflito de revisão|028|COM, PUB, RET|F02 19 recusas; teste de 12 cenários manuais do retrospectivo|Cenários manuais + provas administrativas; falha real não simulada|
|Comandos e retomada entre conversas|029|RET, COM|P049 lote 17 em conversa distinta, recuperado por GitHub; contexto automático declarado|Continuidade documental comprovada, isolamento/modelo não|
|Registro mecânico cumulativo humano|032–033|MEC, ENC, CON|E03 exemplo com 6 causas/4 estados, MEC E05 exemplo sintético e verificação textual|Documento humano; sem JSON/importador/exportador|
|Preservar ressalvas E04|034|COM e este parecer|DEL-034 + F02 provas/parecer relidos|P048 resolvida apenas por suficiência deliberada, P051 independente|

## 3. Achados e correções executadas nesta E05
1. **D01 — Redundância/ambiguidades:** candidatos E02 repetiam seções 13–29, estados “aguardando aceite”, trechos de implementação e até especificações técnicas superadas; **correção:** sete instrumentos E05 novos, competência delimitada por arquivo e contrato comum único, sem sobrescrever provas E02/E03.
2. **D02 — Escopo mecânico antigo:** referências antigas a JSON, hash de intercâmbio, importador/exportador, Python e motor; **correção:** MEC exclusivamente Markdown com quatro estados e continuidade cumulativa, CP10 entrega sem aplicação; materiais experimentais conservados, jamais adotados.
3. **D03 — Autorizações:** confusão entre aceite administrativo/E04, aceite de CP10, recibo efetivo e autorização de CP11; **correção:** barreiras explícitas em COM, ENC, TEM, CON e RET.
4. **D04 — Integridade:** mera lista/arquivo ZIP ou amostra não prova conteúdo integral; **correção:** PUB, ENC e CON exigem cópia finita recuperada e verificação integral com método declarado, CP8 independente. Prova F02 9/9 não substitui validação de cópia real futura.
5. **D05 — Continuidade/contexto:** evitar que marco atrasado, retorno incerto ou avanço de HEAD reinicie efeitos, textos ou aceites; **correção:** N0–N3, reconciliação por proprietário, persistência por lote e retomada em três níveis.
6. **D06 — Identidade omitida:** primeiro teste estático E05 encontrou UUID ausente em PUB; corrigido, publicado e relido no commit 44672f9e93774e384379c05415eba3504f0bacec (blob b4b9c60c05b8c03483435c9c36811556b17d1d01); bateria subsequente 15/15.
7. **D07 — I419/I423, divergências históricas:** E04 lote 15 verifica T2392 (escada já visível), T2404 (Procurar 32 **não** revela passagem); T2448/T2450: Operar Mecanismo 11+10=21, CD20, adaga improvisada e abertura sem dano, **não** arrombamento por força. Candidatos E05 exigem confrontar fonte, distinguir percepção/fato e registrar divergência sem reescrever Histórico. Corrigir narrativas-resumo candidatas que reproduzirem descrições incompatíveis; **não houve edição do registro original da Sessão 7**, e isso não é saneamento retroativo do fato.

## 4. Auditoria adversarial (decisões sem efeitos reais)
|Cenário|Resultado necessário no instrumento|Inspeção|
|---|---|---|
|“Continue” após CP4 apresentado sem aceite|Manter CP4, não iniciar CP5|COM/RET/ENC: conforme|
|CP10 proposto/aceito mas recibo não persistido|Reconciliar gravação, não declarar fechado|COM/ENC/PUB: conforme|
|CP10 efetivo sem autorização CP11|Não executar CP11|TEM/RET: conforme|
|CP11 parcial, CP6 já produziu efeito A|Retomar B, sem repetir A e sem avançar tempo|TEM/CON: conforme|
|Original truncado / texto duplicado|Preservar, delimitar lacuna, conciliar IDs por origem|ENC/CON: conforme|
|I=hipótese descrita como fato|Confrontar T, corrigir candidato, não histórico|ENC: conforme|
|Aquisição relatada sem comprovante de pagamento/aplicação|Separar fato, contrato, recurso e prova|ENC/MEC: conforme|
|XP de mesmo feito mais de uma vez|Deduplicar causa, não recompensa aparente|ENC/MEC: conforme|
|Aplicação da ficha incerta|Manter estado incerto, não lançar ou acreditar saldo|MEC/PUB: conforme|
|CP7 arquivo apenas listado sem conferência de conteúdo|Não chamar integridade completa|ENC/PUB: conforme|
|Retorno incerto e marco defasado|Ler destino/recibo, não duplicar, corrigir apenas marco|PUB/RET: conforme|
|Revogação do aceite ou alteração material aprovada|Parar dependente, revalidar aceite atingido|COM/PUB: conforme|
|Informação reservada incluída em resumo ao jogador|Conter apresentação; manter armazenamento normal|COM/TEM: conforme|
|Duas frentes com comando ambíguo|Pedir apenas desambiguação da frente|RET: conforme|
|Inferir Instant de prompt “execute no Instant”|Negar certificação sem evidência técnica|COM/PUB: conforme|

**Natureza da prova:** 15 inspeções adversariais de cláusulas, sem executar serviços protegidos, interferir em sessões ou induzir falha de API. Não se atribui autonomia de aplicativo, sorteio ou verificação real de tempo não observada. Complementam os 12 cenários históricos e 19 recusas F02, não os repetem.

## 5. Verificação cruzada e ressurgimento de falhas
Leitura direta dos sete arquivos E05 em main após publicação: 15/15 verificações estáticas verdadeiras (UUID, pré-adoção, CP1–11, aceite final CP10, autorização posterior CP11, DEL-032/033, estados, XP, CP6/11, CP7/8, N0–N3, retorno incerto, 76 operações-tipo, limite Instant, não alteração da ficha e proprietários). Primeiro resultado 9/12 foi **checagem por expressão textual demasiado restrita**, com falta real do UUID em PUB; as demais duas falhas eram falsos negativos da regra de busca e foram esclarecidas por leitura direta, sem alterar decisões. Após correção: 15/15. Essa verificação demonstra coesão **textual**, não adequação funcional integral.

## 6. Mapa de atualização no ato posterior de adoção — NÃO EXECUTAR AGORA
|Documento vigente (proprietário)|Tratamento futuro após homologação e ato competente|
|---|---|
|`configuracao/operacional/ENCERRAMENTO-CP1-CP10.md`|Adotar ENC e CON por incorporação/correspondência; preservar aceites e original|
|`configuracao/operacional/CP11-CONTINUIDADE-TEMPORAL.md`|Adotar TEM/CON e manter CP11 separado|
|`instrumentos/documentacao/Consolidacao-da-Ficha-por-Sessao.md`|Compatibilizar com MEC, XP adquirido e bloco cumulativo; não programar Gerador|
|`instrumentos/documentacao/Integracao-Ficha-2.0.md`|Ajustar somente referências documentais ao registro MEC e delimitação, sem integração técnica|
|`configuracao/operacional/PUBLICACAO-GITHUB.md`|Compatibilizar PUB e contratos, observando estado real da DEL-012/026|
|`configuracao/operacional/PROCEDIMENTOS.md`|Atualizar fechamento, retomada, publicação e comandos pertinentes|
|`configuracao/operacional/INSTRUCOES-PROJETO.md`|Vincular novos procedimentos após adoção|
|`configuracao/operacional/GUIA-JOGADOR.md`|Explicar comandos e aceites adotados sem spoiler|
|`instrumentos/documentacao/Dicionario-Tecnico-V7.2.md`|Atualizar comandos reconhecidos e seus limites, por ato competente|
|`instrumentos/documentacao/Continuidade-Temporal-V7.2.md`|Conferir remissões sem alterar método geral arbitrariamente|
|`instrumentos/documentacao/Protocolo-Inteligencia-Dramatica-V7.2.md`|Compatibilizar remissões **somente** se autorização de alcance geral permitir; não mudar V7.2 unilateralmente|
|`configuracao/CONFIGURACAO.md`|Atualizar referência à versão adotada|
|`configuracao/operacional/VINCULACAO-E-FONTES.md`|Atualizar roteamento e fontes adotadas|
|`configuracao/entrada-operacional.json`|Alterar somente os campos pertinentes e protegidos quando deliberação competente determinar|
|`governanca/MANIFESTO-ADOTADOS.md`|Registrar ato, versão, revisão, escopo e substituições após homologação|
|`governanca/direcao/RETOMADA.md`|Atualizar estado global do projeto mediante adoção efetiva|

**Não editar** arquivos da Sessão 7, livros oficiais, ficha, Gerador, inventário ou núcleos do mundo como efeito da adoção do texto. A lista é mapa de impacto e inclui itens cuja atualização pode ser apenas remissão; revisão real de adoção determinará o diff mínimo. A adoção precisará de autorização normativa distinta do aceite de P052.

## 7. Juízo P050
**Parecer:** conformidade documental do desenho candidato e dos seus controles explicitados **satisfatória com ressalvas de demonstração**. Sete documentos E05 verificados, correção D06 realizada, fontes históricas preservadas; I419/I423 classificados e tratados por norma contra falsificação de resumo, sem alterar Histórico. A prova não substitui auditoria semântica integral de todas as 425 mensagens da Sessão 7 nem ensaio funcional completo em ambiente identificado. Com DEL-034, essas lacunas anteriores não impedem reconhecer a integridade *documental do candidato* nesta E05; não autorizam certificação funcional nem P051 automaticamente. **P050 pode ser resolvida no escopo de integridade documental consolidada e auditoria adversarial textual, com ressalvas explícitas**, após publicação, releitura e atualização dos marcos. P051 exige parecer próprio sobre a viabilidade integral no Instant.
