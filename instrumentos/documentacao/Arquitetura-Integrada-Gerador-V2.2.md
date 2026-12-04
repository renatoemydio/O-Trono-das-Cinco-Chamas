# Arquitetura integrada do Gerador V2.2

**Estado:** estrutura geral do Gerador para campanhas novas. Sua existência não reforma as normas nem constitui adoção automática por campanha existente. A presença de um modelo não constitui ratificação, abertura de sessão, prontidão para jogar ou instalação de software.

## 1. Autoridade e ingresso

Distinguir o Gerador, cada campanha constituída e seus serviços. O usuário pode pedir simplesmente “Prepare uma campanha” ou “Prepare a campanha”. Quem executa recupera a identidade, contexto e documentos pertinentes, esclarece apenas o indispensável e prossegue no que não depende da lacuna. A existência de uma instrução não comprova que um serviço a carregou.

Cada campanha registra sua identificação própria, repositório, ramo, fontes, edição e época, convenções, autoridades e instrumentos realmente adotados. A Constituição, Cartas e instrumentos ratificados de sua instância regem-na nos respectivos âmbitos; uma proposta ou fotografia não revoga a norma superior. Modelo narrativo ou ordem de aventuras não substitui a decisão do jogador. A progressão V7 é o método do Gerador para o trabalho novo sob este perfil; a norma geral da fonte comparada admite modelos de organização e progressão como facultativos. Não se atribui a uma campanha anterior uma adoção que ela não fez.

O modelo V2 é um rascunho parametrizável: preencher fontes, atos, destinatários e dependências; conferir instrumentos jurídicos e operacionais necessários antes de declarar a campanha constituída ou pronta. A fotografia contém as quatro Cartas históricas e títulos gerais selecionados, sem adoção automática; outros títulos e anexos permanecem em fontes externas. Em campanhas existentes, verificar compatibilidade, autorizações e estratégia específica: não migrar automaticamente nem reescrever sua história. O arquivo de origem das Cartas e seus anexos permanece preservado no Gerador; há dependências externas e não foi demonstrada equivalência campo a campo da nova estrutura com os 807 itens históricos.

## 2. Os seis componentes

| Componente | Responsabilidade principal |
| --- | --- |
| Livro | Origem e identidade estrutural: promessa, núcleo dramático e trama principal; evolução estrutural posterior identificada como tal. |
| Atlas | Pessoas, criaturas, lugares, objetos, relações, conhecimentos, condições, acervo e estados narrativos. |
| Aventuras | Unidades primárias e secundárias preparadas, seus gatilhos, agentes, situações, riscos, regras e consequências condicionais. |
| Núcleos | Processos, frentes e agentes autônomos: objetivos, recursos, limites, conhecimentos e evolução fundamentada. |
| Preparação | Integração dos demais componentes no horizonte de prontidão, necessidades de pesquisa, pressupostos e cobertura. |
| Histórico | Sessões, acontecimentos efetivos, fontes e transcrições realmente recebidas, preservadas e rastreáveis. |

Configuração, Governança, Controle, ficha, fontes e mídias são apoios e proprietários com âmbitos distintos, não componentes narrativos adicionais. Núcleo dramático e componente Núcleos são conceitos diferentes. Definir para cada informação seu proprietário canônico: documentos de ficção no repositório; saldo e estado mecânico na ficha adotada; cópias ou mídia em seu próprio destino; Controle guarda identidades, vínculos, operações e provas, não um saldo paralelo. Uma projeção ou índice não é prova autônoma do fato.

As funções, campos, estados e relações gerais constam nas [especificações dos componentes](Especificacoes-Componentes-Gerador-V2.2.md); são registros proporcionais à necessidade, não um questionário obrigatório ao jogador.

## 3. Inteligência Dramática e Preparação 2.0

A [Inteligência Dramática V7.2](Metodo-Inteligencia-Dramatica-V7.2.md) é método de concepção, preparação e continuidade, transversal aos seis componentes, não um sétimo componente. A função da Preparação 2.0 de integrar agentes, horizonte, situações, cobertura e prontidão é instrumento subordinado ao método adotado e às normas da campanha. O modelo apresenta como perfil de referência três frentes, quatro situações substanciais prontas ou encadeáveis por frente e aviso ao restarem duas ou antes de ultrapassar cobertura, a confirmar ou adaptar em cada instância; situações não são aventuras. Não inventar conteúdo para cumprir contagem.

Para criação integral longa, após reunir mundo, regras, fontes e dados necessários, conceber promessa, núcleo, trama e progressão até uma culminação e preparar as primárias inicialmente planejadas e o estoque secundário do mandato, sob pressupostos identificados. Pedido parcial permanece parcial. Na continuidade, recuperar fatos e cobertura, rever consequências e, quando pertinente, acrescentar uma primária por vez ou secundárias em lote autorizado; a preferência de ritmo é consultada quando ainda não resolvida e existir alternativa coerente. Uma aventura preparada pode deixar de ser aplicável sem invalidar a decisão do jogador. Vitória antecipada, fracasso e recusa legítimos são reconhecidos.

A classificação, a prontidão e o conteúdo das aventuras pertencem a Aventuras; o índice secundário localiza texto e gatilhos sem duplicar estado canônico. Preparação acompanha cobertura e validade, Atlas mantém entidades, Núcleos os processos e Histórico os fatos jogados. A referência de 20 a 30 secundárias para estoque amplo é configurável e não altera campanhas existentes; seguir [procedimento V7.2](Aventuras-Secundarias-V7.2.md).

Preservar perspectiva heroica ou épica, bem coletivo, oposição maligna persistente, combate substantivo no arco, fontes e regras; sem exigir escala mundial ou resultado fixo. A viabilidade de uma possibilidade de êxito deve ser fundamentada sob condições, particularmente em solo, sem prometer sucesso ou ajuda conveniente. Biografia e ficha reais fundamentam o que depender delas; concepção parcial autorizada pode precedê-las, com pendência explícita. Os limites V7 de três elos explicativos relevantes totais de matéria nova por questão central e de três etapas indispensáveis sucessivas em cada via conclusiva mantêm-se; uma fonte suficiente pode concluir.

## 4. Controles e identidade

Há cinco bancos lógicos: fila de numeração; registro de IDs; operações e efeitos; vínculos e referências; pendências e conciliação. O modelo V2 cria-os vazios, salvo filas iniciais sem emissão. O registro particionado v2 usa manifesto, faixas, fragmentos, catálogos e índices derivados; `registros.json` de identidade é descritor, não outro registro canônico. Cada instância recebe UUID provisório independente; IDs são emitidos pela fila conforme a campanha e permanecem inalteráveis. Nome igual não prova identidade.

Operações devem indicar causa, autoria, autorização, base, pré-condições, proprietário e evidências; o pacote preparado agrupa as alterações relacionadas no repositório, a ponta deve ser comparada antes da publicação e a escrita relida. Repetição exige conciliar causa e recibo; conflito exige reler e reconstruir. Um commit Git não torna atômicos os serviços externos. Os [contratos técnicos](Contratos-Operacionais-Gerador-V2.md) distinguem preparação local de publicação e implementação existente de capacidades pendentes. O formato genérico `rpg.*` deriva dos conceitos comparados e não é automaticamente interoperável com os registros particulares de uma campanha anterior.

## 5. Fontes, conhecimento e uso

Na retomada, identificar campanha e sessão, recuperar configuração, interação/marco, controle, ficha e preparação quando necessários. Reutilizar material válido. N0 usa contexto suficiente; N1 recupera fonte proprietária necessária; N2 verifica escopo antes de afirmar ausência; N3 aplica ainda contratos de ficha, efeitos ou decisões substanciais. Uma pesquisa literal num commit, quando realizada e integral nos textos abrangidos, é prova apenas para termos e arquivos examinados, não para semântica, PDFs, serviços externos ou conteúdo ausente. Índice vazio não demonstra inexistência.

Antes da primeira resposta investigativa substancial, verificar se o dossiê do foco cobre fontes, causalidade, cronologia, agentes e o que cada um sabe. Reutilizar enquanto adequado; diante de nova prova material ou lacuna, pesquisar e revisar. Distinguir fato, percepção, fala, hipótese, plano e acontecimento. NPCs têm fins, meios, limites e conhecimento próprios; o mundo progride por tempo e causas ficcionais. O jogador controla seu personagem; o Mestre não inventa suas falas, pensamentos, escolhas ou ações.

Se a ação atingir matéria indispensável sem cobertura, avisar sem revelar segredo, preservar a escolha e preparar o necessário; conter apenas a resolução dependente. Na ficha, usar o contrato e o adaptador realmente disponíveis e conferir identidade, estado e revisão; quando o serviço exigir pacote, assinaturas ou confirmação verificável, cumprir seus próprios requisitos. Não supor que uma ficha concreta, seu motor, IDs ou capacidades foram criados pelo modelo.

## 6. Sessão, encerramento e cópias

A [consolidação da ficha por sessão](Consolidacao-da-Ficha-por-Sessao.md) estabelece a última base validada para abertura e preparação. CP4 e CP5 conferem os efeitos comprovados da sessão contra a ficha no corte. CP10 vincula a consolidação efetiva ao recibo de fechamento e preserva ressalvas por escopo.

Durante o jogo, não presumir captura automática nem transcrever cada resposta por rotina. O jogador fornece o Markdown original; preservar os bytes recebidos, autoria, origem e hash, e verificar ordem, corte, anexos e eventual truncamento. Integridade do arquivo recebido não prova completude da conversa.

O perfil recomendado para novas campanhas adota o encerramento **CP1–CP10** e a rotina posterior CP11 detalhados em `configuracao/operacional/ENCERRAMENTO-CP1-CP10.md`: captura; mensagens; ocorrências seletivas; ficha; XP/companheiros; consequências; cópia; auditoria; continuidade; recibo; e atualização temporal posterior da sessão encerrada. Cada etapa depende da anterior e de aceite expresso posterior quando o perfil estiver adotado. Um pedido de finalizar inicia somente CP1; não inventar aceite, fala ou efeito. Campanha existente segue seu procedimento efetivamente adotado. Se o serviço de ficha ou cópia não permitir exportação e restauração comprováveis, registrar a pendência; cópia documental não restaura automaticamente estado externo.

O sistema visual é chamado quando aplicável, com acervo e fonte identificados, sem converter imagem em condição de jogo. Sistema, edição, época, fontes de regras, regras da casa e convenções visuais dependem de adoção específica. D&D 3.5 e outra edição não se tornam intercambiáveis por semelhança narrativa.

## 7. O que existe e o que permanece dependente

O repositório oferece modelos, criador de esqueleto, instrumentos documentais, inicialização de controle, preparação local de pacotes, busca literal local e, desde 5.4.0, bases completas e um gerador dos plugins específicos de Mestre e Ilustrador. A [etapa dos plugins](Geracao-Plugins-e-Escolha-Estetica.md) pergunta a estética ao jogador e a registra somente na campanha; os instrumentos visuais gerais mantêm seus processos sem estilo predefinido. O esqueleto sozinho não conclui essa etapa.

A execução depende de Python/Git e fonte disponíveis; pacote local não é plugin instalado. Os utilitários não criam repositório remoto, Projeto ChatGPT, ficha, NPCs, campanha preparada ou sessão. A publicação dos plugins é coordenada pela ferramenta disponível, com retorno e conexão verificados separadamente. Compatibilidade com adaptadores concretos e operação entre serviços dependem de verificações próprias. Testes locais e inspeção documental não provam aceitação de normas, funcionamento remoto, qualidade narrativa ou desempenho em mesa.
