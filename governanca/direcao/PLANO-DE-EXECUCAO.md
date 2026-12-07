# Plano de execução — preparação integral em Chat

Data: 04/12/2026. Substitui a proposta de execução linear em Work. Autoridade: [mandato e deliberações](MANDATO-E-DELIBERACOES.md).
Estado: plano aprovado em seus princípios; implementação técnica do paralelismo pendente de constituição e verificação. Não é adoção formal dos instrumentos nem preparação ficcional concluída.

## 1. Coordenação

A direção informa ao jogador apenas o próximo lote autorizado e os prompts completos correspondentes, com indicação de quais podem ser abertos simultaneamente e quais dependem de fechamento. Não fornecer centenas de prompts antecipadamente. A quantidade de conversas não constitui meta nem teto; 300 ou mais são admissíveis. Cada chat produz uma unidade verificável ou parte coerente, persiste e informa o ponto de retomada. Não delegar ao jogador a administração técnica da fila, a elaboração dos prompts ou a resolução rotineira de conflitos de Git. O jogador inicia os chats; nenhuma execução em segundo plano é pressuposta.

Chat é o padrão inclusive para operações GitHub, Drive, ficha, escrita e execução Python quando disponível. Dividir em lotes menores, usar conectores e utilitários disponíveis, examinar alternativas antes de recorrer a Work. Work só para bloqueio concreto e delimitado (por exemplo, se acesso aos bytes de fonte, ferramenta local ou publicação de plugin for inviável em Chat após tentativas razoáveis). Registrar a causa, não mover automaticamente toda a etapa. Não simular publicação, leitura integral ou vínculo.

## 2. Ciclos e dependências

| Ciclo | Macroetapas anteriores | Passagem |
|---|---|---|
| I Constituição | 01A–01E | Sequencial até estrutura, instrumentos, fila e mecanismos compatíveis |
| II Pesquisa/fundamentação P1 | 02, 03, 04, 05; levantamentos independentes de 09, 10, 14, 18 | Paralelizar pesquisa por fonte, ficha, regras, história, cartografia, Waterdeep e Submontanha; consolidar fundamentos antes de concepção dependente |
| III Concepção P2/P3 | 06 seleção; 07 núcleo e trama; 08 progressão | Sequencial no núcleo comum. Estudos independentes podem continuar. Definir unidades, pressupostos, agentes e interfaces, possíveis consequências, geografia e progressão solo |
| IV Produção P4.N | 09 Atlas, 10 Waterdeep, 11 demais regiões, 12 NPCs/agentes, 13 primárias (Tiamat e cinco grandes aventuras), 14 Submontanha, 15 concepção secundárias, 16 produção secundárias; 18 visual | Paralela por lotes definidos após aprovação de dependências; conceber estoque secundário antes de produzir suas unidades. Cidades e NPCs têm autoridade própria. Não depender de uma ação futura como fato consumado. |
| V Integração P5 | 17 conciliação, 18 fechamento visual, 19 documentos do Projeto e plugins, 20 auditoria | Conciliação contínua e fechamento sequencial. Preparar documentos independentes em paralelo quando possível, finalizar vínculos/versões só após base confirmada. |
| VI Abertura | 21 | Preparar a primeira sessão após homologação; iniciar apenas por autorização do jogador. |

A divisão pode ser refinada pela direção conforme fontes e dependências reais, sem alterar escopo aprovado. Na primeira fase, respeitar a versão 5.6.0 e método V7.2 identificados, verificar a revisão operacional e formalizar a adoção segundo o contrato. Não inventar equivalência dos 807 campos históricos. Não consultar a campanha O Segundo Despertar.

### Ciclo II — frentes inicialmente previstas

A: Tirania volume I; B: Tirania volume II; C: catálogo das aventuras extensas candidatas; D: fontes de Undermountain; E: Faerûn 1372 CV; F: Aelar e ficha existente; G: regras 3.5, conversão e solo; H: cartografia; I: fontes urbanas Waterdeep; J: perfil visual. A direção dividirá cada frente em lotes de tamanho compatível com Chat e emitirá os prompts apenas quando liberadas. Pesquisa pode ocorrer em paralelo, conclusão de decisões dependentes e registro P1 por integração. Não publicar títulos das cinco escolhidas ao jogador salvo necessidade de consulta.

### Ciclo IV — produção paralela

Unidades primárias de Tiamat e das cinco grandes aventuras, secundárias (30), níveis e setores da Submontanha, distritos de Waterdeep, demais cidades/regiões, personagens importantes, facções e processos, cartografia e famílias visuais. Não impor número de cenas, páginas ou sessões para chamar uma aventura de completa; cada unidade deve possuir profundidade e material jogável. Se exigir dez chats, dividir em dez ou mais. Distribuir por recortes previamente estabelecidos, não simplesmente pedir a várias conversas simultâneas que executem "a próxima unidade" sem reserva.

## 3. Controle de paralelismo e concorrência

O Gerador possui seis componentes e cinco controles com proprietários e regras de revisão; respeitar os contratos. A fila de produção não substitui os cinco bancos nem cria segunda fonte de verdade. Implementar como instrumento de coordenação em Preparação, com remissões para os documentos canônicos.

Proposta operacional: uma direção/integrador de cada vez na base oficial main; cada chat produtor recebe ID de unidade de produção (distinto do ID canônico da entidade/aventura quando ainda não emitido), escopo, ramo ou caminho exclusivo, commit-base, fontes, produtos esperados, dependências, responsável e critério de prontidão. Reservar a unidade antes de iniciar. Emissão de IDs canônicos e atualizações de bancos/índices compartilhados centralizadas segundo contratos, nunca inventar código ou alterar descritores para reservá-lo. O produtor pesquisa e desenvolve no ramo/caminho autorizado; não grava estado da ficha, Livro, cadastros e índices centrais sem mandato. Se identificar nova entidade comum, registrar proposta e dependência para o integrador. As ramificações são públicas e não constituem sigilo.

Ao integrar: reler a revisão atual de main e os produtos, detectar conflitos semânticos (não só conflitos Git), resolver duplicidades, conferir pressupostos, registrar alterações autorizadas e publicar sem sobrescrever trabalho concorrente. Usar atualização não forçada e pré-condições de revisão; se mudou a ponta, reler e conciliar. Não presumir atomicidade entre GitHub, Drive e ficha. Não fazer merge cego de cadastros. Registrar corte, commit, links, estado e próximo passo. Usar uma integração para vários lotes compatíveis quando útil. Se ramificações não forem compatíveis com operação exigida, optar por caminhos de produção exclusivos e consolidação sequencial sem contornar contratos.

Estados operacionais sugeridos: pendente, reservado, em produção, entregue para integração, integrado, bloqueado. Só marcar concluído quando produto real e dependências estiverem conferidos. Uma unidade parcial tem ponto de retomada explícito. Antes da execução paralela, verificar o mecanismo no Ciclo I. Não criar um protocolo de testes burocráticos: validar o necessário durante operações reais de constituição.

## 4. Ciclo I — subdivisão sequencial

| Código | Escopo | Condição de passagem |
|---|---|---|
| 01A | Fixar revisão do Gerador e constituir o modelo documental V2 em lotes, preservando governanca/direcao/ | Modelo base identificado, arquivos efetivamente gravados e relidos; registrar faltas e o próximo lote |
| 01B | Incorporar instrumentos normativos, fontes, utilitários aplicáveis e manifesto de procedência; adotar formalmente método conforme contrato e ato competente | Fontes e ato recuperáveis; configuração preenchida, sem fingir adoção |
| 01C | Configurar identidade da campanha, vínculos operacionais e perfil visual; identificar Projeto e coleção geral da ficha, sem duplicar o personagem | Identidades e dependências confirmadas ou explicitamente pendentes; vínculo específico será concluído na etapa 04 |
| 01D | Instituir fila de produção, reserva por unidade, revisão, ramificação/caminho e integração; implementar controle persistente da preparação | Mecanismo utilizável em Chat e compatível com contratos; primeiros lotes de pesquisa delimitados |
| 01E | Consolidar e fechar constituição; conferir configuração, fontes, documentos, controles e disponibilidade de ferramentas | Liberar exclusivamente frentes independentes do Ciclo II; dependências impeditivas registradas |

As subdivisões podem exigir múltiplos chats. A direção decide o próximo lote após ler o retorno efetivo. Não iniciar Ciclo II por conta própria enquanto a constituição necessária não tiver sido concluída. A primeira ação autorizada neste momento é 01A, conforme [prompt registrado](PROMPT-01A.md).

## 5. Registro e retomada

- governanca/direcao/ contém memorial de decisões, biografia original, plano, prompts emitidos e ponte de retomada. Preservar registros e versionamento Git. A próxima conversa não precisa da transcrição integral do chat.
- Preparação contém fila, produtos e checkpoints P1–P5 de preparação conforme Gerador, e não acontecimentos de jogo. Histórico pertence a fatos efetivamente jogados e permanece sem sessões.
- Atualizar [RETOMADA.md](RETOMADA.md) em cada mudança de direção e fechamento de lote pela coordenação, indicando a revisão atual ou o link exato de registro mais recente. Produtores usam seus próprios registros exclusivos; não concorrem pelo mesmo arquivo.
- Novas deliberações materiais do jogador: registrar imediatamente em documento datado ou atualização versionada do memorial, distinguir decisão humana de proposta técnica; manter texto anterior recuperável. Não inventar transcrição de mensagens que não estejam acessíveis.
- Toda conversa reporta resultado, pendências/bloqueios e links/caminhos dos produtos. A direção recupera do GitHub antes de emitir novos comandos. Não depender de cópia manual de resultados extensos; o jogador só precisa informar conclusão ou bloqueio.
- Segredos narrativos não exigem criptografia ou acesso privado; não antecipá-los durante a narração. Não publicar credenciais nem material cuja redistribuição não seja autorizada.

## Atualização da granularidade dos prompts — 04/12/2026

O jogador solicitou reunir duas etapas no próximo prompt por considerar os recortes anteriores muito curtos. A direção adotará lotes mais abrangentes quando houver dependências compatíveis e capacidade suficiente em Chat. Agrupar operações sequenciais no mesmo comando, com persistência de checkpoints e passagem condicionada aos resultados reais; continuar a dividir quando a complexidade, o volume, uma decisão humana ou um impedimento técnico assim exigir. Não aumentar burocracia nem exigir retorno à direção entre operações já autorizadas conjuntamente. Mantêm-se Chat como padrão, Work como último recurso, integração coordenada e profundidade acima da quantidade de conversas. Primeira aplicação: 01B.06 + 01B.07.

## Atualização operacional da Ficha 2.0 — 04/12/2026

Aplicar a deliberação complementar em [MANDATO-E-DELIBERACOES.md](MANDATO-E-DELIBERACOES.md). A revisão da coleção geral não é fixada pela fotografia do Gerador de Campanhas. As frentes de preparação, integração, mestragem e consolidação da ficha recuperam a instalação e a versão em uso quando a operação depender dela, aceitando e conciliando atualizações ordinárias sem refazer etapas. Somente incompatibilidade concreta limita o trabalho dependente. Identidades, escopos, revisão do estado mecânico e efeitos já registrados permanecem protegidos.

## Passagem à pesquisa independente — 04/12/2026

Com a infraestrutura, configuração documental e publicação estabelecidas, a direção autoriza a consolidação 01E para preparar liberação de levantamentos independentes. A confirmação/cadastro/vínculo geral da Ficha 2.0 e do Projeto fica encaminhada à etapa 04/PES-II-F, juntamente com vínculo específico, antes do trabalho mecânico dependente e da geração dos plugins. Escrita/recuperação de mídia a confirmar antes de produção dependente. Não confundir esta passagem com homologação geral, P1 completo ou prontidão de jogo. Fundamentação: Título II constitucional art. 6.4 e fluxo V7.2 §1. Não iniciar pesquisas sem liberação e reserva da direção após 01E.

## Passagem limitada após integração dos fundamentos — 05/12/2026

A direção conferiu P1-INT-R01, oito frentes integradas e duas parcialmente aproveitadas. [Deliberação](DELIBERACAO-PASSAGEM-06A.md) libera apenas comparação e composição preliminar das cinco grandes aventuras em 06A, sem seleção definitiva. F depende de conciliação oficial e leitura da ficha; I especializado encaminhado à etapa 10 ou dado indispensável. Trabalho independente prossegue sem declarar P1 global completo. Não reabrir pesquisas válidas nem antecipar P2/P3. A manutenção da Ficha 2.0 é tarefa do projeto geral, mediante ordem expressa do proprietário, não uma alteração narrativa da campanha.

## Conclusão de 06 e autorização de 07 — 05/12/2026

[LOTE-06C](LOTE-06C.md) recebe a seleção fundamentada de cinco obras, com substituição por veto material, preservação das outras quatro e viabilidade em princípio. A etapa 07/P2 será executada em lote sequencial abrangente: comparação inicial, prosa profunda de núcleo/trama, causalidade, antagonistas centrais completos e auditoria interna, com checkpoints e subdivisão somente por necessidade real. Os proprietários canônicos serão consolidados pela central após conferência; não antecipar 08/P3. Pendências especializadas localizadas não interrompem matéria independente; preservar protocolo de suficiência de 06C/03 e os limites da ficha. [Ordem](PROMPT-07.md).

## Integração final de 07 — 05/12/2026

[Recebimento D](LOTE-07-D-RECEBIMENTO.md): todos os recortes produtores de P2 recebidos, 29 produtos preservados. Uma única reserva de integração final para concluir dependências e consolidar prosa, fichas, matriz, Livro/Origem e auditoria. Sem nova rodada de revisão geral; usar as decisões particulares autorizadas, distinguir lacuna material de detalhe para produção. [Ordem](PROMPT-07-INTEGRACAO-FINAL.md). Não liberar 08 antes da conferência da central.

## Encerramento 07 e execução P3 — 05/12/2026

[Fechamento 07](LOTE-07-FECHAMENTO.md) confirma publicação oficial de Origem e encerra P2 no recorte. [Ordem 08](PROMPT-08.md) integra progressão primária, cobertura dos dois volumes e cinco obras, cronologia, teste quantitativo 20+, escopo do estoque de trinta secundárias, Submontanha independente e desenho das unidades futuras. Central confere resultado e emite as primeiras reservas reais de Ciclo IV, sem antecipar os prompts todos nem liberar P4 neste ato.

## Encerramento P3 e primeira liberação do Ciclo IV — 05/12/2026

[LOTE-08-FECHAMENTO](LOTE-08-FECHAMENTO.md). Adotada [fila administrativa de 50 chaves](../../preparacao/producao/FILA-CICLO-IV.json) a partir de proposta P3. Liberadas inicialmente 09-BASE, 10-WATERDEEP e 12-CENTRAIS, duas últimas em partes independentes antes da base comum; nenhuma integração canônica concorrente. Oferta concreta de evolução e rotas são gates de prontidão, priorizar planejamento/produção de faixa alta após base. Novas reservas somente após retorno e conferência; sem P5/19–21 ou jogo.

## Primeira recepção Ciclo IV — 05/12/2026

[LOTE-IV-01-RECEBIMENTO](LOTE-IV-01-RECEBIMENTO.md). Base comum 09 aceita para produção; 10 parcial por fonte, 12 documental entregue. Liberadas as sete frentes regionais 11, rotas e concepção secundária alta 15-B5, em paralelo ao integrador técnico único do Atlas/identidades. Nenhuma edição canônica concorrente ou liberação dos demais lotes. Verificar oferta concreta de XP e trajetos antes de prontidão.

## Segunda recepção Ciclo IV — 05/12/2026

[LOTE-IV-02-RECEBIMENTO](LOTE-IV-02-RECEBIMENTO.md). IV-INT-R01 confirmado. 09-ROTAS/11 entregues com ressalvas, 15-B5 concepção aceita. Integração regional única IV-INT-R02 e oito unidades de elenco/concepção + quatro recortes de produção alta autorizados; 50 chaves originais preservadas, subunidades não contam novas aventuras. Prova T10 continua requisito de prontidão. Demais reservas só por decisão da central.

## Terceira recepção e início da preparação primária/D — 06/12/2026

[LOTE-IV-03-RECEBIMENTO](LOTE-IV-03-RECEBIMENTO.md). Integração regional oficial conferida; etapa15 concepção 30/30 recebida, 16-B5 doze pacotes recebidos. Complementos 12 dirigidos e produção independente de 13/14/16 em paralelo por reservas e prefixos. 50 chaves originais mantidas; duas subreservas B1 não aumentam contagem. Gates originais de aceite preservados; não esperar fechamento global de elencos para partes independentes nem duplicar fichas. Sem P5/jogo.

## Quarta recepção — produção restante, 06/12/2026

[LOTE-IV-04-RECEBIMENTO](LOTE-IV-04-RECEBIMENTO.md). 66 novos produtos preservados. Liberadas dez primárias restantes, AV em dois recortes, profundezas e dez secundárias restantes em quatro recortes; P07/N1 fecham anexos nas reservas originais. Apoio de carga somente leitura. Sem terceira revisão geral de elenco, conciliar material e lacunas localizadas em integração após entrega. 50 unidades e 30 secundárias preservadas, sem P5/jogo.

## Quinta recepção — recuperação e preparação visual, 06/12/2026

[LOTE-IV-05-RECEBIMENTO](LOTE-IV-05-RECEBIMENTO.md). Recebidos 48 produtos de produção e parecer técnico de carga; 11 devoluções, seis sem produtos e dois fechamentos. Recuperar seis nas conversas originais e concluir P09; P07-R02 exclusiva porque fechamento anterior não publicado. Verificação técnica de mídia antecede reservas visuais. Integrar após receber material restante; sem P5/jogo ou repetição de revisão geral.

## Sexta recepção — três recortes finais, 06/12/2026

[LOTE-IV-06-RECEBIMENTO](LOTE-IV-06-RECEBIMENTO.md). 23 produtos recebidos; P10 anexo, PROFUNDO e B2.2 último pacote/prova em três R02 exclusivas, preservar tudo já produzido. Mídia oficialmente verificada, ressalva de permissões de escrita por link e necessidade de destino adequado para ativos reservados. Após os recortes, direção avaliará integração 17 e visual 18, sem repetir auditorias gerais. Sem P5/jogo.

## Sétima recepção — passagem à conciliação IV-17, 06/12/2026

[LOTE-IV-07-RECEBIMENTO](LOTE-IV-07-RECEBIMENTO.md). Produção narrativa inicial materialmente devolvida, sem prontidão. Dez recortes propositivos exclusivos de conciliação (IV-17) e quatro preparações visuais (IV-18) autorizados, central é única integradora. Não reabrir elaboração/pesquisa por rotina. Consolidar versões recuperáveis, fichas/deltas, prova local, condições de acesso e processos; depois prova global T09/T10/Q8 e publicação oficial, geração/adoção de mídia adequada, etapas 19–21 por decisão posterior. Mídia capacidade verificada, controle de acesso ressalvado; sem alteração de permissões.


## Deliberação adaptativa — 06/12/2026

[Recepção IV-11](LOTE-IV-11-RECEBIMENTO.md) e [deliberação](DELIBERACAO-CONDUCAO-ADAPTATIVA-2026-12-06.md). Seis IV-CAP encerradas; T09/T10: viabilidade contextual e capacidade de ajuste durante/entre sessões, sem prova integral de XP, níveis, itinerário ou logística antecipada do PJ. Meta nível20+ na culminação, composição e preparação integral preservadas. Central concilia matéria útil, sem nova revisão geral de XP; sem homologação ou jogo.


## Integração material efetiva — 06/12/2026

[Autorização IV-12](LOTE-IV-12-AUTORIZACAO.md) reserva [IV-INT-R05](PROMPT-IV-INT-R05.md), único integrador para conciliação e publicação documental de Atlas/Núcleos/Aventuras/Preparação por contrato e recibos reais. Deliberação adaptativa prevalece; não repetir prova matemática de progressão ou logística do PJ. Chat padrão; Work somente operação técnica bloqueada. Central recebe resultado antes de liberar mídia e 19–21, sem homologação ou jogo.


## Retomada exclusivamente técnica da publicação — 06/12/2026

[Autorização IV-13](LOTE-IV-13-AUTORIZACAO.md) reserva [IV-INT-R06](PROMPT-IV-INT-R06.md) para publicar os 66 alvos de R05 pelo Gerador V2, em Work apenas por DNS/clone/escritor comprovadamente bloqueados em Chat. Preservar matéria recebida, estados condicionais, retenções e deliberação adaptativa; sem nova pesquisa ou prova de XP. Central recebe publicação/recibos antes das próximas etapas.


## Retomada protegida condicionada — 06/12/2026

[Autorização IV-14](LOTE-IV-14-AUTORIZACAO.md). IV-INT-R06 encerrou sem publicação, tendo sido executada em Chat e não em Work. IV-INT-R07 única reserva condicional a Work efetivo e prova de capacidade técnica; escopo R06 preservado, sem repetir preparação, cálculos, ficha ou tentativa em Chat. Central recebe antes de nova liberação.


## Recepção da publicação e documentos operacionais — 06/12/2026

[Recepção IV-15](LOTE-IV-15-RECEBIMENTO.md) confirma R07 (66 alvos, 59 identidades novas, 10 recibos materiais e 1 devolução). Preservar condições locais; não republicar ou reabrir preparação. Controle de acesso de mídia ainda anyone:writer em RPG/campanha/Mapas; aguardar autorização de destino restrito. [V-19-DOC-R01](PROMPT-V-19-DOC-R01.md) liberada para textos operacionais finais independentes, antes da publicação técnica e plugins; Chat padrão. Etapas 20–21, homologação e jogo não liberados.


## Reiteração da ordem de armazenamento — 06/12/2026

[Deliberação vinculante](DELIBERACAO-ARMAZENAMENTO-2026-12-06.md) prevalece sobre referências históricas a destino restrito ou bloqueio por compartilhamento. Usar normalmente a pasta oficial e suas subpastas; não exigir criptografia, alteração de acesso ou nova confirmação do jogador. Produção visual depende apenas das necessidades e condições técnicas e materiais legítimas, não do sigilo de armazenamento. Incorporar a ordem às instruções do Projeto e plugins particulares. Nenhuma nova reserva ou produção de mídia é constituída por este registro; preservar a reserva documental vigente.


## Produção visual efetiva — IV-16, 06/12/2026

[Autorização IV-16](LOTE-IV-16-AUTORIZACAO.md) e [ordem IV-18-R02](PROMPT-IV-18-PRODUCAO.md). Quatro reservas independentes de produção/reuso de arquivos reais, destinos Drive organizados, SV-2.0/estética C e deliberações vigentes. V-19-DOC-R01 segue em paralelo; não repetir preparação. Central confere e integra/adota material, depois decide publicação operacional, plugins e auditoria. Nenhuma narração.


## Recepção dos visuais e documentos; etapa 19 — 06/12/2026

[Recepção IV-17](LOTE-IV-17-RECEBIMENTO.md): 26 arquivos visuais novos (25 vigentes) e sete documentos, devoluções encerradas. [V-19-INT-R01](PROMPT-V-19-INT-R01.md) única reserva técnica Work de adoção visual conforme função, aplicação de textos, constituição/publicação privada de Mestre/Ilustrador e encaminhamento da inserção do Projeto. Retratos/vistas não produzidos por limitação de ferramenta; retomar apenas com capacidade comprovada, sem repetir preparação. Deliberações vigentes; 20–21 e jogo pendentes.


## Recepção da etapa 19 e retomada visual — 06/12/2026

[Recepção IV-18](LOTE-IV-18-RECEBIMENTO.md): cinco documentos publicados, acervo 25 vigentes e 32 originais, instruções do Projeto aplicadas conforme prova anterior, plugins particulares publicados e confirmados. [V-18-ILUSTRADOR-R01](PROMPT-V-18-ILUSTRADOR-R01.md) única reserva de retomada visual após prova de geração/arquivo de um ativo necessário. Se impedimento persistir, central decidirá prontidão sem repetição ou exigir ilustração ornamental. Sem nova preparação, ficha, plugin, 20–21 ou jogo.

## Recepção da retomada visual e auditoria final — 06/12/2026

[Recepção IV-19](LOTE-IV-19-RECEBIMENTO.md) encerra V-18-ILUSTRADOR-R01 por bloqueio técnico anterior ao render, zero novos ativos. Acervo anterior preservado; não renovar ensaio sem capacidade concreta. [V-20-AUDITORIA-R01](PROMPT-V-20-AUDITORIA-R01.md) é única reserva da etapa 20/P5, para parecer de prontidão por alcance, integralidade e condições locais sob deliberações vigentes. Chat padrão; não reabrir decisões ou exigir arte ornamental/prova matemática antiga. Central recebe e decide; etapa 21, homologação e jogo não liberados.

## Recepção de P5 e passagem limitada à etapa 21 — 07/12/2026

[Recepção IV-20](LOTE-IV-20-RECEBIMENTO.md) encerra a auditoria; [homologação técnica documental da preparação](../atos/homologacao-tecnica-preparacao-2026-12-07.md) no alcance auditado, global sob condições e retenções locais. [VI-21-PREPARACAO-R01](PROMPT-VI-21-PREPARACAO-R01.md) única reserva de preparação da primeira sessão, pelo Mestre particular em Chat. Conferir condições reais de execução sem repetir produção e sem abrir sessão ou narrar. O retorno à central antecede a autorização expressa do árbitro para jogar; homologação técnica não a substitui.

## Recepção da preparação inicial e encaminhamento final — 07/12/2026

[Recepção VI-21](LOTE-VI-21-RECEBIMENTO.md) encerra a reserva com preparação inicial suficiente e prontidão operacional condicionada. Não repetir produção nem auditoria. Central aguarda deliberação expressa sobre calendário e regime de encerramento, comprovação de leitura protegida pertinente da ficha e, separadamente após condições necessárias, autorização do árbitro para iniciar. Nenhuma reserva produtora ativa ou jogo autorizado.

## Decisões finais de ingresso — 07/12/2026

[Ato humano](../atos/decisao-calendario-encerramento-2026-12-07.md): aprovados marco 1 Eleasis 1372 CV pela manhã e CP1–CP10, consolidação por sessão e CP11 com autorização própria. [VI-21-ACESSO-R01](PROMPT-VI-21-ACESSO-R01.md) única reserva de conferência protegida da ficha existente no Mestre em Chat; não repetir preparação. Após devolução, autorização humana separada de jogo. Sem sessão, log, efeitos ou narração.

## Recepção final e conclusão da preparação — 07/12/2026

[Recepção final VI-21](LOTE-VI-21-ACESSO-RECEBIMENTO.md) encerra a verificação de integração com a ficha. Preparação concluída no alcance homologado, decisões humanas registradas, nenhuma reserva de produção ativa. Aguardar autorização expressa do árbitro na conversa do Mestre particular, então observar o procedimento de abertura e base inicial no corte real. Sem narração antes de autorização e condições de ingresso; não renovar auditorias ou ensaios.
