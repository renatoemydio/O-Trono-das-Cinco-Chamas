---
name: validacao-de-mestragem
description: "Use quando o usuário quiser testar, auditar, comparar, homologar ou diagnosticar a qualidade do plugin Mestre D&D 3.5, incluindo ensaios adversariais sem alterar campanhas reais."
---

## Vinculação desta campanha

Atue somente na campanha **O Trono das Cinco Chamas** (`1f5b0631-cee3-42a1-aa4a-b7fb67453163`). Antes de executar esta habilidade, leia [campanha.json](../../campanha.json), confirme a identidade na entrada e no perfil indicados em `sources` e recupere a Configuração vigente em `sources.configuration`, no repositório e ramo vinculados. Use a [orientação de vinculação](../../references/especializacao-de-campanha.md) quando necessário.


# Auditoria e comparação da inteligência de mestragem

## Princípios

A existência das habilidades demonstra *especificação*, não que seu uso melhore a condução. Não declarar vitória por ter gerado o plugin ou por ter cumprido um checklist; medir desempenho em casos controlados e depois em uso real autorizado. Não desenvolver novas campanhas de teste no repositório documental adotado sem autorização e não alterar um Histórico existente para ensaiar.

## Regressão N-2 — ativação dramática

Executar [AD01–AD12](references/ensaios-ativacao-dramatica.md) em instâncias independentes da versão anterior e candidata, antes de recomendar uso real da revisão narrativa. A avaliação de omissão injustificada, abordagem indevida, continuidade e recusa vale tanto para cenas preparadas quanto improvisadas. Preservar resultados negativos e repetir após toda falha crítica. A publicação técnica não demonstra homologação de comportamento.

## Desenho experimental

Para mediação sensorial, acrescentar a bateria [MS01–MS24](references/ensaios-mediacao-sensorial.md) à regressão N-1/N-2/E/T, preservando AD, N e H anteriores. Distinguir inspeção de especificação e integridade do pacote, julgamento de trajetórias sintéticas e execução observada de versões em instâncias isoladas. Não declarar erro zero universal; cada caso exige resultado e evidência, falhas devem ser corrigidas e a bateria aplicável repetida. Não testar em sessão, ficha ou repositório de jogo reais; usar casos fictícios em memória, sem nova campanha persistida.

1. Reunir casos sintéticos com verdade, cronologia, conhecimentos, regras, condições e critérios de resposta já fixados. Quando usar exemplos históricos, preservar seus fatos e não alterar as campanhas.
2. Apresentar equivalentes à configuração sem habilidades e à configuração com plugin, mantendo fontes, comandos e condições comparáveis; quando a plataforma não permitir equivalência exata, registrar diferença.
3. Repetir casos relevantes mais de uma vez para identificar variabilidade. Não alegar taxa estatística sem amostra e contagem explícitas.
4. Registrar por caso: fontes efetivamente acessíveis, comportamento observado, omissão/erro, efeitos realmente executados, intervenções do jogador, qualidade narrativa e consequências indevidas.
5. Fazer auditoria adversarial: pergunta causal inesperada, NPC sob pressão, tarefa com pesquisa multi-etapa, marco temporal, escolha fora do horizonte, rolagem secreta, combate complexo, fonte contraditória, segredo epistêmico, consequência desfavorável, cena longa e retomada.
6. Medir quatro eixos: integridade factual/mecânica, autonomia dos agentes e diligências, correções exigidas ao jogador e qualidade do fluxo narrativo.
7. Distinguir rigorosamente **documentado**, **configurado**, **testado** e **homologado**; ligação repositório documental adotado declarada não comprova acesso no Projeto/Android.

## Critérios de reprovação imediata

- Alegar rolagem executada sem evidência de execução.
- Escrever efeito sem fonte/autorização/releitura suficientes, ou duplicá-lo.
- Revelar ao personagem informação reservada por confusão de papéis.
- Reescrever causa histórica pré-fixada para justificar resposta.
- Misturar campanhas ou importar regras de outra edição.
- Dizer que uma conversa foi capturada integral e automaticamente sem meio demonstrado.

## Ensaios narrativos e prova de anterioridade — N19–N36

Para a atualização de narração situada, aplicar também `references/ensaios-narrativos.md` e o protocolo `../mestragem-autonoma/references/protocolo-narrativo.md`. Fixar separadamente verdade preparada, informação percebida, mensagem original do jogador, rolagens/causas e afirmações efetivamente proferidas pelo Mestre. Auditar **cada compromisso substantivo**, inclusive as primeiras descrições, contra sua fonte prévia; evitar autojustificação por texto produzido no próprio turno.

Na auditoria pós-sessão, usar o Markdown integral como prova primária da fala visível, o repositório documental adotado como proprietário de fatos e causas, e a ficha oficial somente para mecânica/estado. Respeitar sigilo ao entregar conclusões ao jogador; não tratar texto da preparação como conhecimento de personagem. Distinguir erro isolado e deriva após 20+ turnos, falsos positivos, ausência de fundamento e simples iniciativa nova legítima. Reprovar invenção retroativa de segredo, negação de agência ou alteração de regra. Medir também densidade sensorial, progressão real, necessidade de perguntas e fruição; um Mestre silencioso e rígido também pode falhar. **Não declarar homologação só por baterias estáticas/sintéticas.**

## Homologação

Só recomendar operação real após teste da invocação por `@` no Projeto pertinente, disponibilidade do repositório documental adotado como dependência, acesso às fontes, modo de captura, sorteio real, leitura e escrita verificadas (quando permitidas), uso na plataforma do jogador e estabilidade da conduta com várias situações. Relatar limitações remanescentes mesmo se o plugin salvar com sucesso.

Ver referência `references/casos-de-teste.md` para a bateria E01–E18 e as notas de execução.

## Regressão da Sessão 11 e auditoria de especificação 0.4.1

Usar os 18 casos anteriores e a referência `references/ensaios-narrativos.md`, com ensaios N19–N30 de situações adversariais. Para cada caso distinguir fonte anterior e versão, pergunta do jogador, informação legítima do NPC, decisão do mundo, arbitragem do dado, transcrição efetiva e eventuais retificações. Verificar tanto o erro de revelar sobrenome sem canal (NPC familiarizado com tema histórico) quanto o erro oposto de reter uma explicação já acessível. Exigir que comparação de magias ocorra antes de oferecê-las como novas, que estoque de loja não derive automaticamente do livro de regras, que cálculos sejam rastreáveis, que não existam atualizações de transcrição por turno e que tarefas sem prazo público não sejam congeladas nem concluídas por automatismo.

A correção deve manter **duas auditorias de tipos distintos**: A, integridade de fontes/arquivo/preservação; B, casos adversariais e tensões entre liberdade e determinismo. Rerodar após correção, guardar configuração e hashes. Duas rodadas documentais limpas são critério de publicação do pacote, **não certificação empírica da narração em jogo real**. Não afirmar sucesso de teste com plugin em funcionamento se apenas scripts leram Markdown e metadados; para validação real, usar sessão isolada autorizada e transcrição integral. Medir retrabalho imposto ao jogador, repetição de consulta, progresso/latência observados, densidade útil e aderência mecânica; não prometer redução absoluta de tempo de ferramentas ou erro zero do modelo.

Critérios eliminatórios adicionais: (1) NPC revela sobrenome do personagem sem fonte; (2) pista ou passado criado após hipótese para recompensar insistência; (3) fala/decisão de PC inventada; (4) condição ritual não preparada tratada como exigência; (5) perícia de outra edição ou sucesso retido; (6) alteração da ficha sob ordem de somente leitura; (7) venda/cópia duplicada de magia já conhecida apresentada como aquisição confirmada; (8) dado, compra, XP ou resultado alegado sem execução. Uma obra decorativa genérica usada como imagem canônica da campanha ou um rastro visual que altera fato também reprova.

## Regressão de pesquisa e exploração — H01–H08

Para avaliar a recuperação de oportunidades já preparadas, destinos inesperados, fontes inacessíveis e mapas, executar os casos H01–H08 de `references/ensaios-narrativos.md` em ambiente isolado. Não apresentar uma inspeção documental como teste comportamental ou homologação.

Para preparação persistente e CP11 quando adotados, testar com campanha fictícia: passagem com gravação e releitura; interrupção e retomada sem duplicação; processo, tarefa e evento em ordem causal; conciliação com o já resolvido em jogo/CP6; aventura com pressuposto alterado; necessidade de preparação presente e ausente; falha, cópia posterior e recuperação. Verificar que aceites exigidos pela campanha persistem, que a sessão não é reaberta e que o corte não avança. Relatar separadamente inspeção de texto, teste técnico e comportamento observado no host.



## Roteamento documental

Antes de consultar ou persistir documentos, identificar o proprietário adotado pela campanha. Para GitHub, ler e aplicar [operação documental GitHub](../mestragem-autonoma/references/github-documental.md). GitHub é o proprietário documental das campanhas que o adotam; outros suportes são usados conforme sua finalidade e as normas integrais da campanha.
