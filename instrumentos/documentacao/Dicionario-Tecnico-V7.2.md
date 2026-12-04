# Dicionário técnico — Gerador de Campanha

**Versão de trabalho V7.2.** Definições operacionais para o método adotado. A aplicação respeita as fontes e autoridades da campanha.

## Comandos predefinidos

Estes são **pedidos em linguagem natural**, não palavras mágicas nem uma lista de tudo que se pode pedir. Interpreta-se o sentido, a campanha, o contexto e a autoridade; equivalente verbal é válido. O catálogo distingue a V7.2 do Gerador, o modelo de campanha e os comandos usuais do Mestre D&D 3.5 0.6.18. Uma campanha ou instalação pode ter outra versão, comandos próprios e condições distintas. A lista não prova acesso, instalação, adoção, capacidade técnica ou execução.

| Pedido de exemplo | Efeito e condições | Fonte ou alcance |
| --- | --- | --- |
| **“Quais são os comandos?”** | Apresentar este catálogo e as condições relevantes; acrescentar apenas comandos próprios realmente adotados pela campanha e identificados como tais. | Novo no Gerador V7.2; este dicionário. |
| **“Prepare uma campanha com esta biografia” / “Prepare uma campanha”** | Conceber e preparar campanha nova no escopo solicitado, verificando fontes, mandato e dependências; não pressupõe sessão nem fatos jogados. | [Método V7.2](Metodo-Inteligencia-Dramatica-V7.2.md). |
| **“Prepare a campanha” / “Prepare a sessão”** | Preparar o recorte autorizado da campanha existente ou da sessão, recuperando versão e ciclo. A modalidade, quantidade e eventuais escolhas seguem pedido e perfil. Não inicia a sessão por si. | Método V7.2; Mestre, quando adotado. |
| **“Prepare uma aventura” / “Prepare esta situação”** | Preparar somente a unidade ou situação delimitada, consultando as fontes dependentes; não amplia o pedido para uma campanha inteira. | [Protocolo V7.2](Protocolo-Inteligencia-Dramatica-V7.2.md#21-acionamento-da-preparação). |
| **“Prepare aventuras secundárias”** | Preparar o lote solicitado ou previsto no perfil adotado, com aventuras prontas e gatilhos; respeitar escopo, fontes e sigilo. | Novo no Gerador V7.2: [procedimento](Aventuras-Secundarias-V7.2.md). |
| **“Continue” / “Complete a preparação”** | Retomar o ciclo ou trabalho ainda em curso, sem criar novo lote apenas por mudança de conversa; no contexto de jogo, “continue/retome” recupera a sessão aberta sem inventar avanço. | [Preparação continuada V7.2](Preparacao-Continuada-Inteligencia-Dramatica-V7.2.md); Mestre quando adotado. |
| **“Prepare a campanha com base no encaminhamento de continuidade da última sessão encerrada”** | Recuperar a campanha e o encaminhamento efetivamente registrado; realizar a preparação dependente, se necessária, sem presumir memória de outra conversa. | [Continuidade temporal](Continuidade-Temporal-V7.2.md); depende de encaminhamento real. |
| **“Vamos iniciar uma nova sessão”** | Conferir estado da última sessão, identidade e preparo; abrir outra apenas quando a anterior estiver fechada e houver autorização, conforme regras adotadas. Se ainda estiver aberta, retomar a mesma. | Comando usual do Mestre 0.6.18; confirmar versão e normas da campanha. |
| **“Finalize a sessão”** | No modelo CP1–CP10, iniciar **somente CP1**; cada aceite expresso posterior libera apenas a etapa seguinte, segundo a norma adotada. Não é o fim da campanha. | Modelo `configuracao/operacional/ENCERRAMENTO-CP1-CP10.md`; depende de adoção e do Markdown efetivo. |
| **“Verifique uma regra”** | Consultar a fonte de regras aplicável e suas prioridades; em D&D 3.5, respeitar edição e Regras da Casa da campanha. | Comando usual do Mestre 0.6.18; depende de acesso às fontes. |
| **“Atualize a fila”** | Levantar ou atualizar a fila do Sistema Visual, sem produzir imagens por esse pedido isolado. | SV-2.0, `fontes-gerador/paginas/3fec6b4691e281cc914ce222f7e2f178.md`; quando aplicável. |
| **“Execute o SV”** | Conferir acervo, prioridades e produzir o próximo lote no limite do protocolo e do mandato. É operação própria, fora da narração e da preparação. | SV-2.0, mesmo arquivo acima; depende de recursos disponíveis. |

As formas de preparação e retomada estão em [método](Metodo-Inteligencia-Dramatica-V7.2.md), [protocolo](Protocolo-Inteligencia-Dramatica-V7.2.md) e [preparação continuada](Preparacao-Continuada-Inteligencia-Dramatica-V7.2.md). Os comandos do Mestre foram conferidos no espelho `integracoes/mestre-dnd-35/candidato/skills/mestragem-autonoma/SKILL.md`, identificado no repositório como versão publicada 0.6.18; sua disponibilidade em outra instalação deve ser verificada. O modelo de encerramento e o SV têm autoridades próprias.

**Procedimentos e limites:** “corrija” ou “audite” um trabalho em curso podem retomar seu ciclo; não são aprovações. Um aceite expresso só autoriza a próxima etapa de fechamento nos termos da campanha. O CP11, quando adotado, requer recibo CP10 efetivo e a autorização posterior exigida; não é acionado por um pedido genérico de preparação. Não foi identificado nesta base um comando predefinido para **finalizar a campanha**; o pedido deve ser esclarecido pelo objeto e pelas normas, sem confundi-lo com finalizar sessão. Este catálogo não transforma nomes de procedimentos ou utilitários de terminal em comandos narrativos fictícios.

## Inteligência dramática

Conjunto de critérios, procedimentos e recursos para conceber, desenvolver e examinar conflitos, campanhas e aventuras de RPG e fornecer à mestragem o contexto necessário para interpretá-los. Na V7.2, opera sempre a partir de uma perspectiva heroica ou épica e fundamenta a criação em cenário preexistente, período, fontes, regras, causalidade, personagens, escolhas dos jogadores e consequências. Não é sinônimo de um modelo de IA, nem garantia de qualidade literária ou de funcionamento em jogo.

## Comunidade no conflito da campanha

Coletividade identificável com vínculos e alguma forma reconhecível de vida social, que pode ser uma aldeia, povo, ordem, guilda, clã ou outra formação, inclusive informal ou dispersa. O conflito central põe em jogo sua vida compartilhada ou algum bem comum, com mecanismo fundamentado e, quando houver dados pessoais, vínculo ao protagonista; não basta um NPC adicional ou um nome sem coletividade demonstrada. Na concepção parcial autorizada sem personagem ou biografia, essa integração pessoal permanece pendente. A definição, o alcance e as salvaguardas estão no [método, seção 3.2B](Metodo-Inteligencia-Dramatica-V7.2.md#32b-perspectiva-heroica-progressão-e-limites-da-matéria-nova). Não há número mínimo fixado de integrantes nem obrigação de envolver a comunidade diretamente em cada cena.

## Questão central, elo explicativo e etapa de investigação

Uma **questão central substantiva** é uma pergunta material que a preparação precisa esclarecer; não se subdivide a mesma questão apenas para reiniciar contagens. Um **elo explicativo** é uma ação, causa ou finalidade que explica essa questão. Uma **etapa de investigação** é uma condição distinta de informação, acesso ou ação indispensável à condição seguinte ou à conclusão. Os tetos, a contagem de ramos, a parada explicativa, a preservação de fatos existentes e as exceções são definidos no [método, seção 3.2B](Metodo-Inteligencia-Dramatica-V7.2.md#32b-perspectiva-heroica-progressão-e-limites-da-matéria-nova); estes termos não criam limites para cenas ou escolhas do jogador.

## Campanha

Para a concepção V7.2, uma campanha tem um **núcleo dramático** que lhe dá identidade, uma trama principal e uma progressão planejada de aventuras. O núcleo e a trama organizam o conjunto; cada aventura desenvolve uma situação com começo, desenvolvimento e possibilidades de desfecho próprios.

Como experiência de jogo, a campanha compreende aventuras primárias e secundárias, personagens, acontecimentos e consequências na continuidade do mundo. Não se mede pelo número de sessões ou arquivos. Em campanha integral longa, planejar e preparar as primárias inicialmente previstas até a culminação e o estoque secundário previsto no mandato, sob pressupostos identificados; não fragmentar uma crise para preencher quantidade. Aventuras não previstas podem surgir depois. A história jogada não está inteiramente escrita de antemão.

## Núcleo dramático

Conjunto de elementos centrais que dá identidade à campanha e capacidade de gerar conflitos, situações e aventuras conectadas. Inclui protagonistas e antecedentes relevantes, grande vilão individual, oposição maligna central, interesses, relações significativas e aquilo que está em jogo. A biografia pode fornecer a semente do núcleo, mas não precisa trazer pronta toda a campanha, revelar todos os antagonistas ou determinar a atuação futura do jogador.

Na preparação, o conflito dramático central, seus participantes e seus objetivos devem ser desenvolvidos no escopo necessário. Em uma campanha com mais de um protagonista, suas histórias individuais podem contribuir para uma história ou vínculo comum, conforme a proposta de jogo. O núcleo pode permanecer fértil durante uma campanha longa; isso não exige impedir sua eventual resolução nem negar as consequências das escolhas dos jogadores.

## Distinção entre os três sentidos de núcleo

A palavra “núcleo” aparece em instrumentos diferentes do projeto. A identidade de nomes não transforma as três coisas em um único registro ou proprietário:

1. **Núcleo dramático:** centro de identidade da campanha — protagonistas, oposição, interesses, relações e bens em jogo — que pode sustentar uma progressão de aventuras. É conteúdo de concepção e se relaciona com o Livro, conforme a arquitetura efetivamente adotada.
2. **Núcleo Narrativo:** no componente **Núcleos** do Gerador, registro de um processo continuado e de sua história operacional, conforme a [arquitetura](Arquitetura-Integrada-Gerador-V2.2.md). Pode relacionar-se ao conflito central, mas não precisa ser a própria campanha nem substitui o núcleo dramático.
3. **Núcleo de atuação:** seleção ou referências dos dados necessários para interpretar um agente num momento, inclusive lealdades e conhecimento válidos. O campo `agentes.<id>.nucleo` do compilador enumera fontes dessa seleção; ele não cria um Núcleo Narrativo nem representa por si o núcleo dramático.

A localização e a autoridade de cada informação devem seguir as fontes efetivamente adotadas pela campanha; esta distinção não cria fontes concorrentes nem altera a arquitetura.

## Drama principal ou conflito dramático central

A oposição central escolhida para organizar a campanha, envolvendo um ou mais protagonistas, ao menos um grande vilão individual identificável e, quando pertinentes, outros antagonistas, grupos ou instituições, seus objetivos ou ações conflitantes e aquilo que está em risco. A V7.2 exige maldade concreta na oposição central, demonstrada por atos e fins; isso não torna todos os demais envolvidos igualmente maus. Protagonistas e antagonistas não precisam conhecer-se ou enfrentar-se pessoalmente desde o início.

Para compreendê-lo, identificar quem participa, o que cada parte busca, por que seus fins, ações ou meios entram em oposição e quais consequências podem ocorrer. O conflito pode ter dimensão pessoal, política, coletiva, sobrenatural ou combinação delas. Outras forças podem influenciá-lo; não é apenas o tema, a biografia, o incidente inaugural ou o nome de um objeto. Um antagonista secundário não é automaticamente maligno, e o conflito não determina um desfecho.

Neste dicionário, **drama principal** e **conflito dramático central** designam a mesma referência de trabalho. Essa definição não pretende fixar um sentido universal para a palavra “drama” na teoria literária.

## Trama principal

**Definição de trabalho:** a trama principal de uma campanha é a organização dos acontecimentos, das ações dos protagonistas, antagonistas e demais agentes e de suas relações e consequências que constituem a linha central da história. Inclui uma situação, os objetivos das partes, acontecimentos decisivos e suas possíveis consequências e desfechos. O conflito central integra essa estrutura, mas não é toda a trama. A síntese verbal da trama também não é a trama completa.

No RPG, uma trama principal pode e deve ser concebida antecipadamente no escopo escolhido: sua preparação estabelece antecedentes, situação, agentes, causas, planos e possibilidades de acontecimentos e desfechos. A história efetivamente jogada dependerá também das escolhas dos jogadores e das consequências resolvidas; não se devem presumir suas decisões para garantir uma sequência.

## Tipo de situação dramática

Categoria descritiva de relação entre agentes, bens, ações ou circunstâncias. Uma categoria não constitui, sozinha, um acontecimento, núcleo, trama ou história. Uma situação concreta identifica participantes, contexto, condições e consequências possíveis.

## Arranjo de situações dramáticas

Conjunto identificado de situações concretas e suas relações causais, temporais, simultâneas, condicionais ou de outro tipo fundamentado, concebido para informar núcleo ou trama. As posições não impõem atos nem ordem de jogo. Na V7.2, arranjos são auxiliares quando pertinentes e não há teto geral de cinco situações para a trama. Rótulos ainda não desenvolvidos não provam unidade nem qualidade.

## Preparação profunda do núcleo e da trama

Trabalho de conceber, auditar integralmente a concepção inicial, desenvolver em prosa, auditar novamente e qualificar o núcleo dramático e a trama principal no alcance da experiência solicitada, antes da preparação das aventuras que dependem deles. Registros e matrizes auxiliam a construção e a recuperação; não substituem o conteúdo narrativo. As distinções entre núcleo, trama e progressão permanecem. A profundidade é julgada pela necessidade e pela promessa, não por uma quantidade universal de texto.

## Registro de verificação do núcleo e da trama

Registro rastreável da evidência, das fontes e versões, dos critérios, achados, correções, pendências e decisão de passagem relativos à base dramática. É insumo para quem prepara e pode remeter aos textos proprietários; não é, por si, fonte canônica nem prova de que uma IA o leu. Pode conter segredos, conforme destinatário. Uma crítica pela própria IA é autoverificação, não avaliação independente.

## Aptidão da base dramática para a preparação

Parecer de que núcleo e trama, na versão, corte e escopo identificados, passaram pela verificação aplicável e possuem sustentação suficiente para a etapa de preparação dependente. Uma dependência indispensável ausente impede a passagem da parte afetada. Esse parecer é distinto da **aprovação ou homologação** da autoridade, quando exigida, e não equivale à prontidão de uma aventura, qualidade garantida, fato jogado ou integração executada. Mudanças materiais exigem revalidar o que depende delas.

## Progressão da campanha

Organização planejada das aventuras primárias que desenvolvem a trama principal desde a situação inicial até uma culminação prevista. Identifica ordem de referência, problema e função de cada unidade, condições, consequências e relações materiais com o centro e com outras aventuras. Uma ligação pode envolver causa, ação, informação, recurso ou consequência; mera repetição de tema ou nome não demonstra impacto relevante.

A ordem prevista admite ações inesperadas, mudança de condições, caminhos alternativos fundamentados e fim antecipado. Na preparação inicial integral longa, todas as primárias inicialmente planejadas são desenvolvidas até a culminação; não se pretende prever todas as futuras. Uma cena cotidiana não precisa avançar o conflito.

## Aventura

Unidade de jogo organizada em torno de uma situação, problema, objetivo ou exploração, com possibilidades de entrada, desenvolvimento e algum tipo de desfecho ou interrupção decorrente dos acontecimentos. Pode durar parte de uma sessão ou várias sessões. Uma aventura pode conter capítulos, locais, cenas e encontros; cada menção a um personagem, pista ou local não se transforma automaticamente numa aventura inteira.

No Gerador V7.2, uma aventura oferecida para jogo ou contada no estoque deve estar pronta no escopo e contexto declarados. Uma ideia ou trabalho de preparação pendente pode ser registrado para continuidade do trabalho, sem constituir categoria de aventura ou oferta pronta.

## Aventura primária

Unidade da progressão da trama principal: possui questão própria e uma função material na linha que parte da situação inicial e se aproxima de uma culminação. Suas ligações, condições e possíveis efeitos devem estar fundamentados. A ordem planejada orienta a preparação, sem impor escolhas ou anular consequências legítimas.

## Aventura secundária

Unidade com situação, desenvolvimento e desfechos próprios que não ocupa uma posição necessária na sequência progressiva da trama principal. É opcional para o jogador, pode afetar pessoas, recursos e o mundo, e não precisa ser segredo, missão de combate ou pista da trama principal. Prefere-se duração breve, sem proibir aventuras longas quando fizer sentido. Veja [aventuras secundárias](Aventuras-Secundarias-V7.2.md).

## Prontidão de uma aventura

Aventura desenvolvida e preparada para ser conduzida no contexto e no sistema declarados, com material e dependências indispensáveis disponíveis. Deve apresentar começo, desenvolvimento e possibilidades de desfecho; a situação e sua origem; agentes, fins e conhecimento; locais, acessos, desafios e informações pertinentes; consequências e conexões; e os elementos de regras necessários ao escopo. A profundidade e os materiais específicos dependem da aventura.

Uma aventura criada pelo próprio Mestre ou por uma ferramenta pode estar pronta para jogar; isso não significa que seja oficial, publicada ou comprada. Uma aventura publicada pode ser oficial ou independente, conforme sua origem.

Estar preparada por completo não significa que toda ação imaginável foi antecipada ou que há um final único. Não exige que o jogador já tenha aceitado uma missão ou que o personagem esteja fisicamente no local. Também não significa automaticamente homologada nem garante ausência de erros.

O estado de preparação para condução e o parecer sobre adequação narrativa à promessa são juízos distintos. Uma aventura pode estar pronta para jogar e ainda receber parecer narrativo insuficiente para uma promessa de certa qualidade ou escala. A avaliação deve indicar o recorte, as passagens e as razões do parecer.

Uma aventura pronta no contexto em que foi preparada pode exigir revalidação ou adaptação quando seus pressupostos mudarem. A indisponibilidade no mundo e a participação são dimensões distintas da preparação.

## Preparação de campanha e de aventura

Trabalho anterior ao jogo de conceber, pesquisar, organizar, desenvolver e conferir as situações, causas, agentes, conhecimentos, regras e possíveis consequências necessários ao escopo pretendido. A preparação da campanha estabelece e coordena sua estrutura e seus processos; a de uma aventura desenvolve uma unidade de jogo e seus vínculos. Preparar não equivale a jogar, avançar o tempo ficcional, decidir pelos jogadores ou registrar automaticamente novos fatos ocorridos.

## Situação

Conjunto de condições, agentes, lugar ou circunstâncias e processos relevantes para uma parte da aventura em determinado estado. Uma situação pode produzir várias cenas ou ser atravessada sem uma cena específica; sua preparação não fixa antecipadamente as decisões dos protagonistas. Não é sinônimo obrigatório de uma aventura inteira.

## Encontro

Interação ou desafio situado em que personagens, agentes, ambiente ou obstáculos se encontram sob certas condições. Pode envolver combate, investigação, negociação, exploração ou outras formas de ação conforme o jogo. As regras específicas do sistema podem empregar a palavra com alcance próprio.

## Dossiê de agente e núcleo de atuação

**Dossiê de agente** é o conjunto organizado ou referenciado de informações necessárias à preparação e interpretação de uma pessoa, criatura, grupo ou instituição: situação, história pertinente, fins, meios, limites, relações, conhecimentos e fatos reservados. Pode incluir ou referenciar material mecânico de sua fonte responsável.

**Núcleo de atuação** é a parte do dossiê que reúne ou referencia os dados válidos que podem condicionar a atuação de um agente cuja interpretação cabe à condução no recorte pertinente. Inclui lealdades e segredos quando influírem naquela interação. É material reservado à função autorizada quando sua divulgação não estiver permitida; não é o mesmo que a aparência percebida pelo jogador.

Um personagem controlado por jogador também participa de situações, mas sua conduta futura não pertence ao condutor. Seu registro reúne os fatos, conhecimentos e intenções já estabelecidos e autorizados, sem atribuir pensamentos, falas, táticas ou decisões. Se uma interface técnica usar o nome `nucleo` para referenciar dados de todo participante, isso não transfere o controle do personagem.

## Contexto de situação

Conjunto fundamentado de dados necessários para interpretar e resolver uma situação num estado e momento determinados, incluindo, conforme o caso, participantes, núcleos de atuação, conhecimentos, processos, fatos, regras, fontes e revisões. É derivado das fontes e do estado pertinente; não se torna uma autoridade canônica independente. Um contexto pode ser montado manualmente ou por uma integração, sem garantia automática de cobertura completa.

## Dependência de contexto

Relação identificada entre uma situação ou decisão e uma informação, agente, processo, regra, estado ou fonte necessária para tratá-la. Uma referência indica o que é necessário, sua origem e, quando aplicável, sua validade; não prova que todas as dependências possíveis foram identificadas. Se um dado indispensável faltar, a resolução que dele depende permanece pendente, sem impedir automaticamente o que for independente.

## Consolidado

Conteúdo cujas definições previstas para um **escopo identificável** foram estabelecidas e reunidas em um conjunto organizado. Uma definição, decisão ou divergência ainda pendente **não está consolidada** apenas porque foi anotada ou listada.

Se algumas partes estiverem definidas e outras ainda estiverem pendentes dentro do escopo, as partes concluídas podem ser identificadas como consolidadas, mas o conjunto deverá ser descrito como **parcialmente consolidado**, com indicação do que falta. Assuntos que não fazem parte do escopo não impedem sua consolidação; uma pendência pertencente ao próprio escopo não deve ser excluída apenas para declarar o conjunto concluído.

Consolidado não significa imune a revisão, nem equivale automaticamente a homologado ou pronto para jogar. Se um processo específico tiver critérios próprios de uso do termo, deve-se identificar e respeitar esse contexto, sem presumir que ele já satisfaça o sentido aqui estabelecido.

## Homologado

Adjetivo para um objeto, versão e escopo que passaram pelo procedimento de homologação aplicável e receberam a decisão da autoridade competente, com critérios e evidências pertinentes identificáveis. Pode-se homologar, por exemplo, uma concepção ou uma aventura, desde que o objeto fique claro. A homologação de uma concepção não certifica que uma aventura pronta já exista.

O termo não é sinônimo automático de consolidado, verdade factual ou garantia de ausência de erros. Esta definição não impõe homologação a todo trabalho nem substitui as regras específicas de uma campanha.

## Ciclo de preparação

Unidade de trabalho para conceber, recuperar, completar ou revisar preparação de uma campanha, delimitada por mandato, escopo, corte, produtos, estado e fontes. Sua identidade e persistência seguem os instrumentos adotados. Retomar, corrigir ou auditar o mesmo ciclo não cria automaticamente um ciclo ou lote novo. Preparação não é a própria sessão nem avanço ficcional.

## Horizonte preparado

Conjunto delimitado de situações e recursos suficientemente preparados para possibilidades de jogo no recorte indicado, com seus acessos, condições de validade e pendências. Sua organização em frentes, regiões ou outra forma, bem como suas metas, pertence ao perfil da campanha. Não é previsão do caminho que o jogador tomará e não equivale a um estoque de aventuras prontas.

## Frente de jogo

Linha de situações, forças ou oportunidades de um horizonte, organizada por conflito, tema, região ou outro critério adotado. Uma frente não é obrigatoriamente uma aventura; uma aventura pode conter várias situações e relacionar-se com mais de uma frente. A contagem segue o critério adotado, sem multiplicar a mesma unidade.

## Estoque de aventuras

Conjunto de aventuras preparadas por completo e ainda não iniciadas, com identidade e validade demonstradas no escopo da campanha. Pode conter unidades prontas em diferentes regiões; o subconjunto elegível ao momento requer disponibilidade e acesso conforme o corte. Distinguir esses totais e não contar esboços ou duplicatas. O estoque e seus limiares são diferentes da cobertura de situações do horizonte.

## Gatilho e oportunidade de aventura

Gatilho é uma condição, ação ou acontecimento identificável que torna possível apresentar ao personagem um sinal da situação preparada. Oportunidade é a possibilidade situada de conhecê-la e agir, dentro do que as pessoas sabem e dos meios disponíveis. O gatilho não decide pelo jogador nem prova que a aventura começou; uma busca por rumores em canal capaz de transmitir uma oportunidade pertinente deve produzir a informação que esse canal realmente pode fornecer.

## Sincronização causal e temporal

Conferência e eventual processamento de marcos e processos relevantes até um ponto ficcional efetivamente autorizado, respeitando causas, ordem de acontecimentos, recursos e conhecimentos em cada momento. Fazer uma preparação ou editar um documento não avança o tempo por si. Em jogos sem relógio definido, a ordem por eventos pode substituir uma data precisa; o processo pára onde faltar base ou decisão necessária.

## Relação entre os termos

O núcleo dramático dá identidade à campanha. O drama principal explicita a oposição; a trama principal organiza agentes, acontecimentos, ações e relações; a progressão planeja aventuras primárias desde o início até uma culminação. Aventuras secundárias têm outra função no mundo. Ambas exigem preparação por completo no escopo e pressupostos declarados. Consolidar e homologar descrevem estados diferentes.

## Protagonista, jogador e agência

Protagonista é o personagem central de um jogador. O jogador decide suas ações, falas, pensamentos e escolhas; agência é a possibilidade efetiva de escolher e produzir consequências segundo as circunstâncias e regras. Uma oportunidade preparada não obriga sua aceitação nem garante êxito.

## Biografia e vínculo biográfico

Biografia reúne antecedentes estabelecidos e autorizados. Vínculo biográfico é uma relação fundamentada entre esses antecedentes e o conflito ou seus agentes. Uma lacuna não autoriza inventar passado, alterar fatos ou decidir o futuro do personagem; se a concepção parcial sem biografia for autorizada, o vínculo dependente permanece pendente.

## Antagonista, grande vilão e vilão de aventura

Antagonista é agente que se opõe a um objetivo ou ação; nem todo antagonista é maligno. Grande vilão é a oposição individual maligna central quando exigida pela campanha. Vilão de aventura exerce oposição relevante em uma unidade; os papéis podem coincidir.

## Objetivo, motivo, plano, meios e limites

Objetivo é o que um agente quer alcançar; motivo, por que o deseja; plano, o que pretende fazer; meios, os recursos de que dispõe; limites, as condições que restringem sua ação. Nenhum plano é ocorrência confirmada. O agente pode errar, recuar ou mudar de meio conforme circunstâncias e conhecimento.

## Oposição persistente

Disposição fundamentada de perseguir um propósito enquanto o agente quiser e puder fazê-lo. Não é invulnerabilidade, retorno garantido ou derrota impossível. Recuo, acordo parcial, rendição ou renúncia podem decorrer coerentemente das condições efetivas; exortação moral simples não obriga a abandonar propósito maligno decidido.

## Processo autônomo, tarefa pontual e acontecimento externo

Processo autônomo é atividade continuada de agente ou mecanismo conforme condições, meios, conhecimento e tempo; quando acompanhado como Núcleo Narrativo, possui registro próprio na arquitetura adotada. Tarefa pontual é incumbência ou atividade acompanhável sem exigir processo continuado. Acontecimento externo é ocorrência pertinente fora da cena do protagonista. Os três podem exigir exame temporal e produzir consequências, mas não são sinônimos.

## Conhecimento situado

Informação ou crença que um agente possui em determinado marco, com origem, canal e limites. A verdade reservada ao Mestre não é automaticamente conhecida por NPCs ou pelo jogador; informação comunicada posteriormente não fundamenta uma decisão anterior.

## Trama de aventura e desdobramento

Trama de aventura é a organização das ações, agentes, relações e consequências de uma unidade, distinta da trama principal e ligada a ela quando pertinente. Desdobramento é mudança possível e fundamentada no conflito, estado, meios, relações ou oportunidades; a repetição de uma tarefa com nomes diferentes não demonstra, por si, um desenvolvimento novo.

## Culminação, condição de encerramento e desfecho

Culminação é situação de resolução possível; condição de encerramento é o estado que resolve ou transforma o conflito no alcance identificado; desfecho é o resultado efetivo ou condicionado dessa resolução. Uma culminação preparada não impõe cena ou resultado único.

## Vitória antecipada e consequência

Vitória antecipada legítima é resolução obtida antes da ordem imaginada por meios válidos e efeitos reais. Consequência é mudança fundamentada por ação, inação ou processo. Não anular vitória nem criar retorno ou hierarquia somente para prolongar a campanha.

## Pista, fonte e oportunidade

Fonte é pessoa, registro, objeto ou ocorrência capaz de fornecer informação; pista é indício que pode orientar uma conclusão. Uma fonte legitimamente acessível e suficiente pode ser conclusiva. Oportunidade é condição concreta de atuação; uma via é um caminho plausível de acesso, meios e ações, sem garantia de êxito ou exclusão de soluções imprevistas.

## Fato, relato, hipótese e plano

Fato é estado ou ocorrência estabelecida pela autoridade pertinente; relato é afirmação de uma fonte; hipótese é explicação ainda não estabelecida; plano é intenção de agir. Preparação e plausibilidade não convertem, por si, hipótese ou plano em acontecimento.

## Cânone, adaptação e criação

Cânone é o que a fonte adotada estabelece no recorte; adaptação é emprego modificado identificado; criação é matéria nova autorizada para a campanha. Referenciar uma fonte não comprova sua consulta nem autoriza mudar passado estabelecido.

## Informação reservada e informação disponível

Informação reservada integra a preparação ou condução sem divulgação automática; informação disponível ao jogador foi autorizada ou legitimamente revelada. O estado de conhecimento do personagem é situado. Um arquivo, rótulo ou chamada de ferramenta não prova que a interface preserve sigilo.

## Corte ficcional, intervalo e marco processado

Corte é o ponto ou estado ficcional de referência, com a precisão comprovada. Intervalo é o tempo ou sequência entre marcos. Último marco processado é o ponto até o qual um processo foi efetivamente examinado e registrado; ele pode diferir do corte geral. Tempo administrativo não é tempo ficcional.

## Registro de execução e checkpoint de preparação

Registro de execução reúne produtos realmente criados, fontes, versões, decisões, provas, pendências e próximo passo. Checkpoint é barreira de produção, conferência, persistência e leitura de retorno para um escopo definido. Não é transcrição de mensagens inexistentes nem armazenamento integral do pensamento interno.

## Verificação, revalidação e evidência de gravação

Verificação confronta produto com critérios e fontes; revalidação examina o que mudou após alteração de estado ou versão. Evidência de gravação sustenta que o conteúdo foi escrito e recuperado no destino e revisão indicados. Uma intenção, botão ou rótulo de conclusão não constitui prova.

## Autorização e continuação automática

Autorização delimita o trabalho que pode ser executado. Continuação automática é passagem após verificações dentro de mandato previamente autorizado; não é aprovação humana inferida por silêncio. Quando normas ou decisão pertencente ao jogador exigirem aceite, respeitar o ato efetivo. Homologação tem o sentido próprio já definido neste dicionário.

## Retomada e encaminhamento de continuidade

Retomada recupera identidade, última etapa íntegra, produtos, fontes, versões e pendências, e prossegue o mesmo ciclo quando apropriado. Encaminhamento de continuidade registra necessidade concreta de preparação e referências após processamento do mundo; não é aventura pronta nem fato jogado novo por sua simples existência.

## Autoverificação, auditoria, contraprova e teste de jogo

Autoverificação é revisão pelo próprio produtor; auditoria confronta um objeto com critérios e evidências; contraprova examina um caso capaz de fragilizar a conclusão; teste de jogo observa comportamento em partida ou simulação identificada. São atividades distintas e nenhuma garante ausência absoluta de erro ou qualidade estética.
