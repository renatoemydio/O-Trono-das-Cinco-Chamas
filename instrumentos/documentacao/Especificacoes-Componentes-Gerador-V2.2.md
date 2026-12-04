# Especificações dos componentes — Gerador V2.2

Este documento especifica as funções dos seis componentes e sua operação entre Livro, Atlas, Aventuras, Núcleos, Preparação e Histórico. O modelo é documental e não assegura por si que todos os campos ou funções estejam implementados. Fontes e regras adotadas pela instância podem exigir mais detalhes.

Para preservar a referência campo a campo, foram derivados inventários das 807 entradas das matrizes históricas H-01–H-06: [Livro](campos/Inventario-Campos-livro-V2.md), [Atlas](campos/Inventario-Campos-atlas-V2.md), [Aventuras](campos/Inventario-Campos-aventuras-V2.md), [Núcleos](campos/Inventario-Campos-nucleos-V2.md), [Preparação](campos/Inventario-Campos-preparacao-V2.md) e [Histórico](campos/Inventario-Campos-historico-V2.md). Conservam nomes gerais, qualificação proposta, seção e referência à fonte; excluem nomes particulares. São instrumentos para verificar o que se aplica por tipo e fase, não obrigação de criar 807 propriedades físicas ou perguntar 807 itens. A seleção automática foi conferida pela contagem e por inspeção, mas não substitui auditoria semântica de cada item, nem demonstra que todos estão executados nos modelos ou programas.

## Padrão comum dos registros

Cada registro relevante deve permitir identificar: código e classe efetivamente atribuídos; nome funcional; estado documental e revisão; fonte precisa e proveniência (cânone, adaptação ou criação); data ou intervalo ficcional com sua precisão; autor e tempo administrativo quando necessários; conteúdo reservado e destinatário; referências e vínculos realmente aplicáveis; pendências, critérios de prontidão e provas. Identidade, nome, localização física e papel não são a mesma coisa. Condicional significa preencher quando a condição existe, não fabricar informação. Registrar o motivo quando uma característica não se aplica; se a informação é necessária e desconhecida, registrar lacuna.

Estado do registro, estado no mundo e estado de uma operação são distintos. A edição documental não avança o tempo ficcional. Correção deixa trilha, não reescreve o que aconteceu. Informações sobre um mesmo evento podem constar de componentes diferentes por aspectos distintos e com referência cruzada; não criam várias autoridades concorrentes. Nenhum campo exige uma propriedade física específica se uma representação documental fiel e recuperável for mais adequada.

## Livro

**Origem** estabelece a matriz causal e o retrato inicial: promessa; contexto e fontes; história anterior pertinente; núcleo dramático; trama e conflitos; agentes, fins, meios e conhecimentos; relações com mundo e protagonista quando disponíveis; segredos; planos e estratégias; situação inicial; possibilidades condicionais. A progressão V7 organiza aventuras e culminação sem fixar escolhas. A biografia e ficha não são inventadas para completar o Livro.

**Evolução** documenta alteração estrutural efetivamente produzida, com causa, momento, fontes, estado anterior e novo, efeitos nos conflitos, vínculos a fatos e revisão. A Origem é preservada como retrato de partida; corrigir erro exige trilha e não transforma revisão em acontecimento. Não dar a um plano o estatuto de evento. O Atlas mantém os estados das entidades; o Histórico, o que foi jogado; Núcleos, processos fora de cena; o Livro registra o significado estrutural do que mudou.

## Atlas

Organizar referências de geografia e localidades, pessoas e criaturas, organizações, povos e culturas, objetos, magia/religião/cosmologia e história do mundo. Registrar separadamente relações, mudanças de estado e conhecimento no tempo. Não é necessário criar dez bancos físicos: são categorias lógicas.

Para cada entidade distinguir identidade estável, nomes e aliases, tipo, descrição, origem, fontes, condição e localização por instante, relações, capacidades pertinentes, conhecimento situado, recursos e referências às causas das mudanças. Atribuir somente o nível de detalhe exigido pela consulta, interação ou uso tático. Para criatura em conflito, consultar regras e estatísticas da edição; não inventar recursos. Reconciliar nomes possivelmente equivalentes antes de criar duplicata; mudanças de nome, forma ou posse não criam necessariamente outra entidade.

Cada afirmação pode ser fato estabelecido, alegação, crença ou hipótese; conhecimento registra quem soube, de quê, por qual fonte e quando, sem presumir verdade. Um estado posterior não altera a situação anterior. Mídia e mapas são vinculados ao acervo e ao propósito; ausência de imagem por si não encerra preparo.

## Aventuras

Uma aventura tem identidade e tipo, origem e questão, ambiente e acesso, gatilhos, agentes e interesses, situações e desafios, informações, segredos, temporalidade, alternativas, riscos, regras e recursos, decisões possíveis e consequências. A primária tem função na progressão; a secundária não exige vínculo à trama principal. Registrar fontes, pressupostos, condições de uso e pendências. Um evento previsto não é fato jogado; um encontro, lugar ou pista não equivale automaticamente a uma aventura.

Distinguir trabalho de preparação pendente de uma unidade **pronta para o contexto declarado**; somente esta pode ser oferecida ou contada no estoque. Ambas as categorias exigem conteúdo suficiente às decisões e resoluções. Uma aventura pode estar preparada mas indisponível no mundo ou não ter sido escolhida; revalidar pressupostos alterados, preservando material ainda útil. O índice das secundárias é via de consulta, não proprietário concorrente.

## Núcleos

Um Núcleo acompanha processo autônomo, não equivale ao núcleo dramático da campanha. Registrar identidade, origem ou autorização causal, objetivo, critério de sucesso e encerramento, responsáveis ficcionais e documentais, meios e limites, dependências e fontes, tempo inicial, estado operacional, último instante realmente processado, próximo marco ou gatilho, política de verificação proporcional, custos pertinentes, bloqueios e consequências possíveis.

Separar intenção, ação tentada, resolução e consequência. Processar marcos na ordem dos tempos e condições efetivamente alcançados; quando algo exigir escolha livre do jogador ou dado externo não obtido, não antecipar resultado. Distância, envio, recebimento e compreensão de mensagem podem ocorrer em tempos diferentes. Registrar o histórico operacional no Núcleo; remeter ao Atlas mudanças de entidade e ao Livro transformações estruturais pertinentes. Nenhum programa aqui oferece execução contínua de NPCs ou avanço em segundo plano.

## Preparação

Registrar operação e gatilho, recorte e sessão-base ou situação inicial, tempo ficcional consolidado e alvo pretendido, fontes e revisões, protagonista e ficha quando necessários, agentes e conhecimentos, ameaças e conflitos, processos e marcos devidos, aventuras acessíveis ou condicionais, recursos, lacunas, horizonte, verificação, prontidão e próximo gatilho. Distinguir preparação de processamento de tempo: preparar uma possibilidade não significa que seu evento ocorreu nem que o relógio avançou.

Confrontar o estado com marcos que tenham chegado ao tempo ou condição pertinentes e resolver apenas aqueles fundamentados; se houver interrupção, manter o último ponto consolidado. Uma tarefa simples de uma etapa pode ser acompanhada como pontual; se exigir cadeia autônoma, decisões continuadas ou acompanhamento próprio, avaliar Núcleo com vínculo à origem. Não preencher tarefas ou contagens por formalidade. Situar cobertura de frentes e situações com os parâmetros efetivamente adotados e indicar o limite antes de uma decisão que exceda o preparo necessário.

## Histórico

Cada sessão real tem identidade, participantes, início e fim conhecidos, recorte temporal, origem e cobertura da transcrição, estado de preservação e indexação, ocorrências relevantes, efeitos, pendências e revisões. Há uma fonte literal preservada dos bytes recebidos, com importações e reconciliações rastreáveis; índice, resumo ou errata não a substituem. A completude depende de cotejo com material efetivamente disponível.

Uma mensagem **T** exige mensagem real acessível, autoria, posição e vínculo à sessão; uma ocorrência **I** seleciona interação ou acontecimento relevante, pode referir uma ou mais mensagens e pode receber várias classificações. Índices são meios de localização, não transcrição paralela nem prova de consequência. Falas iguais em posições distintas podem ser mensagens diferentes. Conciliação impede duplicar registro ou efeito sem apagar acontecimentos posteriores. O processo de fechamento segue os checkpoints efetivamente adotados; no perfil novo, consultar CP1–CP10 e a etapa posterior CP11.

## Relação com o método e os controles

A Inteligência Dramática concebe e revalida o conteúdo; o componente armazena cada aspecto sob seu proprietário. Identidades, operações, vínculos e pendências são coordenados pelo Controle; a ficha autorizada é proprietária do saldo mecânico. Ao identificar uma lacuna indispensável, recuperar fonte ou pedir dado e conter somente a resolução dependente. Não transformar a lista de campos em uma cadeia obrigatória de perguntas ao jogador: a IA recupera e preenche o que está comprovado.
