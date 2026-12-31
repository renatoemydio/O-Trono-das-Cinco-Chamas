# Ficha 2.0 — Registro de decisões visuais, auditoria do motor e plano de correção

> **Etapa 1 · retomada da E1-02** — Consultar primeiro o [bloco de retomada do anexo de classes](AUDITORIA-GERADOR-FICHAS-BLOCO-1-E-MOTOR-2026-12-22-CLASSES.md) em main. Extrair entre os marcadores HTML RETOMADA e FIM RETOMADA. A partir de XVII-A, cada entrega atualiza o bloco e acrescenta a evidência no mesmo commit. O último lote confirmado prevalece sobre previsões anteriores. Usar §§50–52 e os lotes anteriores por dependência. Consolidar aqui ao mudar o escopo, a base ou o parecer.

> **Atualização de 26/12/2026 — [§35](#35-pendências-da-etapa-1-e-decisão-sobre-xp--26122026).** Pendências por tipo de conferência e deliberação de XP. A r100 é candidata de trabalho, não publicação. A ordem nova substitui a instrução de especializar o cálculo de XP por campanha.

**Projeto:** O Trono das Cinco Chamas — campanha `1f5b0631-cee3-42a1-aa4a-b7fb67453163`  
**Personagem de referência:** Aelar Valethor — `3ad564a8-ebff-41eb-8cb2-a8e7c1d6f70a`  
**Data do registro:** 22/12/2026  
**Origem:** deliberações e investigações conduzidas em conversa do Projeto ChatGPT nesta data, com referências a conversas anteriores sobre inventário, revisão 98 e revisão 99.  
**Proprietário dos dados mecânicos:** coleção **Ficha 2.0**, vinculada a `https://gerador-de-fichas-2.renatoemydio.chatgpt.site`. Este arquivo é **documento de acompanhamento**, não ficha substituta, regra da casa, autorização de modificação mecânica, adoção de suplemento ou homologação do motor.  
**Repositório documental:** `renatoemydio/O-Trono-das-Cinco-Chamas`, ramo `main`.  
**Estado geral:** desenho do Bloco 1 aprovado com ressalva de alinhamento; etapa 1 (auditoria) ainda incompleta; nenhuma correção de código ou ficha aprovada para execução como efeito deste documento.

> **Base para a próxima intervenção — 26/12/2026 · §34.** Antes de partir de qualquer análise histórica, confirmar o [manifesto da coleção](https://github.com/renatoemydio/Gerador-de-Campanha/blob/main/integracoes/ficha-2.0/BASE-COLECAO.json) no `main` atual **contra o aplicativo em produção**. Marco desta conferência: r99 / publicação 44. Ver §34 ao final para origem, controle, regressões e limites. Não usar r89, ZIP, `BASE.json` legado ou o número da ficha do personagem como base de trabalho. O marco não autoriza alteração na ficha, implementação mecânica nem publicação.

## 1. Finalidade e limites

Preservar decisões, análises, resultados relatados, pendências, provas exigidas e a sequência de trabalho, evitando perda de continuidade. **Não confundir**: (A) pedido ou decisão expressa do jogador, (B) observação extraída de print/exportação, (C) resultado relatado em auditoria anterior, (D) hipótese a verificar, (E) correção implementada e demonstrada. Registros do tipo C precisam ser reexecutados ou confrontados com o código exato antes de serem tratados como prova definitiva.

Fontes utilizadas ao longo da conversa: ZIP do código-fonte enviado pelo jogador; exportação da ficha enviada pelo jogador; prints do site indicando **revisão 99** e imagens de discussão do Bloco 1; livros D&D 3.5 disponibilizados no Projeto, especialmente *Livro do Jogador*, *Livro do Mestre* e *Livro Completo do Guerreiro*. Esta operação documental **não contém um hash comprovado do ZIP nem da exportação** e não comprova correspondência do ZIP com a revisão 99 publicada. Reobter identificadores e hashes quando as fontes forem novamente acessíveis. A imagem final de referência foi aprovada pelo usuário na conversa; seu caminho de sessão/local não é uma URL GitHub nem significa que tenha sido publicada neste repositório.

As normas de referência são D&D 3.5 e fontes autorizadas, ressalvadas as Regras da Casa efetivamente adotadas em `governanca/atos/` e `governanca/MANIFESTO-ADOTADOS.md`. Nenhuma diferença em relação ao livro autoriza mudança retroativa de ficha, gasto, escolha de progressão ou consumo de recurso sem análise e autorização próprias.

## 2. Decisões expressamente aprovadas — Bloco 1

**Terminologia:** o conjunto inferior de quadros chama-se **Bloco 1**. O **cabeçalho** é a área superior com nome do personagem, idade, altura, botões e dados de identificação. Não voltar a chamar o Bloco 1 de cabeçalho.

**Geometria invariável:** manter a dimensão total — **largura e altura externas** — do Bloco 1 na instalação efetiva. Não adotar uma altura especulativa de 176 ou 180 px: foi observado/relatado que os cartões do CSS têm altura mínima, mas não foi provada a altura real final em todas as condições. Medir no código e na renderização relevante, considerando configurações de tamanho de fonte, responsividade e dimensões do contêiner. Não ampliar o Bloco 1 para acomodar alterações.

**Hierarquia visual:** preservar a identidade do sistema (cores, bordas, tipografia, estilo dos botões), com tamanho tipográfico **de referência ligeiramente menor**, ajustável pelas configurações existentes; tamanhos de fonte equivalentes para dados equivalentes; mesma altura de botões comparáveis; espaçamentos reduzidos sem comprometer leitura, clique e acesso. Distinguir valores estáticos e clicáveis. Não eliminar ferramentas existentes.

**Distribuição aprovada, da esquerda para a direita:**
1. **Atributos**, em seis miniquadros (duas linhas de três), com valor do atributo e dois modificadores clicáveis por atributo;
2. **Estado físico** sobre **Resistências**, ambos na mesma coluna, com alturas proporcionais ao conteúdo;
3. **Combate**, mais estreito e com labels aproximados dos respectivos valores;
4. **Estatísticas**, também mais estreito e com labels aproximados dos respectivos valores;
5. **Carga** sobre **Tesouro**, em uma coluna compacta.

**Atributos:** utilizar terminologia clara para dois valores distintos, **Mod.** (modificador derivado do atributo, para cálculos que o utilizem) e **Teste** (bônus total aplicável especificamente ao teste de atributo, incluindo bônus compatíveis). Cada número deverá ser clicável para executar sua própria rolagem, explicando a composição. Não chamar indiscriminadamente o primeiro de “natural”, pois bônus inerentes e de aprimoramento podem integrar o valor do atributo. **Não transferir automaticamente** bônus de teste para dano, CA ou outras grandezas derivadas. Os exemplos numéricos exibidos nas imagens dependem de auditoria.

**Estado físico:** três linhas compactas — pontos de vida (valor atual/máximo), pontos temporários e dano não letal — com acesso ao detalhe ao clicar no respectivo valor. Preservar campo **Quantidade**, ações **Curar** e **Dano**, comandos **Condições** e **Proteções** e suas operações atuais. Alinhar os controles de forma econômica; não criar controles falsos nem retirar comportamentos.

**Resistências:** uma só linha horizontal, sempre com cada nome e seu botão **lado a lado**: `Fortitude [+valor]` — espaçamento — `Reflexos [+valor]` — espaçamento — `Vontade [+valor]`. Não posicionar os modificadores abaixo dos títulos. **Ressalva expressa da aprovação:** a imagem final continha margens laterais assimétricas, sinalizadas a vermelho pelo jogador. Na implementação, margens esquerda e direita devem ser equivalentes, grupos com espaçamento regular e botões/linhas alinhados. Os nomes e botões mantêm funcionalidade de rolagem e detalhamento conforme os controles reais.

**Combate:** manter Classe de Armadura, CA de toque, CA surpreso, Iniciativa, Deslocamento e Alcance Natural. Aproximar valores dos respectivos rótulos; **Iniciativa continua botão de rolagem**. Não substituir um campo conhecido por travessão por causa da imagem ilustrativa. O quadro pode ser mais estreito para liberar largura à coluna Estado físico/Resistências.

**Estatísticas:** manter Bônus Base de Ataque, Nível de Conjurador, Agarrar, Resistência à Magia, Redução de Dano e Resistências Elementais. Aproximar valor do texto, reduzir largura da coluna. Preservar ações, detalhes e regras do campo. Os números desenhados não são prova matemática.

**Carga:** no quadro fechado, exibir **somente** `Peso transportado` e `Faixa` (leve/média/pesada etc.). **Ao clicar, abrir o painel de detalhes existente**, com todos os dados que já apresenta. **Não** acrescentar barras, limites, capacidade máxima ou indicadores extras à face do quadro.

**Tesouro:** compacto: `Moedas` e `Gemas e bens`, preservando o painel de detalhes e a funcionalidade vigentes. Não tratar números fictícios da imagem de rascunho como saldo autorizado.

**Responsividade/testes de interface:** garantir mesma altura total na largura de referência aprovada; testar dimensões reduzidas, zoom e configurações de tamanho de fonte sem corte, transbordamento, sobreposição, perda de interação ou alteração indevida do cabeçalho. A restrição dimensional diz respeito à referência efetiva, não autoriza esconder elementos no modo estreito.

**Estado:** imagem vetorial de referência **aprovada**, condicionada à simetria do quadro de Resistências; **não implementada**. O jogador rejeitou protótipo funcional precoce e imagens generativas por imprecisão; o processo aprovado é **referência visual estática com geometria controlada**, revisão por imagem, implementação somente depois.

## 3. Registro técnico de achados e questões — não corrigidos

### A-001 — Progressão de conjuração da classe Lâmina Arcana
- **Relato factual do usuário:** Aelar (Guerreiro 1 / Mago 6 / Lâmina Arcana 1) não consegue preparar/utilizar magias do **4º círculo** no site.
- **Resultado anteriormente relatado da exportação/motor:** nível efetivo de mago **6**, nível de conjurador **7**, círculo máximo **3º**; interface mostra NC 7. A **Pedra Iônica — Prisma Alaranjado** estaria cadastrada com bônus +1 de NC e ativa.
- **Hipótese de defeito:** progressão de conjuração de Lâmina Arcana 1 não integrada. **Atenção:** um parecer anterior desta conversa afirmou equivocadamente que o 1º nível de Lâmina Arcana não progride conjuração; essa afirmação foi expressamente corrigida depois e não deve ser reutilizada.
- **Referência a reconferir:** *Livro Completo do Guerreiro* (3.5), classe Spellsword/Lâmina Arcana, tabela e texto da progressão. Esperado para Lâmina Arcana 1: **+1 nível de classe arcana existente para magias por dia e magias conhecidas conforme aplicável**. Se todos os vínculos e a pedra estiverem comprovados, **mago efetivo 7** e **NC 8**. Recalcular com especialização, itens e demais condições reais; não alterar somente o número exibido.
- **Estado:** alta prioridade; diferença confirmada pela experiência do usuário e pelos resultados anteriormente relatados, **causa de código ainda por demonstrar na versão publicada**.

### A-002 — Pré-requisitos de ingresso em Lâmina Arcana
- **Relato factual do usuário:** o Gerador permitiu adquirir Lâmina Arcana com apenas **2 graduações** de Conhecimento (arcano); o usuário afirma que havia espaço para distribuir **6**, se a exigência tivesse sido informada.
- **Requisito anteriormente relatado:** 6 graduações de Conhecimento (arcano); BBA +4; conjuração arcana de 2º círculo; proficiências; condição especial (derrotar inimigo só com armas, sem conjurar). **Revalidar cada requisito diretamente na edição e na descrição da classe efetivamente adotada**, distinguindo graduações de bônus total da perícia e verificando o momento histórico de ingresso.
- **Módulos anteriormente inspecionados:** `prestigio.py`, `progressao.py` e catálogos; mecanismos genéricos de requisitos teriam sido localizados, mas Lâmina Arcana não apareceu nos três catálogos examinados. **Não concluir que a classe inexiste no código só por buscas locais vazias.**
- **Correção futura:** assegurar catálogo correto, requisitos por classe, verificação antes da concessão, mensagens claras e teste de casos inválidos. **Retificação de graduações** depende de validação de pontos, níveis/custos de perícia e autorização do jogador; **não remover automaticamente a classe**, não inventar pontos, não compensar por alteração silenciosa.
- **Estado:** erro de aceitação relatado pelo jogador; investigação da causa pendente.

### A-003 — Atributo usado nas magias adicionais
- **Resultado anteriormente relatado:** o motor teria usado INT **23** ao contar magias diárias, ao passo que a interface exibiria INT **29**.
- **Risco:** ignorar aprimoramentos aplicáveis, usar atributo-base em contexto que exige atributo efetivo ou confundir valor permanente/temporário. Validar a origem e o tipo de cada bônus, o momento de preparação e o contrato da conjuração.
- **Valores de referência previamente apresentados, ainda não homologados:** para mago efetivo 7 e antes de especialização/outros efeitos, bases por círculos 0–4: **4/4/3/2/1**; com INT 23, exemplos 4/6/5/3/2; com INT 29, exemplos 4/7/5/4/3. Recalcular pela tabela oficial e pelo estado válido; não incorporar como verdade da ficha.
- **Estado:** suspeita relevante, sem causa comprovada.

### A-004 — Canais residuais de progressão
- **Resultado anteriormente relatado:** canal de `Ranger` residual teria produzido erro na inspeção do motor.
- **Ação:** verificar histórico de classes, migração, canais ativos e inativos, preservar dados históricos, não suprimir por mera aparência de obsolescência.
- **Estado:** sob investigação.

### A-005 — CA de toque e CA surpreso
- **Resultado anteriormente relatado do motor:** CA total **34**, toque **22**, surpreso **28**. Imagem de referência visual continha travessões nos dois últimos campos.
- **Ação:** distinguir ausência de valor na interface de ausência de cálculo; conferir todos os bônus por tipo, máximo de Destreza, condição de surpresa/toque e exceções. Registrar expectativa de mostrar os valores efetivamente calculados, se suportados.
- **Decomposição anteriormente apresentada:** base 10, Destreza limitada +6, armadura +7, natural +5, deflexão +5, outros +1 = 34; toque 10+6+5+1=22; surpreso 10+7+5+5+1=28. **Aritmética fecha, legitimidade dos bônus permanece por auditar.**
- **Estado:** conferência aritmética parcial; possível problema de exibição a verificar.

### A-006 — Resistências e iniciativa
- **Resultados anteriormente relatados:** Fortitude **+19**, Reflexos **+18**, Vontade **+21**, Iniciativa **+12**.
- **Decomposição relatada:** Resistências, bases [6,2,7], atributos [6,9,7], resistência +5, competência +1 e sorte +1 em cada; iniciativa Destreza +9, competência +2, sorte +1.
- **Ação:** conferir fontes concretas, bônus tipados e acumulação, cobertura por tipo e situação; o fato de a soma fechar **não homologa** a regra.
- **Estado:** aritmética parcial.

### A-007 — Composição dos modificadores de atributos
- **Questão de design e regra:** diferenciar modificador derivado do valor do atributo do bônus final **somente para teste de atributo**.
- **Exemplo relatado da Força 25:** modificador +7, eventual teste +9 com competência +1 e sorte +1 **se** os itens e efeitos estiverem ativos/aplicáveis. Proibir herança indiscriminada desses +2 por dano, ataque, carga etc.; conferir condição e bônus real.
- **Estado:** comportamento visual aprovado; cálculo e aplicação ainda por testar.

### A-008 — Demais controles e mecânicas pendentes
Auditar: progressão de todas as classes básicas e de prestígio; escolha de classe; pré-requisitos de talentos; perícias (graduações/custos/máximos por nível); pontos de vida; BBA e ataques iterativos; combate com duas armas, mão inábil, efeitos temporários; dano e críticos; bônus mágicos e suas categorias; resistência à magia, redução de dano e resistências elementais; capacidade de carga (força, porte, pesos e recipientes); disponibilidade de magia, preparo, slots, círculos e efeitos; XP e RC-002; RC-001 para pedras iônicas; RC-003 para talentos via Desejo **apenas no escopo adotado**; integridade dos inventários e sem alterações históricas retroativas. Não interpretar uma análise de item como prova de compra, nem requisitos de fabricação como fabricação ocorrida.

## 4. Fotografia de resultados anteriormente relatados — comparação, não saldo paralelo

A execução do motor em rodada anterior foi **relatada**, mas os hashes do ZIP/exportação e a trilha de execução não foram preservados neste documento. Valores indicativos da exportação daquela rodada: nível 8, Guerreiro 1/Mago 6/Lâmina Arcana 1, XP 28.298, PV 90/90, BBA +5, CA 34, CA toque 22, CA surpreso 28, Fort +19, Ref +18, Von +21, Iniciativa +12, peso 50,11 kg. **Não congelar esses valores; a Ficha 2.0 viva é autoridade.**

Outro histórico de trabalho: inventário e descrições de itens auditados até revisão de ficha 182; gerador versão 98 teria sido publicado após testes, com correções descritivas e sem mudança de efeitos; print posterior informou motor **revisão 99**. Essa informação é **histórica e ainda carece de reconciliação de SHA, revisão corrente e código correspondente**, não prova de que todas as mudanças estejam vigentes no momento de corrigir.

## 5. Histórico das decisões do diálogo — ordem de ocorrência

1. Usuário pediu revisar itens, preencher descrição, uso, procedência, propriedades e mudanças mágicas sem inventar histórias de fabricação nem efeitos.
2. Foi autorizada publicação da melhoria da revisão 98 após testes; resultado histórico informado como publicado e ficha descritiva atualizada; verificar o estado vivo antes de qualquer retomada.
3. Usuário disponibilizou código ZIP e cópia exportada da ficha; print mostrou revisão 99. Foi iniciada auditoria matemática sem autorizar alterações.
4. Foram discutidos espaço desperdiçado em Carga, Tesouro, Resistências, Estado Físico, Combate e Estatísticas.
5. Usuário **rejeitou** ampliar informações na face de Carga e preferiu apenas Peso transportado/Faixa com painel existente ao clique.
6. Usuário exigiu **Bloco 1** como denominação, dimensões totais preservadas, menor tipografia de referência, botões uniformes e nenhuma perda de funcionalidade.
7. Foi discutida apresentação dupla de **Mod.** e **Teste** por atributo, ambos clicáveis, distinguindo cálculo do atributo de teste contextual.
8. Foram propostas duas disposições verticais de Resistências, **rejeitadas**; decisão final: **Fortitude, Reflexos, Vontade, cada qual com botão ao lado, em uma única linha**, abaixo do Estado Físico.
9. Usuário recusou protótipo funcional prematuro e imagens generativas; adotou imagens estáticas de desenho controlado como base para aceite.
10. Usuário marcou em vermelho **assimetria das margens** do quadro Resistências na imagem final e aprovou o Bloco 1 **desde que a implementação corrija a assimetria**.
11. Usuário determinou executar a sequência, começando pela auditoria matemática (etapa 1); confirmou que quarto círculo está indisponível e que ingressou em Lâmina Arcana com apenas duas graduações de Conhecimento (arcano).
12. Usuário pediu **documentação imediata e integral no GitHub antes de continuar a auditoria**. Este documento materializa essa autorização documental, sem autorizar implantação.

## 6. Sequência aprovada de trabalho

1. **Auditoria integral do motor e da ficha de referência**, com evidências reproduzíveis, confronto com D&D 3.5 e regras da casa vigentes. **Em andamento; ainda não concluída.**
2. **Parecer de erros e correções propostas:** distinguir defeito do motor, cadastro/ficha, divergência normativa, UX e migração.
3. **Deliberações pontuais do jogador** apenas onde forem necessárias para regras, redistribuição de perícias, progressão, design adicional ou efeitos.
4. **Implementação coordenada** das correções aprovadas e do Bloco 1, sem alteração de ficha viva não autorizada.
5. **Testes funcionais, matemáticos, de regressão, de responsividade e de acessibilidade**, com comparação antes/depois e tolerância zero para perda de dados/efeitos.
6. **Auditoria adversarial** da versão candidata, correção de falhas e reexecução dos testes.
7. **Homologação e publicação** somente após autorização expressa, com conferência da revisão realmente implantada.

**Critérios da etapa 1:** registrar versão de código e exportação, reproduzir cálculos, provar valores esperados pelas fontes 3.5, identificar condições/itens, testar casos positivos e negativos e manter matriz de evidência. Não declarar conclusão enquanto ataques, talentos, perícias, HP, carga, bônus e progressão permanecerem sem cobertura.

## 7. Matriz de rastreabilidade e estados

| ID | Assunto | Natureza | Estado inicial | Prova necessária |
|---|---|---|---|---|
| V-001 | Layout e geometria Bloco 1 | Decisão do jogador | **Aprovado com ressalva**; não implementado | screenshot de implementação com mesma dimensão e margens simétricas |
| V-002 | Mod./Teste por atributo | Decisão do jogador | **Aprovado**; não implementado | cliques, rolagens, explicação e regra de bônus |
| V-003 | Carga/Tesouro compactos | Decisão do jogador | **Aprovado**; não implementado | face e painéis de detalhes |
| M-001 | Progressão Lâmina Arcana | Divergência mecânica relatada | **Alta prioridade / investigação técnica** | teste de progressão 6→7 e NC com pedra |
| M-002 | Pré-requisitos de classe de prestígio | Validação reportada como falha | **Alta prioridade / investigação técnica** | tentativa com 2 e 6 graduações, demais exigências |
| M-003 | Inteligência e magias extras | Suspeita | **A investigar** | decomposição e tabela oficial |
| M-004 | Ranger residual | Suspeita | **A investigar** | rastreio de canal/histórico |
| M-005 | CA toque/surpreso | Matemática parcial/interface | **A investigar** | cálculo tipado e render |
| M-006 | Resistências/iniciativa | Matemática parcial | **A investigar** | bônus, fontes e condições |
| M-007 | Demais cálculos | Cobertura pendente | **Não auditado integralmente** | bateria reproduzível |
| I-001 | Correspondência ZIP↔revisão 99 | Integridade | **Não comprovada** | SHA/commit/revisão e bundle vigente |

Os estados futuros permitidos são: **identificado**, **em investigação**, **confirmado**, **correção proposta**, **correção aprovada**, **implementado**, **testado**, **homologado**. Nunca marcar como corrigido algo apenas desenhado, sugerido ou verbalmente aceito.

## 8. Próximo ato e requisitos de continuidade

Recuperar este documento na `main` e continuar **a etapa 1 somente**. Obter o ZIP exato e a exportação da ficha da conversa ou nova versão autorizada; conferir hashes, código e revisão 99; inspecionar efetivamente implementação da classe Lâmina Arcana, progresso arcano, requisitos e pontos de perícias; reproduzir testes de 0º–4º círculo e de ingresso na classe de prestígio; prosseguir ataques, dano, HP, talentos, itens e carga. Atualizar **este mesmo caminho** com resultados, fontes, estados e evidências, sem duplicar registros ou criar uma segunda ficha. Guardar histórico da revisão via commits.

**Não há autorização neste documento para alterar a ficha, seu inventário, classes, graduações, despesas, XP, magias ou para publicar o Gerador.** Isso exigirá fase competente e autorização do jogador. Não avançar a narrativa da campanha. Preservar direitos de uso dos livros, sem reproduzir textos protegidos integralmente.

## 9. Registro de publicação

Este arquivo representa **a consolidação documental autorizada em 22/12/2026**, não a íntegra literal linha a linha da conversa. O histórico literal permanece na conversa de origem. O commit e a releitura da versão efetivamente publicada são a prova de persistência; não presumir sucesso antes da confirmação do conector.


## 10. Continuação da etapa 1 — 22/12/2026

### M-001/M-002 — esclarecimento de catálogo e abrangência
A Lâmina Arcana está presente como classe de prestígio no Gerador; não é classe ausente. Inspeção anterior relatou cadastro em complementos.json, sem avanço estruturado e com requisitos textuais; contagem relatada de 130 classes suplementares sem avanço estruturado, não significa 130 erros de conjuração. Reproduzir e preservar prova antes de homologar causa. Auditar individualmente todas as classes de prestígio, inclusive requisitos numéricos, condições narrativas e progressão. Usuário relata atributos elevados desde antes dos níveis 6–8; reconstruir cronologia das sessões 5–6 e concessões por nível. Não conceder nove pontos hipotéticos automaticamente.

### M-003/M-008 — Inteligência e perícias: esclarecimento normativo confirmado
Print image(20261222-145022).webp mostra base 18, racial +2, tomo +3, diadema +6, total 29, modificador +9, teste +11 (prisma verde-pálido e pedra da boa sorte). O ato vigente de homologação de equipamento de 14/12, blob 46a42fe9af746526781d201f71526d6098f269a5, confirma expressamente melhoria +6 do Diadema do Explorador e inerente +3 do tomo; melhoria não concede pontos de perícia, INT permanente 23 concede 8 pontos por nível de classe 2+INT após leitura, sem retroatividade. Assim, INT 23 para pontos de perícia não é defeito por si; hipótese anterior de +9 pontos nos níveis 6–8 por INT 29 fica afastada para esta composição. Verificar data efetiva da leitura, distribuição, custos, limites e demais benefícios. Para conjuração investigar uso indevido de INT permanente em magias adicionais; distinguir modificador +9 de teste +11. Não alterar ficha.

### M-009/V-004 — pedras iônicas: ativação dependente de localização e indicação visual
Evidências fornecidas pelo jogador: image(20261222-145250).webp (suporte ativo no detalhe, lista sem indicação de ativação); image(20261222-145318).webp (azul-pálida em órbita, ação Recolher); image(20261222-145633).webp (prisma verde-pálido movido para Com o personagem, detalhe ainda oferece exclusivamente Ativar no suporte). Defeito de interface confirmado pelos prints; causa de código e efeitos efetivos ainda não demonstrados. Arquivos de imagem permanecem na conversa, não foram publicados no GitHub.
Fonte normativa relida: governanca/atos/rc-001-portabilidade-pedras-ionicas.md, blob 25c8ecc881351a46d883c79091f01a2e42d95503. Permite órbita e suportes individuais pessoais, engastes, insígnias, bolsas, estojos presos à roupa/cinto ou bolsos; sem limite específico de pedras ativas nem espaço mágico adicional; ativação em suporte e retirada voluntária exigem ação de movimento e provocam ataques de oportunidade; perda do suporte equipado, bagagem ou espaço extradimensional interrompem benefício; reativação exige nova ação; suporte comum não encantado, sem imunidades extras. Preservar cargas, bônus e vulnerabilidades.
Requisito solicitado: lista mostra localização e estado Ativa/Inativa para pedras em suporte; Em órbita implica ativa (distinguir supressão mágica). Modo de ativação derivado da localização e compatibilidade do suporte, não identidade fixa da pedra. Pedra livre com personagem permite colocar em órbita; suporte individual compatível e portado permite ativar/desativar no suporte; recipiente comum ou extradimensional não permite benefício. Proposta técnica: propriedade configurável de compatibilidade em qualquer item adequado, inclusive novos suportes e novas pedras criadas pelo jogador; não exige categoria rígida nem encantamento. Não ativar automaticamente ao mover; respeitar economia de ações, capacidade individual e interrupção de efeitos. Testar mover, recolher, equipar, desequipar, perder suporte, supressão, recarregar página, persistência, migração, pedras novas e acumulação. Não alterar cargas nem reativar gratuitamente. Estado: defeito visual confirmado; especificação proposta; implementação não iniciada.

Atualizar este documento a cada resposta de avanço da auditoria, conforme determinação expressa do jogador. Etapa 1 aberta; nenhuma alteração mecânica ou publicação do Gerador autorizada por este registro.


## 11. Continuação — reprodução do motor e print de magias (22/12/2026)

Print image(20261222-150227).webp: Guerreiro 1/Mago 6/Lâmina Arcana 1; espaços preparados 4/5/5/3 nos círculos 0–3, nenhum quarto círculo, zero livres/gastos nesses canais. Execução local de previa.public_view sobre a exportação aelar-valethor-2.0(1).json descompactada e motor do Gerador-de-Campanha-main.zip em diretório temporário descartado: magicProgression Mago effectiveLevel=6, casterLevel=7, score=23, slots 4/5/5/3, specialty vazio; Ranger retorna erro de nível fora de 1–20. Confirma coincidência dos espaços entre exportação e print, não identidade integral da revisão 99. Expectativa de mago efetivo 7, INT 29, sem especialização/outros efeitos: 4/7/5/4/3, total 23 contra 17, diferença 6. edicao.py:557–579 usa atributo.valor_permanente na linha 566 e eventual override slotAbilityScore na 567–568; cálculo de bônus na 576. Revisar atributo aplicável, preservando regras de preparo, perda de bônus, espaços gastos, especialização e multiplicadores; não renovar recursos automaticamente. M-003: causa localizada no código exportado, teste de correção pendente.

M-009: causa técnica adicional localizada no ZIP: previa.py:1430–1439, orbit_plan rejeita item cujo useMode não seja orbit; equipamentos_combate.py:240–243 também condiciona prontidão orbital ao useMode e restringe opções do item orbital. Isso comprova acoplamento do modo orbital ao cadastro, coerente com defeito observado; ainda falta rastrear ativação no suporte e reproduzir transições em cópia. Não basta alterar botão: unificar validação, estado, localização e efeitos sob RC-001.

Print mais recente mostra Fortitude 18, Reflexos 17, Vontade 20, Conhecimento arcano +12, atributos com bônus de teste +1 acima dos modificadores naturais. Exportação anterior mostra 19/18/21 e Conhecimento arcano +13. Diferença coerente com retirada/desativação do prisma verde-pálido (+1 competência) relatada pelo jogador; não prova novo defeito nem autoriza reativação. Iniciativa permanece +12, coerente com bônus de competência superior já existente. Confirmar por teste controlado em cópia. Nenhuma escrita na ficha ou código. Etapa 1 permanece aberta; identidade ZIP/revisão 99, testes de combate e revisão completa de classes ainda pendentes.


## 12. Continuação — combate e histórico de perícias (22/12/2026)
Execução real local do motor exportado via previa.public_view e previa.combat_profile, sem escrita na ficha, diretório temporário descartado. M-010: consulta full/two, main item-ff9fe36dce161e38f1f6 e off item-493b815fdd7ebde25891, grip one, partnerId recíproco. Resultado ambas +13: BBA5, For7, melhoria3, competência2 braçadeiras, prisma competência1 descartado, penalidade -4. Alternar twoWeaponFeat false/true não alterou resultado. Histórico inicial registra Combater com Duas Armas e Combater com Duas Armas Grandes; se ambos válidos e ativos, penalidade esperada -2 e ataque +15. Investigar integração de talentos, configuração do perfil e condições; não afirmar defeito definitivo sem validar estado ativo e contrato da consulta. Dano 1d8+11 principal e 1d8+7 secundária, crítico 19–20/x2, um ataque por mão; diferença de Força coerente, parcela adicional +1 por mão e propriedades ainda a verificar. 
M-008: histórico exportado registra 32 pontos gastos no nível inicial e 8 em cada nível 2–8, zero restantes, total 88 pontos gastos. Conhecimento arcano recebeu 4 pontos a custo 2 no nível inicial, resultando em 2 graduações; nenhuma alocação posterior para padrao-10. Isso explica o valor atual 2, não perda automática de pontos. Níveis 6–8 registram 8 pontos cada, coerentes com INT permanente 23 se tomo já lido. Validar cronologia da reconstrução inicial, custos e limites, redistribuição apenas autorizada. M-011: histórico de PV registra 15 inicial, 4 por cada nível de mago, 8 Lâmina Arcana; soma 47, projeção atual 90; sem decomposição em calculationDetails.vital.pv_maximos (lista vazia). Investigar sem interpretar campos hp como dados de vida puros ou conceder diferenças. M-012: característica ativa Lâmina Arcana nomeada 'Ignorar folha arcana 10%', descrição vazia, effects vazio; erro textual confirmado, automatização de redução de falha arcana ainda não demonstrada. Etapa 1 aberta; nenhuma alteração na ficha ou motor. Identidade ZIP/revisão 99 não comprovada.


## 13. Continuação — talentos ativos, carga e PV
Reexecução local de previa.public_view no ZIP e exportação, diretório temporário automaticamente removido. M-010: confirmados ativos feat-67460721aca33381856a (Combater com Duas Armas) e feat-8ece87cdef7c4bab6732 (Combater com Duas Armas Grandes), ambos prerequisiteStatus verified, segundo classGrant guerreiro 1; effects vazios nos dois registros. Existe ainda registro ativo efeito-livro-talent-feat-67460721aca33381856a de mesmo nome: verificar se marcador derivado legítimo, não excluir ou contar como segundo talento. Reforça divergência -4 vs -2 anteriormente reproduzida; validar contrato do perfil antes de correção. Ativos também Magias em Combate, Armamento Somático, Ignorar Componentes Materiais, Acelerar Magia, Golpe Arcano; inativos Acuidade com Arma e Iniciativa Aprimorada. Não confundir estado ativo com validação normativa de todos os requisitos.
M-013: carga reproduzida 50,11 kg, limites 133/266,5/400 kg, leve, deslocamento 9 m. Containers: mochila tipo IV conteúdo 146,48 kg, limite 750 kg, contribuição transportada 30 kg; mochila Heward conteúdo 6,66 kg, contribuição 2,5 kg; luva armazenamento conteúdo 2,5 kg, contribuição 0,1 kg; aljava Ehlonna conteúdo 10 kg, contribuição 1 kg; cavalo leve conteúdo 17 kg, contribuição ao personagem zero; suportes individuais com pedra 0,01 kg, contribuição 0,02 kg cada. Evidência de tratamento diferenciado de recipientes, não homologação de capacidade/volume ou peso total de todos os itens. Não há evidência nesta rodada de duplicação de carga. M-011: bio.hpCheckpoint ausente; registro pc:vital ferimentos letais e não letais zero, projeções 90/90; mechanics.py possui regra alternativa para checkpoints declarados, não aplicável a esta exportação. Reconstrução dos dados de vida ainda pendente. Nenhuma alteração de ficha/código. Etapa 1 aberta.


## 14. Continuação — talentos extraordinários (22/12/2026)
RC-003 relida integralmente no GitHub, vigente v1 de 20/12/2026: um talento permanente por Desejo, inclusive anel, duas semanas de treinamento prévio, requisitos cumpridos, fonte admitida, sem consumir escolha ordinária, sem dispensar requisitos, sem custo extra além da modalidade, perda de requisito pode impedir uso sem remover talento. Jogador relata dois talentos já adquiridos por anel; identidades, treinamento, ocorrência e consumo ainda não reconciliados nesta rodada. Não repetir concessão nem consumo.
M-014: inspeção efetiva do ZIP local. progressao.py:1202–1248 add_catalog_feat já permite aquisição fora da progressão com reason; 1237–1244 consome escolha inicial somente sem reason, ou exige motivo de concessão; 1245–1247 armazena talento e motivo em bio.featCorrections. uso-acervo.js:176 contém campo 'Motivo de concessão da mesa (opcional)'. Portanto não é ausência completa da funcionalidade. Deficiência de modelagem: concessão extraordinária registrada como correção genérica, sem origem estruturada RC-003, evidência de treinamento ou vínculo de ocorrência/recurso nesse fluxo. Proposta: opção explícita Adicionar talento, modalidade extraordinária, origem e evidência, validação de requisitos e repetibilidade, sem consumir escolha ordinária; distinguir aquisição já ocorrida de nova execução, evitar dupla cobrança; preservar concessões anteriores. Não implementar nem criar nova regra nesta etapa.
M-015: requisitos_talento.py:29–34 só inclui em registered talentos ativos com vínculo srd/livro e slug presente em CHECKS; 73–78 missing usa CHECKS.get(slug,()) (ausência de definição equivale a nenhuma verificação automática); 119–120 ignora requisitos manuais na rotina numérica. progressao.py:1210–1215 exige confirmação genérica quando texto de requisito existe (exceção greater-spell-focus), depois missing. Risco de cobertura incompleta e de talentos válidos sem CHECKS não satisfazerem requisitos de outros talentos. Testar catálogo integral, distinguir talento sem requisitos de cadastro incompleto, requisitos narrativos de numéricos, talentos extraordinários como antecedentes e perda/restauração de requisito. Achado estático confirmado, extensão do impacto e testes dinâmicos pendentes. Etapa 1 aberta; nenhuma alteração na ficha ou código publicado.


## 15. Deliberação do jogador — separação entre mecânica e narrativa (22/12/2026)
Prevalece sobre a proposta de interface e modelagem da seção 14: botão independente **Adicionar talento** na aba Progressão, exclusivamente para aquisição extraordinária, sem avanço de nível e sem consumir escolha ordinária. Seleção de talento e validação exclusivamente dos pré-requisitos mecânicos pertinentes (atributos, BBA, graduações, talentos antecedentes, níveis, características etc.), restrições de repetição e escolhas parametrizadas. Cumpridos, cadastrar e aplicar efeitos. Não exigir motivo, origem, anel, Desejo, treinamento, fonte autorizada pela mesa, confirmação narrativa ou autorização do Mestre no formulário. Não limitar número de concessões extraordinárias por vagas ordinárias. Não consumir recursos narrativos automaticamente. A RC-003 permanece vigente na campanha, mas não constitui contrato universal do Gerador. O Gerador é ferramenta genérica D&D 3.5 para múltiplas campanhas; arbitragem narrativa pertence à mesa. Requisitos não mecanicamente verificáveis não devem ser convertidos em bloqueios narrativos inventados. Preservar progressão ordinária no fluxo Progredir. Preservar talentos existentes e não duplicar efeitos. M-014: especificação corrigida por decisão expressa; substitui proposta anterior de origem estruturada e confirmação de treinamento. M-015: revisar cobertura dos requisitos mecânicos. Acrescentar à auditoria transversal a identificação de acoplamentos indevidos entre regras particulares de campanha e motor genérico, distinguindo suporte configurável a regras da casa de imposição universal. Testes futuros: concessão sem motivo, múltiplas concessões válidas, requisito mecânico faltante, repetição permitida/proibida, antecedente extraordinário, preservação de vagas ordinárias, persistência e efeitos. Não considerar código corrigido: etapa 1 ainda aberta; alteração registrada na especificação, sem publicação ou escrita na ficha. 


## 16. Continuação — Dados de Vida e custos de perícia
Inspeção local efetiva do ZIP e exportação, reexecução previa.public_view em diretório temporário eliminado. M-011: registros de avanço contêm avanco.dado_vida e avanco.resultado_dado_pv; primeiro nível revisado 10/10, níveis de mago 4/4 e Lâmina Arcana 8/8. Há também avanços históricos adicionais; não somar todos os registros válidos sem seleção da progressão vigente. Para composição vigente 1 guerreiro/6 mago/1 lâmina, resultados 10+24+8=42; CON23 (+6) ×8=48, total 90, coincide com projeção. Função ficha35.matematica.pv_maximos aplica modificador atual a todos DV e preserva piso de aquisição; progressao.py:525–536 calcula impacto de aumento de CON. Aritmética favorável; faltam testes de redução, supressão, bônus temporários e reconciliação de todos os avanços históricos. Não alterar PV.
M-016: progressao.skills_for inspecionada: custo determinado pela classe escolhida, limite por qualquer classe possuída ou escolhida, cálculo de teto em pontos a partir de graduação atual. Arquitetura coerente com distinção D&D 3.5 entre custo e limite multiclasses; cobertura dos catálogos e casos fracionários ainda não testada. Histórico skillClasses registra classes possuídas antes do avanço, não prova por si erro de custo. Nível 8 registra oito perícias de Conhecimento a custo 1; conferir lista oficial da Lâmina Arcana e graduação máxima, não confundir todos Conhecimentos de mago com custo de classe no nível de prestígio. Etapa 1 aberta; sem alterações mecânicas.


## 17. Continuação — cobertura quantitativa das classes suplementares
Inspeção direta de complementos.json no ZIP fornecido e Livro Completo do Guerreiro PDF p.69 (impressa 65). M-016: lista oficial Lâmina Arcana coincide com cadastro: Concentração, Conhecimento (sem restrição de especialidade), Escalar, Identificar Magia, Profissão, Saltar. Oito aquisições de Conhecimento a custo 1 no nível 8 não constituem erro por si; verificar limites individuais.
M-017: 130 classes de prestígio suplementares, IDs únicos, distribuídas em Guerreiro 36, Aventureiro 26, Jogador para Faerûn 25, Divino 24, Arcano 19. Contagem direta dos tipos de requirements: 130 confirmation, 56 bba, 6 skill (ocorrências, não necessariamente classes distintas). 73 classes possuem exclusivamente confirmation, sem requisito numérico estruturado. Nenhum campo de avanço de conjuração nesses 130 registros. Dervixe possui features vazio apesar de maxLevel 10; outros registros possuem lacunas que não são necessariamente erros, pois níveis podem não conceder habilidade nova. Exemplo Assassino do Oculto possui requisitos numéricos BBA/perícias, mas talentos antecedentes em texto. Lâmina Arcana possui BBA +4 estruturado, Conhecimento arcano 6, proficiências e conjuração apenas em texto; condição especial não explicitada no resumo. Confirmado problema de cobertura de cadastro, não afirmar que todas as 130 classes têm requisitos numéricos ou avanço arcano. Revisão individual necessária; separar mecânica de arbitragem narrativa conforme seção 15. Nenhuma alteração na ficha ou código. Identidade ZIP/r99 pendente; etapa 1 aberta.


## 18. Rodada ampliada — condições, metamágica, capacidade e regressão
Solicitação expressa: agrupar auditoria em rodadas mais extensas. Inspeção direta do ZIP. M-018: condicoes.py:23,68,86 omite penalidade de ataque -2 de apavorado, embora condição de medo de grau superior conserve penalidades de abalado; confrontar fonte e testar. M-019: metamagia_basica.py:39–56 limita acelerar a canal preparado, excluindo canal espontâneo genericamente; verificar exceções oficiais (inclusive talentos/habilidades que alteram tempo de metamágica), não concluir erro universal. Linhas 86–112 rejeitam repetição e espaço acima de 9, cobertura épica a avaliar separadamente. M-020: inventario_carga.py:129–143 permite excesso preexistente sem aumento e rejeita novo excesso; arquitetura favorável à migração, teste de volume/capacidade ainda pendente. perfis_combate.py:65–77 valida opções mediante consulta combat_profile; investigar origem dos parâmetros de talentos e integração com estado real.
Tentativa de executar 12 suítes locais (regras_personagem, perfis_combate, carga, revisao89, progressao, equipagem_magica, pericias_equipamentos, conjuracao_acervo, poderes_itens, inventario_portadores, auditoria_pesos, auditoria_precos) em paralelo limitado excedeu prazo do ambiente; nenhum resultado recuperável, não contabilizar como aprovação ou falha funcional. Nova tentativa isolada das duas últimas com 8s também sem resultado. Diretório temporário tmp91lj1iro removido; originais preservados. Próxima rodada deve executar testes individualmente com saída incremental e prazos adequados. Sem alteração de ficha ou motor; etapa 1 aberta.


## 19. Deliberação — advertências não impeditivas e cobertura épica
Jogador determina diretriz transversal: divergências de regras registráveis não devem bloquear a ficha, inclusive importação e excesso de recipientes; preservar valores e apresentar ícone pequeno vermelho de exclamação em círculo junto ao elemento, clicável para detalhes da regra, valor e divergência. Não corrigir unilateralmente nem omitir efeitos mecânicos calculáveis. Distinguir integridade técnica indispensável (ex.: ciclo de recipientes) de divergência de jogo. Preservar fluxos ordinários de progressão e validação mecânica de aquisição extraordinária já deliberada; esclarecer alcance de exceções nesses fluxos antes de alterar contratos conflitantes. Cobertura épica e exceções de metamágica espontânea: implementar somente mecânica definida e verificável; casos não formalizáveis ficam para arbitragem quando ocorrerem. Não declarar cobertura épica integral.
M-020: nova inspeção direta inventario_carga.py linhas 92 e 143 confirma bloqueios distintos de ciclo e capacidade excedida. Segundo deve virar advertência, primeiro permanece proteção estrutural. M-021: progressao.py 1371 bloqueia edição acima do limite de graduações; 1404 exige motivo de correção histórica; 1244 exige motivo de concessão de talento; 1211 exige confirmação textual. Revisar conforme seções 15 e 19, sem eliminar integridade ou regras de cálculo. Outros bloqueios em 1112–1131 (conjunto de níveis, estado desatualizado, dado físico fora da faixa) requerem classificação individual, não remoção indiscriminada.
Retomada real de testes: ZIP extraído em pasta existente do projeto local O%20Trono%20das%20Cinco%20Chamas/Gerador%20de%20Fichas/_Temporários/audit-O9aT; primeira suíte carga.py não retornou antes do limite do ambiente, log vazio; demais não iniciadas (shell set -e). Diretório de execução removido, originais preservados. Nenhum teste contabilizado como aprovado/reprovado. Manter todas as suítes pendentes, não declarar etapa 1 concluída. Nenhuma alteração de ficha ou código publicado.


## 20. Solução comprovada para execução longa (22/12/2026)
Container: execução interativa por session_name indisponível (StreamingExecNotEnabledContainerError). Alternativa comprovada: subprocessos desacoplados da chamada shell, stdout/stderr em log por suíte, arquivo de código de saída, consultas curtas sucessivas. ZIP extraído em _Temporários/testes-Aqxq dentro da pasta local existente do projeto. Cinco suítes terminaram com código 0: carga.py (pesos, unidades, aljava, munição, depósito, recipientes); perfis_combate.py (restauração, mãos, opções, dano/crítico, favoritas); regras_personagem.py (atributos, sinergias, perícias multiclasses, monge, paladino, ranger, duas armas, armas naturais, metamágica); revisao89.py (15 classes básicas e 3 PdM, PV, BBA, tendência, resistências, fontes, importação, domínios, requisitos); progressao.py (XP, grimório, níveis múltiplos, INT histórica, CON retroativa, talentos e perícias, ajuste 2 milhões XP até nível 20). Última suíte levou mais de cinco minutos, comprovando superação do limite por chamada. Primeira tentativa paralela com wait expirou, repetição desacoplada concluiu. Aprovação dos testes existentes não valida novas especificações nem resolve divergência específica Aelar; teste de progressão confirma limite atual 20, não cobertura épica. Restam sete das doze suítes originalmente selecionadas: equipagem_magica, pericias_equipamentos, conjuracao_acervo, poderes_itens, inventario_portadores, auditoria_pesos, auditoria_precos; demais testes do repositório e novos casos continuam pendentes. Sem alteração da ficha ou código publicado.


## 21. Conclusão do lote inicial de regressão (22/12/2026)
Execução efetiva local no ZIP SHA256 7c59788ff78a301d98fb9d82e4feaee13fef8bd4f1fdf7c6ccb6b3f0d45f415c. Sete scripts inicialmente invocados sem argumento temporário retornaram erros de inicialização (1 ou 2); repetidos com argumento correto, subprocessos independentes, logs e arquivos de saída, consultas sucessivas. Todos os sete retornaram código 0: equipagem_magica, pericias_equipamentos, conjuracao_acervo, poderes_itens, inventario_portadores, auditoria_pesos, auditoria_precos. Auditoria de pesos durou mais de 35 minutos; sem limite por chamada impeditivo. Logs finais: preços {"models":1908,"supplement_models":0,"declared_prices":0,"published_prices":1851,"pricing_rules":{"artifact":30,"campaign":15,"cursed":2,"attack":3,"surcharge":3,"lot":3,"table_conflict":1},"acquired":57,"checked_exemplar_edits":4,"errors":0}; pesos {"models":1908,"outcomes":{"published":531,"profile":6,"negligible":81,"measurement_required":297,"measure":272,"estimated":967,"source":20,"external":30,"derived":1},"errors":0}. measurement_required é contagem adicional, não categoria disjunta. 967 estimados não equivalem a pesos normativamente comprovados. Sem --built, cobertura suplementar não comprovada. Equipagem: 25 órbitas independentes, CA/RM, broquel, escudo animado, Mão da Glória, tamanho, absorção, druida, preservação de gasto após reequipar. Perícias: penalidades armadura/carga sem duplicação, competência não cumulativa, atributo, condicionais. Conjuração: preparos, gastos, grimórios, perfis, sete classes, espontânea, Sabedoria; bloqueios existentes não equivalem à nova especificação. Poderes: seis efeitos de anel, reservas independentes, recuperação, prontidão, varinha legada. Portadores: zero erros carga, propriedade, tração, recipientes, limites, folha antiga e reabertura. Diretório descartável testes-ayTo eliminado e ausência verificada. Total acumulado lote inicial 12/12 aprovadas, cinco da seção 20 e sete desta seção. ZIP contém 34 scripts Python em tests (contagem a confirmar antes de definir denominador total); não confundir lote com cobertura integral. Restam demais suítes aplicáveis, testes específicos dos defeitos, catálogo normativo e identidade com revisão publicada. Nenhuma alteração de ficha ou motor. Etapa 1 aberta.


## 22. Segundo lote de regressão
ZIP SHA256 7c59788ff78a301d98fb9d82e4feaee13fef8bd4f1fdf7c6ccb6b3f0d45f415c. Contagem direta: 34 scripts Python em site/tests. Quatro novas suítes executadas em subprocessos independentes, logs e códigos de saída recuperados, todas 0: tipografia_inventario (Chromium, quatro cenários); equipar_imediato (troca de armadura/arma/escudo, anéis, retirada de bolsa, recusa atômica de itens externos); editor_equipamento (modelos versionados, reservas, mitral, consumíveis, arma +2, dano elétrico por exemplar, crítico, munição, sentidos, bônus, fontes); livros_basicos (146 classes e exemplos de requisitos, Cavaleiro Arcano, Teurgista Místico, Hierofante, Assassino, XP multiclasse, 277 modelos, 38 entradas, 605 descrições de magia, 734 pergaminhos, 20 distribuições d100). Última suíte levou mais de quatro minutos. Diretório _Temporários/lote2-8ROW removido e ausência verificada. Acumulado 16/34 scripts aprovados, 18 ainda não executados; denominador de scripts não equivale a cobertura normativa ou número de casos. Aprovação não resolve defeitos específicos anteriormente registrados. Nenhuma alteração na ficha ou código publicado; etapa 1 aberta.


## 23. Continuação do segundo lote — 11 scripts
Execução local efetiva, ZIP SHA256 7c59788ff78a301d98fb9d82e4feaee13fef8bd4f1fdf7c6ccb6b3f0d45f415c, subprocessos e consultas sucessivas. Códigos 0: auditoria_r79, auditoria_r81, bestiario_r86, previa, reconstrucao, suplementos_r82, suplementos_r83, suplementos_r84, suplementos_r85, suplementos_r86. Código 1: bestiario_r87, FileNotFoundError dist/client/acervo/criatura/aboleth.json; ZIP contém dist/acervo/criatura/aboleth.json, não dist/client. M-022: divergência de caminho/artefato compilado, investigar build e repetir sem alterar teste original; não é prova de defeito mecânico. R79: 606 magias, condições, criação; R81 escolas e grimório; bestiário R86 379 perfis; R82 4400 combinações classe/círculo e 20 magias inscritas; R83 214 talentos, 131 itens, 43 propriedades, 58 opções, 158 modelos, 391 requisitos nos limites; R84 bruxo, 29 escolhas, cajados e relíquias; R85 65 talentos, 8 cajados/24 ativações, 9 relíquias; R86 Mente Aberta, 64 bolsos, 34 contextos, limiares PV; reconstrução preservação de XP, ferimentos, recursos, grimório e talentos, níveis 8–10; previa criação, condições, moedas, equipagem, recursos e edição. R83/R84 executados sem --all, cobertura ampliada pendente. Acumulado 26 aprovados, 1 bloqueado por dependência, 7 não executados de 34. Pendentes auditoria_itens, auditoria_r78, auditorias_r49, ensaio_etapa3, homologacao, operacao_campanha, operacao_r50. Diretório lote3-IYEc removido e ausência confirmada. Nenhuma alteração na ficha ou código publicado. Etapa 1 aberta.


## 24. Conclusão da execução dos 34 scripts existentes
ZIP SHA256 confirmado 7c59788ff78a301d98fb9d82e4feaee13fef8bd4f1fdf7c6ccb6b3f0d45f415c. Execução real local em lote4-MDOW, subprocessos e consultas sucessivas. Código 0: auditoria_itens (7 unittest, 492,150s), ensaio_etapa3, homologacao (sem --revisao), operacao_campanha (1284 suplementos resolvidos, CLI local), operacao_r50, auditorias_r49 rodadas 1 e 2, auditoria_r78 rodadas 1, 2 e 3 (3287 referências, 606 magias, 31 conjuntos, 1908 modelos, 18 origens). Dez execuções aprovadas correspondem a sete scripts. Bestiário R87 repetido com alias temporário dist/client/acervo -> ../acervo, sem alterar teste ou original; código 1, assertion linha 27 srd:criatura:aboleth. Comparação direta independente dos 34 registros em perfis_srd.json mesclados com revisao_acervo.json conforme revisao.py: 34 divergências de igualdade com data.variants do catálogo dist/acervo, nenhum arquivo ausente. Exemplo Aboleth catálogo tem hitDice/hp/scores; motor acrescenta label, nd, size, creatureType, movement, numbers. M-022 ampliado: investigar compilação, contrato de variantes e impacto real na UI; não afirmar 34 erros de estatísticas. Acumulado 33/34 scripts aprovados, 1 reprovado, todos executados ao menos uma vez. Modos ampliados R83/R84 e homologação com revisões históricas não executados; auditoria normativa e casos específicos permanecem. Diretório temporário lote4-MDOW removido e ausência confirmada. Nenhuma alteração de ficha ou código publicado. Etapa 1 aberta.


## 25. M-022 resolvido — Bestiário R87
Escopo exclusivo autorizado pelo jogador. ZIP SHA256 7c59788ff78a301d98fb9d82e4feaee13fef8bd4f1fdf7c6ccb6b3f0d45f415c. Inspeção efetiva de scripts/build-site.mjs, scripts/publicar-suplementos.mjs, tests/bestiario_r87.py e tests/homologacao.py. Causa: teste requer artefato compilado dist/client, enquanto ZIP fornece dist base; alias anterior não executava transformação publicarVariantes, que mescla perfis_srd e revisao_acervo preservando índices e campos antigos. Executado npm run build em cópia temporária com Node v22.16.0, saída 0, 3285 identidades principais, 2013 referências, 1284 suplementos integrados. Comparação independente de 34 registros/136 variantes: igualdade integral após build. Executado teste original python tests/bestiario_r87.py DIRETORIO_TEMPORARIO, sem alterar código ou teste; saída 0, log literal: "136 variantes básicas conferidas no catálogo, na ficha e na reabertura de amostras." Teste também valida rejeição de índices inválidos, preservação de campos legados, salvamento de estatísticas e reabertura de amostras. M-022 encerrado como falha de preparação do ambiente, não defeito mecânico demonstrado. Acumulado histórico 34/34 scripts com execução aprovada ao menos uma vez, em escopos e preparações pertinentes; não equivale a execução integral dos modos ampliados ou homologação da revisão publicada. Diretório temporário bestiario-OY9y removido e ausência verificada. Nenhuma alteração no código, ficha ou publicação. Etapa 1 geral permanece aberta.


## 26. Auditoria dirigida — reprodução e delimitação
Execução local do ZIP e exportação Aelar: edicao.caster_spaces(s,'mago') nível efetivo6, NC7, Int23, espaços 4/5/5/3; contrafactual score_delta=6: 4/6/5/4; additions=1 e score_delta=6: nível efetivo7, espaços 4/7/5/4/3, NC7 (additions não demonstra correção de NC). Dois mecanismos independentes, sem alterar estado. orbit_plan reproduziu ContractError 'Escolha um item com modo Em órbita.' em 12 registros de pedras não orbitais; restrição estrutural, não comprova elegibilidade em qualquer localização. Inspeção direta: progressao.py 1202–1248 exige confirmação textual/motivo e pode consumir escolha inicial; 1360–1404 bloqueia graduação excedente e edição sem motivo; inventario_carga.py 129–143 rejeita novo excesso; metamagia_basica.py restringe acelerar a preparado e espaço até 9; progressao.py 80/87 limita próximo XP a 20. Apavorado: não concluir ausência de penalidade de ataque como defeito sem regra primária. R83/R84 --all iniciados e interrompidos deliberadamente antes do término por limite de execução desta rodada; R84 registrou bruxo e cajado, R83 contagens iniciais. Sem aprovação ou reprovação dos modos ampliados. Diretório auditoria-009Y removido após encerrar processos, segunda tentativa de limpeza confirmada. Permanecem auditoria normativa integral, testes dirigidos restantes, modos ampliados e identidade com publicação. Etapa 1 não encerrada. Nenhuma alteração na ficha ou motor.


## 27. Auditoria dirigida — combate com duas armas
Inspeção direta do ZIP e exportação local nesta rodada: ui.feats contém feat-67460721aca33381856a (srd:talento:two-weapon-fighting) e feat-8ece87cdef7c4bab6732 (livro:talento:sup-5772), ambos active=true, prerequisiteStatus=verified, effects=[]; primeiro possui marcador derivado efeito-livro-talent-feat-67460721aca33381856a com capability two_weapon. Segundo descreve tratamento de arma secundária de uma mão como leve exclusivamente para penalidades. efeitos_basicos.py 32–35, 367–388 mapeia capacidades dos três talentos básicos de duas armas, não inclui sup-5772 nesse mapa. Busca textual por oversized-two-weapon/oversized_two_weapon nos .py/.json do overlay não encontrou ocorrência. requisitos_talento.py 29–34 condiciona registro mecânico a vínculo e CHECKS. Evidência reforça M-010, mas não demonstra ausência de qualquer implementação alternativa no motor interno regras.zip; teste contrafactual e inspeção desse motor ainda necessários. Não declarar causa integral fechada nem corrigir ficha. Nenhum novo teste de regressão executado nesta rodada; sem novos arquivos temporários. Etapa 1 aberta, modos ampliados e demais verificações pendentes.


## 28. M-010 — causa isolada por contrafactual
Inspeção direta de regras.zip: dominio.py:824 já considera oversized_two_weapon no cálculo de penalidade; mechanics.py:155–166 aceita e coleta essa capacidade. Overlay efeitos_basicos.py:367–388 não mapeia sup-5772. Execução real previa.combat_profile sobre exportação original: ambas as mãos +13, penalidade −4, danos 1d8+11 e 1d8+7, crítico 19–20×2. Em cópia profunda exclusivamente em memória, acrescentada capabilities=['oversized_two_weapon'] ao talento feat-8ece87cdef7c4bab6732: ambas +15, penalidade −2, danos e críticos idênticos. Causa da diferença de ataque isolada: capacidade existente não vinculada ao talento. Correção futura deve mapear o talento com requisitos e restringir efeito à arma secundária elegível, sem alterar dano ou tamanho. Não implica validação dos demais componentes do dano. TemporaryDirectory eliminado automaticamente. Nenhuma mudança persistente no motor ou ficha. Demais frentes da etapa 1 permanecem abertas; nenhum novo resultado dos modos ampliados nesta rodada.


## 29. Antecipação autorizada das etapas 2 e 3
Jogador autorizou elaborar parecer e deliberações sem encerrar etapa 1. Não autoriza implementação/publicação. Parecer preliminar: A-001/A-003 integrar avanço de conjuração de prestígio por classe vinculada e atributo efetivo elegível; preservar gastos/preparos, testar NC separado. A-002/M-008/M-015/M-017 estruturar requisitos, custos históricos, avanços e capacidades suplementares; não corrigir graduações ou remover classes automaticamente. A-004 investigar canal residual antes de migração. A-005 não tratar travessões de mockup como defeito; A-006/A-007 validar bônus tipados e separar Mod./Teste. M-010 mapear sup-5772 à capacidade oversized_two_weapon existente, sem alterar dano; investigar +1 de dano separadamente. M-011 PV 90 reconciliados na exportação, testar CON e temporários; M-012 validar redução de falha arcana; M-013 preservar carga e recipientes; M-014 botão Adicionar talento independente de escolhas ordinárias, sem narrativa/motivo, sem limite artificial; M-018 apavorado não confirmado, confrontar fonte; M-019 progressão épica e metamágica conforme regras formalizáveis, não inventar; M-020/M-021 advertências não impeditivas em toda ficha, integridade técnica protegida; M-022 resolvido por build, sem correção mecânica. Pedras iônicas: modalidade de uso configurável, órbita/suporte/armazenamento, estado visível, sem ativação automática, respeitar RC-001 no escopo da campanha. Pesos estimados identificados, não substituir sem fonte. Catálogos: distinguir ausência de efeito formalizável, efeito situacional e defeito de integração; cobertura normativa e modos ampliados pendentes. Bloco 1: manter integralmente seção 2, medir dimensões reais antes/depois, cabeçalho intacto, preservar ações e simetria. Critérios de aceite: casos positivos/negativos e fronteiras, não regressão dos 34 scripts em ambiente compilado pertinente, modos ampliados, preservação de ficha/exportação/recursos, testes de interface e identidade da candidata. Etapa 3: decisões anteriores suficientes para desenho geral; única questão de política a confirmar se necessário é se advertência de pré-requisito não satisfeito permite aquisição extraordinária com efeitos ou somente registro inativo; proposta de preservar aquisição e efeitos com advertência, conforme decisão transversal, sem presumir aprovação de conflito. Redistribuição histórica de perícias de Aelar é ato separado, condicionado à reconstrução de pontos e autorização, não necessário para corrigir motor. Etapa 2 parecer preliminar entregue, sujeito a complemento após etapa 1; etapa 3 deliberação pontual aberta. Etapa 1 permanece aberta, nenhuma implementação ou publicação.


## 30. Deliberação expressa — alternativa A
O jogador aprovou: “Aprovo a alternativa A: permitir aquisição e efeitos, com advertência.” Na aquisição extraordinária de talentos, pré-requisitos não satisfeitos não impedem aquisição nem aplicação dos efeitos mecânicos; exibir advertência vermelha consultável, sem correção automática. Preservar independência das escolhas ordinárias, ausência de exigência narrativa e proteções de integridade técnica. Esta decisão resolve a questão aberta da seção 29; etapa 3 encerrada quanto às deliberações atualmente conhecidas, reabrível se auditoria revelar questão material nova. Etapa 1 permanece aberta; etapa 2 preliminar sujeita a complementação. Não autoriza implementação ou publicação nem altera regras da campanha.


## 31. Retomada de 23/12/2026 — rastreabilidade e impedimento de ambiente
Identidade autenticada renatoemydio, UUID 1f5b0631-cee3-42a1-aa4a-b7fb67453163, leitura da entrada operacional, configuração, procedimentos, vinculação, manifesto e retomada. Gerador-de-Campanha/main observado b3dee994f6537f37a282f04eb3819757887daa9f (distribuição r89, 14/12); VERSAO-GERADOR.json 5.6.1 é versão do gerador de campanhas, não revisão da ficha. A aba da instalação oficial foi lida pelo conector de navegador: exibiu 'Abrindo ficha…' e 'Tentar abrir novamente', sem prova de revisão vigente. Não houve escrita na ficha. I-001 permanece aberto: r99 é evidência histórica, não identidade atual comprovada.
Inspeção estática direta da revisão GitHub acima: progressao.py blob e04a71556fe6971ed72b3a9ba440e7f0881a7527, linha 87 limita XP ao nível 20, 488 bloqueia avanço no limite, 894 bloqueia graduações excedentes, 1001–1005 bloqueia requisitos no fluxo ordinário; preservar distinção deste fluxo e aquisição extraordinária alternativa A. metamagia_basica.py blob 24008a808586e493e70ba968a09c5dad38ba9592, 96–111 rejeita repetição e espaço acima do 9º; inventario_carga.py blob 3b733c34fbc4ae4c5a386dbdaca67b187cdc0e2d, 92 protege ciclo, 143 rejeita capacidade excedida. Corroboração na r89, não prova de comportamento da publicação. Suplementos R83/R84 têm modos --all nas linhas 83/94 respectivamente. AUDITORIA-R89.md linha 30 prescreve Node 24 e build; ambiente atual Node 22.16.0. Livro Completo do Arcano cap. 7 p. 189–190 e Guerreiro cap. 4 p. 150–151 confirmam distinção de bônus épicos de ataque/resistência, continuidade de DV/perícias e necessidade de progressão específica de PdM de dez níveis; não extrapolar tabelas ordinárias nem inventar progressões.
Impedimento: container atual contém os 16 PDFs, não o ZIP auditado nem exportação; git ls-remote falhou por resolução DNS de github.com. Busca de arquivos não recuperou o ZIP exato. Conector GitHub permite leitura textual, mas não transferência direta de arquivo binário ao container por fetch genérico. Não foi executado novo build ou suíte nesta retomada. Preservar 34/34 resultados históricos do ZIP SHA256 7c59788ff78a301d98fb9d82e4feaee13fef8bd4f1fdf7c6ccb6b3f0d45f415c; não atribuí-los à r99. Solução: disponibilizar ZIP integral da revisão efetivamente publicada e exportação de teste, ou executar em ambiente Codex com checkout e acesso ao artefato publicado, Node compatível, build e subprocessos com logs/códigos de saída. Comparar hashes, executar R83/R84 --all, auditorias de preços/pesos --built quando aplicável, matriz normativa individual de classes/talentos, testes dirigidos M/A e classificação transversal de bloqueios. Não repetir suítes comprovadas salvo diferença relevante. Etapa 1 aberta, etapa 2 preliminar, alternativa A preservada, etapa 4 não iniciada. Nenhum temporário criado nesta retomada, nenhum original alterado, exceto acréscimo documental autorizado neste arquivo.


## 32. Etapa 1 — consolidação de evidências de 26/12/2026

**Registro de auditoria, não homologação nem autorização de mudança.** Este complemento prevalece sobre as hipóteses das rodadas iniciais nos casos abaixo. O histórico até a §31 permanece íntegro. Base documental relida em main, 8d992ec7ebbf606f6f20af0c3a6d9c05c3f5e981, blob 0eeebb6cf06c53c51fc8fa6525cc318bae4e07a4. Identidade da campanha conferida na entrada operacional; escopo exclusivo: mecânica da Ficha 2.0 e atualização deste registro. Nenhum ensaio requer ativar a ficha real. As decisões §§15, 19, 29 e 30 permanecem vigentes. Nenhuma migração ou etapa 4.

### 32.1 I-001 — duas bases distintas, comparadas

* Gerador-de-Campanha/main, b3dee994f6537f37a282f04eb3819757887daa9f, árvore de integração da ficha: r89, não confundir com a versão do gerador de campanhas. O arquivo ZIP enviado corresponde à revisão 89; 1.908 caminhos e conteúdos da subárvore do site confrontados com a base histórica do projeto Sites. 
* Gerador de Fichas 2.0, instalação vinculada, versão Sites 44, fonte 6a11c4df2cf11a77a2e5d6bc820f4ad97760ab74. O manifesto campanha.json informa revisão 99. A consulta de retomada confirmou essa mesma fonte. A compilação local foi feita em cópia isolada; a diferença r89→r99 de dist/motor atinge 16 arquivos (+2.242/−56). O repositório consultado não constitui prova isolada da versão servida. **Não transferir o resultado 34/34 da r89 à r99.**
* Exportação de referência em leitura, com validação do resumo SHA-256 do estado antes da descompressão. Consultas em memória, sem importação na coleção, sem persistir contrafactuais. As versões de código, não o cadastro vivo, foram objeto de comparação. Os subprocessos independentes registraram saída e estado por lote. Não contar uma interrupção, um teste adaptado ou uma descrição de catálogo como aprovação.

### 32.2 Provas complementares do motor e da exportação

|Referência|Procedimento e resultado|Conclusão de auditoria|
|---|---|---|
|M-001/002/017|Livro Completo do Guerreiro, Lâmina Arcana, PDF 69–70, tabela 2–25. testado o registro ref-253: no ingresso, BBA +4 e uma confirmação textual; tanto 2 como 6 graduações de Conhecimento (arcano) mantêm o mesmo resultado estruturado. No 1º nível da classe não há avanço automático de conjuração. O retorno de avanço também foi vazio nos níveis 3, 5, 7 e 9.|Confirmado. O livro prevê avanço nos cinco níveis ímpares. Os requisitos de perícia (6 graduações), proficiências, magia arcana de 2º e condição especial não estão todos representados como verificações individuais. A exigência de BBA na tabela de ingresso é +4, não +5; não tratar o total de um teste de perícia como graduações. Não se declarou inválida nem se retirou a classe do personagem.|
|M-003|Quatro simulações com o mesmo estado, Mago sem especialização. Sem acréscimos: 4/5/5/3. Só INT +6: 4/6/5/4. Só avanço de classe +1: 4/6/5/3/2. Com ambos: 4/7/5/4/3. Círculos desde 0. Nível de conjurador observado 7; com acréscimo separado de +1 ao NC, 8.|São variáveis distintas. Mago 6 com avanço de Lâmina 1 usa a linha 7 (4/4/3/2/1), não apenas NC maior. INT 29 dá +9, portanto mais 3/2/2/2 nos círculos 1–4 se a melhoria de +6 for elegível e mantida. O número de espaços não representa magias efetivamente preparadas nem autoriza conceder recursos. Livro do Jogador, tabelas de atributos e de mago; motor edicao.caster_spaces e prestigio.casting_steps.|
|M-004|Guerreiro 1/Mago 6/Lâmina 1. Ranger calculado 0, canal de primeiro círculo com NC 0; grupo na lista de conjuração inativa e nenhuma magia corrente nesse canal. Consulta de níveis (0,0,0).|Há resíduo, mas não prova de que acrescente espaços. Não usar nível zero como uma linha válida da tabela 1–20. Não excluir histórico.|
|M-005/006|A projeção fornece CA 34, toque 22, sem Destreza 28. Fortitude +19, Reflexos +18, Vontade +21 e iniciativa +12. A tela utiliza campos distintos para toque e desprevenido. Os três testes de resistência mostram prisma +1, manto +5 e pedra de sorte +1. Iniciativa considera sorte +1 e cinturão +2; os demais bônus consultados aparecem discriminados.|Confrontar as parcelas, e não apenas a soma: bases de resistência 6/2/7; atributos +6/+9/+7. Total previsto 19/18/21 se as três fontes estiverem vigentes. A CA reúne 5 de deflexão, 5 de armadura natural, 1 de intuição e 7 de armadura: 10+6+5+5+1+7=34, sem armadura e natural 22 e sem os 6 de DES 28. O modificador efetivo aqui é limitado; não substituir automaticamente por +9. Não imputar defeito à interface só pelos traços do desenho aprovado.|
|M-007/008|FOR 25, DES 28, CON 23, INT 29, SAB 24, CAR 22; modificadores +7/+9/+6/+9/+7/+6. Histórico da exportação: nível 1 com 32 pontos e mais sete níveis com 8 cada; total 88. Conhecimento arcano: custo 2 no guerreiro, 4 pontos → 2 graduações. O teste chega a 13; não atende a uma exigência de 6 graduações.|Conferido custo e distinção entre pontos e graduações. O histórico registra a sessão 5 nos níveis 6–7 e sessão 6 no 8º. O tomo de INT +3 tem conclusão registrada na sessão 4. Não usar diadema como crédito retroativo, nem redistribuir automaticamente.|
|M-009|Uma pedra com modalidade orbital e doze recusas no comando de órbita; item concedendo bônus não equivale a item em órbita. O prisma verde-pálido consta nas contribuições da projeção.|Confirmada a distinção. Não inferir permissão para ativar objeto guardado. Permanece a deliberação de configuração e indicação perceptível, sem ativação unilateral.|
|M-010|Mesma exportação, ataque total, espadas longas +3 e mãos recíprocas. r89: +13/+13, dano 1d8+11 e 1d8+7. r99: +12/+12, dano 1d8+10 e 1d8+6, 19–20/×2. Em cópias, a capacidade isolada do talento eleva o ataque a +15 e +14 respectivamente, sem mudar dano/crítico.|Na r89 as Braçadeiras do Guerreiro Arcano premiavam as espadas com competência +2 e +1 de dano. Na r99 o efeito consta com filtro da arma Arco Energético de Hank, não das espadas. O +1 do prisma não acumula com o +2 de competência e volta a prevalecer quando o segundo é excluído. O defeito independente da penalidade por duas armas persiste.|
|M-011|Cálculo dos registros de avanço vigentes, não das linhas antigas de reconstrução: 10 + 6×4 + 8 = 42; oito dados, CON atual +6, 42 + 48 = **90 PV**. Alterar o modificador apenas na função de cálculo para +5/+7 devolveu 82/98. Para −2, 26. Nenhum bônus extra de PV.|Valor reproduzido. Os 15 históricos iniciais não são a rolagem pura. Somar 47 aos bônus atuais duplicaria parte do cálculo.|
|M-012|Lâmina 1 deve ignorar 10 pontos percentuais da falha arcana aplicável. A revisão de conjuração em metamagia_basica soma as peças, trata bardo leve e considera o componente gestual; o registro textual de classe não demonstra abatimento automático.|Cobertura insuficiente. Diferenciar a propriedade do item, benefício de classe, ausência de componente gestual e piso de 0%. Nenhuma alteração feita no inventário.|
|M-013|Carga 50,11 kg, leve, sem prova de duplicação no recorte testado. Preços e pesos devem separar aquisição, transferência, preço declarado, carga efetiva e estimativa.|Resultados anteriores mantidos, com ressalvas de versão na sequência.|

### 32.3 Aquisição, requisitos e limites

A prova com duas espadas usou o talento ativo e verificado, não uma suposição de ausência do talento. A r99 compõe +5 base, +7 de Força, +3 de melhoria, +1 de competência e −4 de duas armas. O Livro do Jogador (combate com duas armas) e o Livro Completo do Aventureiro (PDF 111) distinguem a mão secundária para as penalidades. Com os requisitos satisfeitos e as fontes vigentes, −2 produz **+14**, sem transformar o dado da arma nem o multiplicador. A capacidade simulada não é uma alteração da ficha. A divergência anterior de +1 no dano deve ser analisada nesta revisão, não repetida como se ainda fosse a mesma.

**M-014/015/021 — alternativa A.** Na cópia, uma concessão de Fortitude Maior (great-fortitude) com motivo alterou 19→21; sem motivo houve recusa. Os pedidos de rapid-shot e greater-two-weapon-fighting sem pré-requisitos foram recusados mesmo com motivo e confirmação. O fluxo não satisfaz a decisão. A aquisição extraordinária aprovada permite registrar e aplicar os efeitos com advertência consultável, sem consumir escolha ordinária e sem exigir narrativa. Não transformar a exceção do Gerador em dispensa automática das condições da campanha. Preservar §§15, 19, 29–30.

**M-019.** Teste de entrada dos 65 talentos épicos suplementares: barreira de nível 20, passagem da barreira específica aos 21, sem atribuir os demais requisitos por isso. Para 189.999/190.000/209.999/210.000 XP o maior nível devolvido foi 19/20/20/20. Não confundir catálogo épico com progressão executável acima de 20. No teste de espaço, Acelerar Magia elevou 5→9, sem elevar a CD pelo mero consumo do espaço; 6→10 e repetição foram recusados. Manter a decisão sobre exceções verificáveis e não extrapolar progressões de classe.

**Comparação de resultados.** Os números anteriores são evidências de ensaio, não certificados de correção. A matriz e os limites de alcance da auditoria substituem as estimativas de cobertura das rodadas preliminares. A alternativa A permanece aprovada e não implementada por esta auditoria.

## 33. Etapa 1 — parecer consolidado, falhas e limites de prova · 26/12/2026

**Resultado: motor reprovado nos casos discriminados; homologação não concedida.** A pauta técnica dos oito eixos foi executada, com resultados positivos, negativos e inconclusivos. Não se confunde “consegui executar o teste” com “o programa passou” nem com “o cadastro reproduz integralmente o livro”. O critério de cobertura do §6 foi atingido para os mecanismos ali enumerados. A conferência normativa individual integral pedida no §31 não ficou demonstrada. Por isso não se dá baixa integral na etapa 1. Este é o parecer consolidado de auditoria, não uma nova pauta de desenvolvimento.

### 33.1 Identidade, compilação e resultados que podem ser reutilizados

A seção 32 foi gravada em fcf26870f113d038bda2f86f42f304041ed37511 e relida. O ZIP da §21 (SHA-256 7c59788ff78a301d98fb9d82e4feaee13fef8bd4f1fdf7c6ccb6b3f0d45f415c) não é a distribuição publicada. Na retomada final foi possível obter novamente a árvore diretamente da fonte do Sites, sem push, em 6a11c4df2cf11a77a2e5d6bc820f4ad97760ab74. I-001: **divergência de versões determinada**, não igualdade. A identidade é a da fonte vinculada à publicação, não uma declaração de igualdade binária entre um ZIP r89 e a resposta HTTP de todos os clientes. O recorte da exportação é o da §32, não uma leitura atualizada da coleção. Não confundir o manifesto do gerador de campanhas com o da integração.

* Ambiente isolado, compilação com `npm run build`, Node v24.24.0, Python 3.12.16. Resultado da recompilação: Identidades verificadas 3290 entradas principais, 2014 referências; Registros de suplementos validados e integrados 1285. Árvore Git da cópia sem modificações rastreadas ao fim. Para montar somente o motor de ensaio, usar a rotina de inicialização de tests/homologacao.py sobre dist, extraindo regras.zip e aplicando os módulos da mesma revisão. Diretório de trabalho temporário próprio, sem conexão com salvamento real. Scripts em processos separados, saídas por lote e verificação dos códigos de término. Não somar novamente resultados que se sobrepõem.
* Os 16 PDFs disponíveis foram comparados por SHA-256, um a um, com os 16 registros de livros do índice complementar desta revisão: **16 coincidências**. Isso prova a identidade das fontes acessíveis, não sua incorporação integral. A pasta não contém o Complete Mage, citado no cadastro de Armamento Somático (p. 47). Um índice interno não substitui a conferência de uma fonte ausente. Nenhum original, conteúdo de jogo integral, segredo, JSON pessoal ou estado sintético incorporado à documentação.
* A seção 25 continua válida. M-022: o teste de Bestiário R87 passou depois da transformação correta. Não é o motivo da reprovação atual. A distinção entre os números históricos §§20–25 e a base nova é obrigatória.

### 33.2 Regressão da publicação e suplementos

**38 scripts Python na revisão 99.** Em 32 há resultado favorável no escopo executado. Cinco retornaram falha e um não conseguiu abrir o navegador. Na contraprova, os mesmos cinco retornaram código 1, e o sexto terminou antes das asserções visuais. Não se atribuem os seis ao motor matemático. Nesta tabela, trocar um dado no procedimento de diagnóstico não equivale a aprovar o programa original.

|Procedimento|Resultado e delimitação|
|---|---|
|auditoria_r78, auditoria_r79|Controles históricos: 3.287 registros e 606 magias; compilado: 3.292 e 611. Na R79, 19→20 magias de círculo zero; confronto das chaves antigas distingue inclusão de perda. A sonda derivada da R78 com contagens atualizadas prosseguiu nas três rodadas. Os arquivos originais continuam reprovados nessa base.|
|regras_personagem|Interrompe em Bordão sem valor unitário positivo. Uma valoração exclusivamente em memória deixa o controle prosseguir, inclusive preparo e metamágica. Não constitui preço oficial, não aplicar à ficha.|
|suplementos_r86|Reprodução: Cinto de Muitos Bolsos sem peso unitário explícito. Divergência entre o cenário histórico de aquisição e o contrato r99. Não é evidência de reprovação de todos os suplementos.|
|auditoria_pesos|Cenário antigo de peso zero diverge da política de estimativas e dados obrigatórios. Em vez de dispensar o teste, lote independente com 12 processos: 2.173 identidades, 1.990 sem divergência nesse controle, 179 estimativas para modelo com peso zero (76 × 0,01; 15 × 0,05; 88 × 0,10 kg), quatro impedimentos de valor: clava, funda, bordão e azevinho e visco. 1.990 + 179 + 4 = 2.173. Estimativa não equivale a peso real.|
|tipografia_inventario|O inicializador Chromium devolve 127: não encontrou /usr/lib/chromium/chromium. O Python saiu com 1. Falha de ambiente anterior à medição CSS, não diagnóstico de regra. Usar Playwright com binário Chromium compatível provisionado, sem substituir a interface nem inferir aprovação.|
|homologacao|Execução normal favorável. Na reabertura histórica adicional, r98 compatível no controle usado; r89 diverge no comparador estrito de inventário. Quatro itens; seis campos de peso estimado, agrupamentos, ícones e efeitos pessoais. Não equivale a demonstrar perda monetária nem a aprovar migração.|
|suplementos_r83 e suplementos_r84, modos --all|Concluídos em ambiente compilado: R83, 214 talentos, 131 itens, 43 propriedades, 58 opções e 158 modelos; R84, 35 relíquias, 14 controles diários, 23 cajados e 79 custos, além das 29 escolhas de bruxo. A verificação de 391 condições de fronteira não deve ser somada como novos talentos. R82, R85 e R86 não têm o mesmo seletor ampliado.|
|Preços e cargas|No agrupamento de preços compilados: 1.908 modelos + 265 suplementares; 4 declarados, 1.851 publicados, 57 adquiridos e 4 edições; zero erro nesse verificador. O resultado histórico de pesos compilados não valida pesos da r99. Inventário r95 e unidades r97 passaram nos modos A e B, sem relação com a alternativa A de talentos.|

**Reprodução mínima:** na fonte fixa, compilar antes dos ensaios. Usar um diretório temporário por processo, com argumento posicional nos scripts que o exigem. Executar `python tests/suplementos_r83.py DIR --all`, R84 análogo, `python tests/auditoria_precos.py DIR --built` e o controle equivalente de pesos, `python tests/auditoria_r78.py DIR N` para N em 1, 2, 3 e `python tests/homologacao.py DIR` com cada revisão histórica separadamente quando aplicável. Isolar posição do primeiro erro de dados; não editar os testes originais, nem inventar preço ou peso para obter verde. Os códigos e resultados consolidados são o registro; saídas brutas e cópias de execução não são artefatos permanentes desta rodada.

### 33.3 Classes — M-001, M-002, M-004, M-016, M-017

Censo por identidade, não por nome: 31 básicas/de personagem ou PdM (11 do Jogador e 20 adicionais) e 146 de prestígio (16 do Mestre, 130 suplementares). Os dois arquivos de cadastro de classes básicas têm 13 + 18 entradas. Há 177 IDs distintos, mas nomes semelhantes e IDs internos diferentes não são intercambiáveis. Perfis de ataque bom/médio/ruim: 70/64/43. Em todos os 1.884 pares classe–nível, recalculados 1.884 bônus base de ataque (BBA) e 5.652 resistências. Usando respectivamente n, piso(3n/4), piso(n/2), e para cada resistência boa 2+piso(n/2) ou baixa piso(n/3), os resultados internos coincidem. Somam-se as parcelas de cada classe **já arredondadas**. O controle de 190 pares de níveis positivos até soma 20 conferiu ataque e as três resistências, inclusive o +2 inicial duplicado onde aplicável. Ver Livro do Jogador, capítulo 3 e multiclasse; Livro do Mestre, capítulos 4 e 6. Não tomar a fórmula usada no cadastro como fonte independente para escolher o perfil da classe.

Segunda leitura: texto com posições preservadas dos PDFs. Buscar, em janela de duas páginas de cada lado da referência, nome normalizado e sequência de nível, BBA (primeiro ataque), Fortitude, Reflexos e Vontade. Ajustar páginas impressas versus arquivo (em particular +4 no núcleo do Mestre); ignorar caracteres de ordenação e ataques iterativos no campo do BBA. O primeiro rastreio de 110 tabelas/1.219 linhas foi **ampliado**, não somado: 1.529 posições numéricas compatíveis, 138 perfis com âncora e sequência completa (1.479 níveis); outros 50 níveis compatíveis em sequências incompletas. Faltam 355 posições inequívocas nesse leitor. Um perfil vizinho pode ter o mesmo padrão; os números são de triagem, não aprovação de poderes, DV, restrições, exceções de salvamento, custos de classe ou texto. A extração do Jogador para Faerûn é particularmente ruidosa: 25 perfis/205 linhas sem sequência aceita. Não imputar 205 erros a esse suplemento.

**Ingresso e conjuração.** Guerreiro humano novo, nível 1 padrão da suíte, sem habilidades de campanha: chamar a verificação de requisitos no primeiro nível de cada uma das 146 classes de prestígio e, para cada condição, enviar a confirmação vazia e depois contendo a chave da condição. Em 272 condições houve 3 verdadeiras, 135 falsas e 134 manuais. As 544 tentativas isoladas confirmaram a distinção: confirmação não supera falso; só o manual depende de atestado. Das 138 automáticas, 60 de BBA e 28 de graduações testadas também imediatamente abaixo e no mínimo: 176 respostas esperadas. Em 73 classes toda a admissão se reduz à confirmação. Nos 146 controles com nível da classe já positivo, a função devolve lista vazia por construção: isso **não** autoriza concluir que uma entrada passada foi legal. Não aplicar uma revalidação retroativa à ficha.

Os 11 cadastros centrais com configuração de conjuração se repartem em dois de progressão própria, seis de avanço simples, um de avanço dual, um de nível de conjurador e um de espaços bônus. Não confundir esses casos. Nas 130 classes suplementares não há configuração equivalente. O texto de habilidades não cria por si o vínculo com um canal. Não se trata de declarar 130 erros nem de negar que existam efeitos implementados fora do registro. A matriz individual no fim desta seção documenta a incidência.

**Achado novo M-023 — falha de ingresso reproduzível, prioridade alta.** Em `dist/motor/prestigio.py:155–175`, o caminho de identificação por referência de catálogo devolve o booleano verdadeiro; o chamador trata esse retorno como uma lista de parâmetros. Consequência observada: `TypeError: 'bool' object is not iterable`. A confirmação manual não resolve uma exceção que ocorre antes de haver resultado.

1. Controle: criar guerreiro humano de primeiro nível com o construtor de testes. Invocar a avaliação inicial das 146 classes, uma por vez: nenhuma exceção nesse estado.
2. Adquirir Ataque Poderoso pelo próprio comando de catálogo, com confirmação, na cópia de teste. Repetir para Algoz: exceção. Inativar apenas esse talento na cópia: o requisito consultado isoladamente retorna falso. Testar o mesmo nome sem vínculo não é o mesmo caso.
3. Varredura isolada das 20 cláusulas de talento direto: para cada uma, inserir na cópia um talento ativo com referência canônica correspondente; em seguida testar o outro espaço de nomes e o controle com referência e nome não coincidentes. Cada um dos dois vínculos provocou 20 exceções; os 20 controles negativos retornaram falso. São **20 cláusulas**, não 40 defeitos nem 20 classes.
4. Dez exposições: Algoz, Anão Protetor, Andarilho do Horizonte, Arqueiro Arcano, Arquimago, Dançarino das Sombras, Duelista, Mago Vermelho, Mestre do Conhecimento e Taumaturgista. Reproduzido por aquisição real em cópia para sete delas com Ataque Poderoso, Tolerância, Vitalidade, Foco em Perícia, Foco em Arma e Foco em Magia, em estados independentes. Não se afirmou que a personagem satisfazia todos os demais requisitos. A falha interfere na avaliação antes dessa conclusão. Aceite futuro: ausência, presença, inatividade, especialização certa/errada, quantidade de escolhas distintas e entrada já adquirida, sem quebrar a lista de progressão.

### 33.4 Talentos — pré-requisitos, aquisição, efeitos e alternativa A

**Universo e método.** Unir por identidade os registros de talento do índice principal, livros básicos, expansão e revisão 89. Resolver cada referência pelo mesmo catálogo que o comando usa. São 579 entradas (113 + 2 + 452 + 12), incluindo um molde editorial, não 579 talentos de jogo válidos. Os 570 identificadores do validador existem no catálogo. Há 948 cláusulas, 9 de conferência manual e 939 executáveis. Entre estas há 350 vínculos a talentos, com 99 destinos distintos e nenhuma referência órfã no controle por chave. Um vínculo resolvido não prova que seu efeito funcione.

**Prova individual de predicados.** No processo separado, para cada chave, guardar a lista de regras, testar uma condição isolada e restaurar a lista em memória em bloco de saída garantida. Testar mínimo menos um/mínimo, graduação real, domínio, alinhamento, escolha compatível, mesma arma/escola, classe, lista de talentos válidos e ausência, conforme o tipo. Em 939 pares o resultado foi pendência no negativo e nenhuma pendência no positivo (1.878 respostas); valida limites **codificados**, não a transcrição do livro. No ensaio do conjunto, incluindo todos os requisitos, o guerreiro de referência não apresentou pendência automática em 143 de 579 consultas com opção de controle. Não confundir essa consulta com aquisição.

**Fluxo completo, sem trocar as rotinas.** Reiniciar a partir do mesmo guerreiro humano 1, duas escolhas gerais abertas. Usar primeira opção cadastrada, escola Evocação ou parâmetro textual de controle quando exigido. Enviar o comando de aquisição com referência do catálogo e confirmação, primeiro com motivo de ensaio e depois sem motivo, sempre em cópia nova. Foram 579 + 579 operações; comparar o estado de entrada com cópia profunda após cada retorno. Para os 513 com pré-requisito textual, ainda executar sem confirmação: 511 pedidos de conferência, um bloqueio pelo requisito e um molde inválido. O teste inicial sem parâmetros de nove entradas foi substituído pelo ensaio parametrizado; não inflar o total.

|Saída por fluxo confirmado|Com motivo|Sem motivo|
|---|---:|---:|
|Registrado|141|141|
|Recusado por pré-requisito|436|436|
|Molde “Nome do Talento” recusado|1|1|
|Mente Aberta encaminhada à Progressão|1|1|
|Escolhas iniciais após cada sucesso, partindo de 2|2|1|

**M-014/015/021.** O campo motivo preserva a escolha inicial, mas não libera o requisito. Sem motivo consome a escolha. Nas 141 admissões foi comparado o conjunto de projeções numéricas comuns antes/depois. Dez produziram variação observável nesse estado. Vitalidade: PV 11→14; Iniciativa Aprimorada: 1→5; Fortitude Maior: 3→5; Reflexos Rápidos: 1→3; Vontade de Ferro: 2→4. Nos outros casos há efeitos de deslocamento, resistência ou PV e regras de magia; não há equivalência entre alterar a projeção genérica, ser útil numa situação e ter efeito durante uma ação. Nove dos 141 tinham regras mágicas associadas e um registrou efeito direto nesse recorte. Não classificar os demais como defeituosos por subtração.

**Caso positivo de bloqueio, caso de verificação manual e cadeia.** Fúria Adicional (Livro Completo do Guerreiro, PDF 104) exige fúria ou similar. Guerreiro 1 sem fúria: sem confirmação houve recusa; após confirmação entrou, uma nova ocorrência foi admitida, mas o controle de indisponibilidade ficou vazio. Em sentido inverso, o teste de Aleijar (BBA +4 e ataque furtivo) detectou o BBA insuficiente, mas o requisito de ataque furtivo não aparece nesse vetor. Dos 513 com requisito textual, 47 não têm predicado não vazio. Um é o molde recusado; **os 46 restantes entraram após confirmação**. Misturam obrigações narrativas, situacionais e requisitos mecânicos; não são 46 erros automaticamente. Exemplos: Foco em Tatuagem, Telling Blow (Player’s Handbook II, PDF 83) e Fúria Adicional. O nome “Foco em Tatuagem” tem condição regional e de especialização, não um teste numérico único. Nove identidades nem sequer têm entrada no dicionário: molde, Foco em Tatuagem e sete talentos de monstros. A lacuna de 47 inclui entradas com listas vazias; as nove ausências não se somam a ela.

Na cópia, registrar Ataque Poderoso e depois Trespassar. Com um avaliador que só altera a Força consultada na recomposição, **13→12→13** gera respectivamente zero, duas e zero indisponibilidades. A segunda é transitiva. Não remover nem reconstruir a ficha em decorrência do teste. Para Armamento Somático (sup-10331), manter Identificar Magia em 5 e testar Concentração em 4/5: negativa/positiva. O efeito consta em previa.py no exame do componente gestual e não dispensa materiais ou foco. A regra do livro não fornecido continua distinta da prova de execução. Repetição: Fúria Adicional aceita a segunda concessão; Iniciativa Aprimorada e Fortitude Maior a rejeitam. No suplemento, 47 entradas parametrizadas, 52 repetíveis e 20 com usos. Não inferir passividade de todo benefício.

**Alternativa A, decisão final da §30, não revisitada.** Reprovação funcional do caminho extraordinário atual: negar antes do registro ou retirar automaticamente o efeito não é o comportamento aprovado; permitir por confirmação indiscriminada e sem sinalizar a pendência também não é. O aceite é adquirir separadamente **com efeitos e advertência consultável**, sem narrativa obrigatória, nível novo ou débito da escolha ordinária. Manter o método ordinário separado e não tornar elegível por engano todo derivado de uma exceção. Não se prescreve perda de talento, gasto de desejo, preço ou retificação histórica. Nada foi implementado.

<details><summary>46 chaves com pré-requisito textual, sem predicado automático, aceitas na sonda confirmada</summary>

tattoo-focus; sup-383; sup-384; sup-385; sup-386; sup-387; sup-404; sup-5770; sup-5774; sup-5785; sup-5792; sup-5806; sup-5117; sup-5123; sup-5127; sup-5134; sup-5142; sup-5148; sup-5170; sup-5131; sup-5466; sup-6254; sup-6255; sup-6258; sup-6266; sup-6278; sup-6286; sup-6796; sup-6797; sup-6885; sup-9353; sup-9362; sup-9971; sup-9978; sup-10000; sup-10010; sup-10018; sup-10026; sup-6262; ref-4768; ref-4771; ref-4775; ref-4777; ref-4778; ref-4779; ref-4780

</details>

**Resultados por nome.** Mudança em projeção escalar: Fortitude Maior; Iniciativa Aprimorada; Reflexos Rápidos; Vitalidade; Vontade de Ferro; Ligeiro; Reflexos Visionários; Pés Ligeiros; Resoluto; Improved Toughness. Regra de magia registrada: Acelerar Magia; Ampliar Magia; Aumentar Magia; Elevar Magia; Estender Magia; Magia sem Gestos; Magia Silenciosa; Maximizar Magia; Potencializar Magia. A admissão, o registro de uma regra e a aplicação em situação pertinente são provas distintas.

### 33.5 Conferências matemáticas complementares — esperado, observado e limite

Foram obtidas duas saídas independentes, 10.895 e 2.092 comparações sem diferença frente aos oráculos descritos abaixo. Mais 16 relativas a acúmulo e 18 de concentração. **São asserções, não personagens distintos nem 13.021 regras homologadas.** Incluem as 7.536 comparações de classes e os 176 limites de ingresso já descritos. As funções aritméticas de ficha35.matematica foram avaliadas separadamente das chamadas integradas de projeção. O fato de a soma elementar passar não inocenta o seletor de efeitos a montante.

|Área|Entradas e referência de controle|Saída e significado|
|---|---|---|
|Progressão e perícias (M-007/008/016)|Níveis 1–20; tetos n+3 e metade exata; custos 1/2 segundo a classe que recebe o ponto. INT −5 a +15; bases 2/4/6/8, humano sim/não, inicial sim/não. Graduações 0, ½, 1, (n+3)/2 e n+3, com e sem treino exigido.|40 tetos, 336 orçamentos e 200 testes de uso. No 8º: 11 e 5½; meia graduação não concede +1 nem habilita sozinha uma perícia que exige treino. O teto de multiclasse e o preço do nível corrente não se confundem. Na exportação, 32+7×8=88; a sequência conhecida do tomo não é prova completa da atribuição de cada compra. Nenhuma redistribuição.|
|Atributos, PV e resistências (M-005/006/007/011)|Valores 1–50; PV com 10, seis vezes 4 e 8; CON −2 a +7; rejeitar 5 em d4. Bases 1–20, modificador −5 a +10. Bônus 2 no teste de resistência.|50 modificadores, 10 somas de PV, 320 resistências, 320 iniciativas; total de PV entre 26 e 98, 90 com +6. Há também controles de teto, não homologação de qualquer correção histórica.|
|Ataque, dano, defesa e bônus (M-005/006/009/010)|BBA 0–20; 21 listas iterativas. 320 ataques, tamanho médio, outro +2 e distância −4. FOR −5 a +15 com três empunhaduras, leve/não; crítico ×2, ×3, dois ×2 e ×2 com ×3, parcela adicional 5 fora do multiplicador. CA: DES −4…+9, teto 6, toque/sem DES; segunda série, DES −2 e armadura de 1 a 30.|126 controles de força, quatro de crítico e 116 de CA; DES negativa não desaparece no desprevenido. Em 16 combinações de +1 e +2 nos tipos melhoria, competência, deflexão, resistência, sorte, esquiva, sem tipo e moral, fonte igual/diferente: +2 nos tipados usuais, +3 nas exceções de fontes distintas. CA e resistência da §32 dependem da elegibilidade dos itens. Não generalizar a regra a toda circunstância ou à mesma origem repetida.|
|Redução de dano, resistência, carga e recipientes (M-013/020)|Dano 0…20, resistências 0/5/10/30 e imunidade; redução 5/– e 10 com duas propriedades, operadores “todas” e “alguma”. FOR 1…39: exatamente em cada um dos três cortes e 0,01 kg acima.|168 mitigações e 168 reduções. Prevalece a maior redução aplicável, não a soma; após superar a maior resta a menor. 234 fronteiras de carga. FOR 25: leve até 133 kg, média até 266,5, pesada até 400. No fluxo real, contentor limitado a 10 kg e conteúdo de 9,999/10/10,001: aceitou, aceitou, recusou. Na sonda isolada de excesso antigo, 2→1 e 2→2 passaram; 2→3 foi recusado. A carga conhecida não prova que um peso desconhecido seja zero.|
|Magias (M-003/004/012/019)|Modificador −5…+15 e círculos 0…9; atributo 8…21. Separar espaço adicional, possibilidade de conjurar (10+círculo), nível efetivo, custo e dificuldade. Concentração defensiva e com 3 de dano, círculos 1 a 9.|210 bônus, 140 limites de atributo, 220 combinações de círculo, elevação e custo, 18 dificuldades. CD defensiva 15+círculo; com dano 10+dano+círculo. Ver §32 para os canais reais. Espaço não é preparo, seleção no grimório, lançamento, nível de conjurador ou recarga.|
|Limites|Consultas de experiência mínima, BBA, resistência e sequência iterativa em 21; DV fora da faixa.|Cinco recusas controladas, não falhas do processo. Não estender progressões comuns além do livro nem confundir a capacidade de importar um estado com a de adquiri-lo por nível.|

**Condição de medo, M-018.** Livro do Mestre, PDF 299 e 304, “Apavorado”: a condição inclui medo anterior e restrição de agir, com fuga e efeitos quando encurralado. No recorte em memória, ataque normal +12; abalado e assustado +10; apavorado mantém +12. Fortitude +19→+17 nos três. O motor distingue a lista de impedimentos e o conjunto de penalidades. A inconsistência verificável é permitir a consulta sem representar todas as consequências do medo. Não inventar uma jogada quando a fuga for obrigatória; se uma exceção permite atacar, verificar separadamente a penalidade aplicável. Não converter a ausência de −2 na consulta numa autorização para atacar.

**Conjuração e metamágica.** Oito ensaios de Acelerar Magia: uma ação padrão e uma rodada aceitas na via preparada; duas rodadas e um minuto não; quatro recusas no canal espontâneo genérico. É coerente com a restrição geral do Livro do Jogador (PDF 78, 81 e seção de metamágica), mas não prova tratamento de exceções. Metamagic Specialist em Player’s Handbook II, PDF 61, exige distinguir a alternativa efetivamente escolhida de um feiticeiro genérico. Conferir também as condições próprias de Metamagia Divina (Livro Completo do Divino, PDF 88). Manter diferentes a elevação real do círculo e o simples custo de espaço; não ativar automaticamente exceções sem registro. O motor distingue tempo curto, rodada, longo e desconhecido, bloqueia repetição e espaço final acima de 9. A falta de um caminho para espaços aprimorados constitui limite de cobertura.

**Progressão épica, M-019 e RC-002.** Regra de campanha preservada. Com personagem sintético de nível 1 e sem penalidade, recompensas 999, 1.000 e 2.999 foram integralmente creditadas no fluxo comum e no da campanha. Para 3.000 e 210.000, o comum creditou 2.999 nos dois; o identificador autorizado creditou integralmente 3.000 e 210.000. Mesmo com 210.000, o serviço de progressão não oferece 21. A regra de XP não implementa o restante da progressão.

Aplicação independente da barreira de aquisição a 452 entradas nos níveis 1, 2, 20 e 21: 1.808 resultados segundo categoria e restrição inicial. Outros 63 controles com opções previstas, 14 fora da lista, 18 de segunda escolha regional. No conjunto épico, os 65 pares 20/21 satisfazem somente a expectativa do filtro de nível. Referência: Livro do Mestre PDF 210; capítulos épicos de Guerreiro e Arcano citados na §31. No 21º, XP mínimo 210.000, bônus épico de ataque +1, resistência épica +0; no 22º, +1/+1. Não aumentar o BBA ordinário, criar novo ataque iterativo pelo bônus épico ou extrapolar automaticamente tabelas de prestígio. Não há homologação da campanha acima de 20. A continuidade de dados de vida, perícias, talentos, conjuração e avanços próprios continua sendo parte da diferença entre a regra e o teto encontrado.

### 33.6 Revisão transversal e consequência das decisões vigentes

|Onde|Situação observada|Critério de auditoria; não é uma implementação|
|---|---|---|
|Progressão, histórico, PV e perícias|Validações de avanço, reconciliação inicial, custos, limite, justificativa de edição e disponibilidade de escolhas.|Distinguir o orçamento ordinário de uma divergência histórica registrável. Preservar documento, ordem dos avanços, rolagens, INT na aquisição e CON atual. Não creditar ou retirar pontos.|
|Ingresso e suplemento|Falso, atestado e verdadeiro são diferentes; o filtro de entrada é omitido depois do ingresso. Existência de texto não implica cálculo. M-023 lança exceção.|Decisão do Mestre para o que for narrativo. Uma exceção de software não é uma advertência de regra; conferir as entradas automáticas e as recuperadas.|
|Talentos comuns e extras|Indisponibilidade transitiva, atestado sem medição em parte do catálogo, motivo obrigatório quando esgotadas as escolhas, restrições de quantidade, repetição, regional e iniciado.|Aplicar a leitura da §30 à via extraordinária. Ressalvar parâmetros incompletos que tornem o efeito indeterminado e repetições que a regra define de modo próprio. Não remover a proteção de chave, registro ou referência válidos.|
|Inventário, aquisição, carga e órbita|Preço e peso unitário positivos, ciclo, capacidade, modo de uso e posse não são a mesma coisa. A compra histórica pode ficar impossível antes da projeção de combate.|Preservar ciclo proibido, identidade, não duplicação, saldo real e tipo de dado. Excesso físico e desvios registráveis devem preservar o valor e acusar a divergência conforme §19. Distinguir estimativa, zero expresso, ausência e item sem preço comercial. Não equipar ou pôr em órbita por inferência.|
|Perfis, condições e recursos|A consulta de opções verifica a arma e a combinação em cópia descartável; escolha de mãos, munição, condição, usos, vínculo e reposição modificam o resultado.|Rejeitar referência inexistente ou repetição do mesmo exemplar incompatível com a estrutura. Um cálculo disponível não prova que a ação seja legal. Não duplicar gasto ou efeito; não reduzir a situação narrativa à matemática.|
|Conjuração, importação e XP|Estado de círculo, componentes, tradição, classe ligada, canal inativo e diferença de revisão influenciam a projeção. Entradas antigas devem ser distinguidas de nova aquisição.|Manter estados representáveis e preservação do original. Separar advertência consultável da proteção contra contrato inválido, versão defasada ou resultado incalculável. RC-001 e RC-002, §§2, 15, 19, 29 e 30 não são revogadas. Não equiparar autorização de registrar a ato ficcional, retificação do histórico ou autorização de publicar.|

### 33.7 Fontes, rastreabilidade e ponto de parada

**Fontes por assunto.** Livro do Jogador 3.5: capítulos 1, 3–5 e 8–10, tabelas de progressão, perícias, talentos, carga e combate com duas armas (PDF 124–126, 143–144 conforme o assunto); Livro do Mestre 3.5: classes de PdM e de prestígio, progressão épica, bônus, itens e resumo de condições. Livro Completo do Guerreiro PDF 69–70 e 104; Livro Completo do Aventureiro PDF 111; Jogador II PDF 61, 80 e 83. Abrir a página do PDF, não presumir que coincida com o fólio. Livro dos Monstros e volumes suplementares: confrontar o tipo de criatura, a ficha-base e os requisitos próprios; os resultados do Bestiário não constituem validação de todas as formas como personagens jogadores.

**Como repetir os dois casos de maior risco.** Na revisão indicada, a partir da raiz compilada e com o diretório de ensaio já inicializado por tests/homologacao.py, criar uma folha de ensaio e usar o comando de catálogo. O roteiro é especificação de entrada e saída, não código de mudança:

1. Partir de guerreiro 1 padrão, anotar suas duas escolhas. Referência do catálogo de Ataque Poderoso, confirmação verdadeira, motivo de ensaio → escolha preservada. Consultar o ingresso de Algoz com a calculadora recalculada para a nova cópia e nível atual de prestígio 0 → M-023. No controle com o talento desativado, o predicado específico devolve falso; não esperar elegibilidade geral.
2. Em cópia inicial independente, Fúria Adicional sem confirmação → pedido de confirmação; com confirmação → entrada sem diagnóstico automático. Comparar com Aleijar e com o contrafactual de §32.3. Registrar escolha inicial, efeito e pendência separadamente. A mudança de política extraordinária já foi decidida, não é pergunta ao jogador.
3. Para teste de regressão futuro, a ausência de erros de execução não bastará: sucesso ordinário mantém o consumo de uma escolha; o extraordinário deve preservar a escolha, manter os efeitos e sinalizar as divergências. M-023 precisa devolver resultados tipados mesmo com referência canônica e escola/arma explicitada.

**Rastreabilidade de talentos por fonte.** Formato: identidades auditadas / com âncora lexical na janela curta da página de referência, em índice do catálogo. Nome traduzido ou original com pontuação e acentos normalizados; recorte ±2, com ajuste de paginação. 01 92/86; 02 109/107; 03 14/1; 04 13/12; 05 67/62; 06 65/62; 07 47/44; 08 6/6; 10 47/13; 13 2/2; 14 5/5; 15 4/4; 16 105/105; fora do índice 3/0. Total 579/509. A busca ampla anterior achou 560 nomes no conjunto dos livros, inclusive menções em listas. A janela mais rigorosa não torna as outras 70 entradas automaticamente inválidas. Familiar Aprimorado, o molde Nome do Talento e Armamento Somático estão fora das 16 chaves bibliográficas nesse campo. Os livros 09, 11 e 12 não contribuíram com registros de talento por esse campo de origem, não foram declarados vazios ou desautorizados.

**Situação dos oito pedidos.** (1) I-001 respondido com distinção das bases. (2) Lotes ampliados concluídos e causas limitantes identificadas. (3) Todas as classes percorridas, com M-023 e falha de avanço; reconciliação normativa parcial. (4) Todos os IDs consultados e submetidos aos dois fluxos, limites por regra e efeitos observáveis; pendência de comprovação por situação e fonte. (5) XP, talento épico e metamágica testados, lacunas de suporte. (6) Alternativa A preservada e divergência demonstrada. (7) Cálculos, itens e contraprovas §§10–28 e 32–33. (8) Registro único no caminho autorizado. Não reabrir o mesmo teste de carga sem mudança pertinente e não registrar o desenvolvimento de solução como se fosse ensaio realizado.

**Impedimento objetivo e solução operacional.** A procura adicional na Biblioteca por Complete Mage, CompleteMage e Mago Completo não devolveu exemplar identificado. O cadastro local não contém a fonte normativa integral de todas as entradas. A versão publicada e os dezesseis livros fornecidos não são equivalentes a uma coleção completa de todos os suplementos citados. A exigência de prova individual não pode ser satisfeita renomeando uma regra manual como automatizada. Para completar a parte documental: vincular à coleção existente o exemplar autorizado de Complete Mage, conferir no original o talento somático e as exceções correspondentes; usar diretamente as imagens das páginas das 39 tabelas sem leitura completa, com atenção a Faerûn; conferir linha a linha requisitos, efeitos condicionais e progressão de magia, identificando página e resultado por ID. Para CSS, disponibilizar o executável Chromium da instalação isolada e repetir apenas o verificador afetado. Não é necessário recuperar novamente o ZIP r89 para esses controles. Correção de produto, regressão depois da correção e homologação pertencem a atos posteriores, e não são condições fictícias para aceitar um achado negativo da auditoria.

### 33.8 Matriz individual das classes na revisão 99

Código da fonte segundo o índice dos PDFs: 01 Guerreiro; 02 Jogador; 03 Mestre; 05 Arcano; 06 Aventureiro; 07 Divino; 10 Jogador para Faerûn; 16 Player’s Handbook II. Linhas são as coincidências numéricas da varredura da §33.3, não uma nota. Em ingresso, o primeiro número é o total de verificações e o segundo, quantas exigem declaração. A última coluna marca o caminho direto exposto ao M-023, não uma reprovação geral da classe. Incluem-se classes de PdM porque estão no cadastro.

<details><summary>177 identidades · 1.884 níveis · 146 classes de prestígio</summary>

|Classes por fonte e nome no cadastro|Linhas compatíveis / níveis|Entrada: regras / manuais|Exige talento direto|
|---|--:|--:|---|
|01 · Assassino do Oculto (ref-45)|5/5|4/1|—|
|01 · Batedor Halfling (ref-62)|0/10|2/1|—|
|01 · Bárbaro Frenético (ref-54)|10/10|2/1|—|
|01 · Cavaleiro (ref-106)|10/10|2/1|—|
|01 · Cavaleiro Protetor (ref-130)|10/10|2/1|—|
|01 · Cavaleiro de Thay (ref-140)|5/5|2/1|—|
|01 · Cavaleiro do Cálice (ref-118)|10/10|2/1|—|
|01 · Cavaleiro do Dragão Púrpura (Guerreiro) (ref-122)|5/5|2/1|—|
|01 · Caçador Sombrio (ref-100)|5/5|2/1|—|
|01 · Caçador da Floresta Sombria (ref-76)|10/10|2/1|—|
|01 · Caçador dos Mortos (ref-84)|10/10|2/1|—|
|01 · Chantre de Guerra (ref-148)|10/10|2/1|—|
|01 · Dervixe (ref-157)|10/10|2/1|—|
|01 · Destruidor (ref-172)|10/10|2/1|—|
|01 · Duelista (classe básica) (ref-1)|20/20|—|—|
|01 · Esmagador (ref-177)|5/5|2/1|—|
|01 · Espião Mental (ref-185)|5/5|2/1|—|
|01 · Gigante Atirador (ref-195)|3/3|2/1|—|
|01 · Gnomo Matador de Gigantes (ref-200)|10/10|2/1|—|
|01 · Guerreiro Urso (ref-216)|10/10|2/1|—|
|01 · Guerreiro da Natureza (ref-212)|5/5|2/1|—|
|01 · Iniciado da Ordem do Arco (ref-230)|10/10|2/1|—|
|01 · Justiciar (ref-232)|10/10|2/1|—|
|01 · Kensai (ref-246)|10/10|2/1|—|
|01 · Lâmina Arcana (ref-253)|10/10|2/1|—|
|01 · Lâmina Invisível (ref-264)|5/5|1/1|—|
|01 · Lâmina Maldita (ref-5)|20/20|—|—|
|01 · Mago da Fúria (ref-271)|10/10|2/1|—|
|01 · Mestre Bêbado (ref-288)|2/10|1/1|—|
|01 · Mestre da Mão Invisível (ref-300)|5/5|1/1|—|
|01 · Mestre do Arremesso (ref-281)|5/5|2/1|—|
|01 · Mestre em Armas Exóticas (ref-278)|3/3|2/1|—|
|01 · Metamorfo de Guerra (ref-310)|5/5|2/1|—|
|01 · Monge Tatuado (ref-319)|10/10|2/1|—|
|01 · Olho de Gruumsh (ref-321)|10/10|2/1|—|
|01 · Ronin (ref-328)|10/10|2/1|—|
|01 · Samurai (ref-19)|20/20|—|—|
|01 · Senhor das Rochas (ref-331)|10/10|2/1|—|
|01 · Trovador da Espada (ref-348)|2/10|2/1|—|
|02 · Bardo (bardo)|20/20|—|—|
|02 · Bárbaro (barbaro)|20/20|—|—|
|02 · Clérigo (clerigo)|20/20|—|—|
|02 · Druida (druida)|20/20|—|—|
|02 · Feiticeiro (feiticeiro)|20/20|—|—|
|02 · Guerreiro (guerreiro)|20/20|—|—|
|02 · Ladino (ladino)|20/20|—|—|
|02 · Mago (mago)|20/20|—|—|
|02 · Monge (monge)|20/20|—|—|
|02 · Paladino (paladino)|20/20|—|—|
|02 · Ranger (ranger)|20/20|—|—|
|03 · Adepto (ref-2383)|2/20|—|—|
|03 · Algoz (blackguard)|10/10|8/1|sim|
|03 · Andarilho do Horizonte (horizon-walker)|10/10|2/0|sim|
|03 · Anão Protetor (dwarven-defender)|10/10|6/0|sim|
|03 · Aristocrata (ref-2387)|0/20|—|—|
|03 · Arqueiro Arcano (arcane-archer)|10/10|6/0|sim|
|03 · Arquimago (archmage)|5/5|6/0|sim|
|03 · Assassino (assassin)|10/10|5/1|—|
|03 · Cavaleiro Arcano (eldritch-knight)|10/10|2/0|—|
|03 · Combatente (combatente)|15/20|—|—|
|03 · Dançarino das Sombras (shadowdancer)|10/10|6/0|sim|
|03 · Discípulo do Dragão (dragon-disciple)|4/10|4/0|—|
|03 · Duelista (duelist)|10/10|6/0|sim|
|03 · Hierofante (hierophant)|5/5|3/0|—|
|03 · Mago Vermelho (red-wizard)|10/10|8/2|sim|
|03 · Mestre do Conhecimento (loremaster)|10/10|4/0|sim|
|03 · Plebeu (ref-2393)|0/20|—|—|
|03 · Taumaturgista (thaumaturgist)|5/5|2/0|sim|
|03 · Teurgista Místico (mystic-theurge)|10/10|4/0|—|
|03 · Trapaceiro Arcano (arcane-trickster)|10/10|8/0|—|
|05 · Acorde Sublime (ref-4939)|10/10|1/1|—|
|05 · Acólito da Pele (ref-4928)|10/10|1/1|—|
|05 · Arcanamaca de Suel (ref-4942)|10/10|2/1|—|
|05 · Bruxo (bruxo)|20/20|—|—|
|05 · Discípulo da Estrela Verde (ref-4957)|10/10|2/1|—|
|05 · Dominador (ref-4969)|10/10|1/1|—|
|05 · Espiral do Destino (ref-4977)|5/5|1/1|—|
|05 · Exobiólogo (ref-4987)|10/10|1/1|—|
|05 · Geômetra (ref-5007)|5/5|5/1|—|
|05 · Guia dos Viajantes (ref-5013)|3/3|1/1|—|
|05 · Iniciado dos Sete Véus (ref-5019)|7/7|1/1|—|
|05 · Mago Selvagem (ref-5031)|1/10|1/1|—|
|05 · Mago da Guerra (ref-4916)|20/20|—|—|
|05 · Mago da Ordem Arcana (ref-5027)|10/10|1/1|—|
|05 · Mestre Transmogrificador (ref-5043)|10/10|1/1|—|
|05 · Mestre das Efígies (ref-5038)|5/5|1/1|—|
|05 · Peregrino da Canção (ref-5056)|10/10|1/1|—|
|05 · Punho Iluminado (ref-5070)|10/10|1/1|—|
|05 · Sábio Elemental (ref-5076)|10/10|1/1|—|
|05 · Sábio de Prata (ref-5088)|5/5|1/1|—|
|05 · Taumaturgo (ref-5094)|10/10|1/1|—|
|05 · Wu Jen (ref-4920)|20/20|—|—|
|06 · Batedor (ref-5476)|20/20|—|—|
|06 · Cavaleiro das Planícies (ref-5549)|3/3|1/1|—|
|06 · Caçador da Luz (ref-5524)|10/10|1/1|—|
|06 · Cão de Caça (ref-5530)|10/10|2/1|—|
|06 · Executor Noturno (ref-5558)|10/10|2/1|—|
|06 · Exemplar (ref-5565)|10/10|1/1|—|
|06 · Explorador de Masmorras (ref-5583)|10/10|1/1|—|
|06 · Fantasma Homicida (ref-5592)|10/10|2/1|—|
|06 · Infiltrador Noturno (ref-5596)|10/10|1/1|—|
|06 · Inquisidor da Luz (ref-5606)|10/10|2/1|—|
|06 · Ladino Mental (ref-5615)|10/10|1/1|—|
|06 · Ladrão Acrobata (ref-5618)|5/5|1/1|—|
|06 · Ladrão Arcano (ref-5488)|0/20|—|—|
|06 · Lirista Fochlucano (ref-5624)|10/10|1/1|—|
|06 · Maestro (ref-5629)|5/5|1/1|—|
|06 · Mago das Adagas Místicas (ref-5638)|10/10|1/1|—|
|06 · Mestre da Espionagem (ref-5647)|7/7|1/1|—|
|06 · Mestre das Feras (ref-5658)|10/10|1/1|—|
|06 · Mestre das Muitas Formas (ref-5663)|10/10|1/1|—|
|06 · Metamorfo das Adagas Místicas (ref-5673)|10/10|1/1|—|
|06 · Ninja (ref-5503)|20/20|—|—|
|06 · Ollam (ref-5679)|5/5|1/1|—|
|06 · Pirata Temível (ref-5683)|10/10|2/1|—|
|06 · Predador das Montanhas (ref-5693)|10/10|2/1|—|
|06 · Senhor dos Animais (ref-5696)|10/10|1/1|—|
|06 · Valentão (ref-5709)|5/5|1/1|—|
|06 · Vendaval (ref-5714)|5/5|1/1|—|
|06 · Vigilante (ref-5718)|10/10|2/1|—|
|06 · Virtuoso (ref-5728)|10/10|1/1|—|
|07 · Contemplativo (ref-6056)|2/10|1/1|—|
|07 · Corruptor (ref-6065)|10/10|2/1|—|
|07 · Cruzado Divino (ref-6071)|10/10|2/1|—|
|07 · Devoto da Guerra (ref-6078)|10/10|2/1|—|
|07 · Discípulo do Vácuo (ref-6091)|13/13|1/1|—|
|07 · Entropomante (ref-6099)|10/10|1/1|—|
|07 · Evangelista (ref-6108)|5/5|1/1|—|
|07 · Exorcista Sagrado (ref-6122)|10/10|1/1|—|
|07 · Fanático da Chama Negra (ref-6129)|10/10|1/1|—|
|07 · Geomante (ref-6140)|10/10|1/1|—|
|07 · Hospitalário (ref-6144)|10/10|2/1|—|
|07 · Inquisidor da Igreja (ref-6148)|10/10|1/1|—|
|07 · Libertador Sagrado (ref-6167)|10/10|2/1|—|
|07 · Lâmina Reluzente de Heironeous (ref-6162)|10/10|2/1|—|
|07 · Oráculo Divino (ref-6172)|4/10|1/1|—|
|07 · Peregrino da Ilha das Brumas (ref-6183)|10/10|1/1|—|
|07 · Perseguidor Consagrado (ref-6192)|10/10|2/1|—|
|07 · Privilegiado (ref-6026)|20/20|—|—|
|07 · Punho Sagrado (ref-6201)|9/10|1/1|—|
|07 · Sacerdote Ur (ref-6213)|10/10|1/1|—|
|07 · Saqueador de Templos de Olidammara (ref-6223)|10/10|2/1|—|
|07 · Senhor das Tempestades (ref-6226)|10/10|1/1|—|
|07 · Serviçal do Arco-Íris (ref-6233)|10/10|1/1|—|
|07 · Servo Radiante de Pelor (ref-6237)|10/10|1/1|—|
|07 · Shugenja (ref-6032)|20/20|—|—|
|07 · Templário Piedoso (ref-6244)|10/10|2/1|—|
|07 · Xamã Espiritual (ref-6036)|9/20|—|—|
|10 · Adepto das Sombras (ref-7861)|0/10|1/1|—|
|10 · Agente Divino (ref-7863)|0/5|1/1|—|
|10 · Agente Harpista (ref-7864)|0/5|1/1|—|
|10 · Campeão Divino (ref-7866)|0/5|2/1|—|
|10 · Campeão Martirizado de Ilmater (ref-8177)|0/10|1/1|—|
|10 · Cavaleiro do Dragão Púrpura (ref-7867)|0/5|2/1|—|
|10 · Caçador do Sangue Negro (ref-8174)|0/10|1/1|—|
|10 · Caçador do Shaar (ref-7865)|0/10|2/1|—|
|10 · Celebrante de Sharess (ref-8178)|0/10|1/1|—|
|10 · Conjurador de Runas (ref-7868)|0/10|1/1|—|
|10 · Devoto Arcano (ref-7869)|0/5|1/1|—|
|10 · Discípulo Divino (ref-7870)|0/5|1/1|—|
|10 · Donzela da Dor (ref-8179)|0/10|1/1|—|
|10 · Encantatriz (ref-7871)|0/10|1/1|—|
|10 · Guarda Mágico de Lua Argêntea (ref-7873)|0/5|1/1|—|
|10 · Guardião das Tumbas de Evereska (ref-7874)|0/5|2/1|—|
|10 · Hathran (ref-7875)|0/10|1/1|—|
|10 · Ladrão Infiltrador (ref-8168)|0/10|1/1|—|
|10 · Ladrão das Sombras de Amn (ref-7877)|0/5|1/1|—|
|10 · Martelo de Moradin (ref-7878)|0/10|2/1|—|
|10 · Monge da Morte Ampla (ref-7879)|0/10|1/1|—|
|10 · Olho de Hórus-Re (ref-7880)|0/10|1/1|—|
|10 · Senhor da Alvorada de Lathander (ref-7881)|0/10|1/1|—|
|10 · Supra-Harpista (ref-8181)|0/10|1/1|—|
|10 · Yathrinshee (ref-8182)|0/10|1/1|—|
|16 · Beguiler (ref-9874)|20/20|—|—|
|16 · Dragon Shaman (ref-9880)|20/20|—|—|
|16 · Duskblade (ref-9900)|20/20|—|—|
|16 · Knight (ref-9905)|20/20|—|—|

</details>

**Verificação de integridade do ensaio.** Objetos Git da fonte Sites na retomada: árvore do motor 68ce1d13f4bd433ffc09e214aff619b3902aa8d7, árvore de testes 8e0fd27e8977d6838190cca83c3dc410ddd78066. Os testes adicionais de ingresso, aquisição, contrafactuais, carga e XP foram realizados em estados sintéticos ou cópias descartáveis, sem gravar dados na coleção. A matriz de resultados e instruções documenta a reprodução, não substitui os logs integrais de cada execução.

**Custódia final.** Evidência incorporada a este documento, não a uma ficha ou repositório auxiliar. O original é recuperável pela revisão indicada na §32 e toda a cadeia anterior. Mantidos os resultados históricos com seu escopo. Sem correção, mudança de estado oficial, alteração da coleção, publicação, nova versão ou passagem à etapa 4.


## 34. Base de implementação conferida e prevenção de divergências — 26/12/2026

**Escopo autorizado.** Uniformizar o código disponível, corrigir a escolha da fonte e preparar o trabalho futuro. A autorização posterior abrange sincronização e controles de versão, não correções mecânicas, comunicação de dados da ficha ao GitHub, migração, edição de personagem ou implantação. O histórico das §§1–33 deve ser lido no contexto das revisões ali testadas. A §34 substitui apenas o apontamento operacional da fonte e registra prova complementar de I-001.

### 34.1 De onde veio a diferença

O vínculo oficial da campanha na entrada operacional aponta para a mesma URL que a instalação da conta retornou. Não se comprovou um segundo aplicativo de campanha nem a necessidade de reinstalar. O ramo de distribuição estava atrás da publicação. O gerador de campanhas, a designação “Ficha 2.0”, o número de publicação do Sites, a revisão do aplicativo e a revisão de uma ficha individual são identificadores diferentes. A checagem local antiga podia aprovar uma cópia internamente coerente sem provar que ela era a usada em produção.

| Prova | Resultado |
|---|---|
| Gerador antes da conciliação | `b3dee994f6537f37a282f04eb3819757887daa9f`, r89, manifesto com última confirmação v33/r88. A árvore local da r89 coincide com a fonte histórica da v34; não comprova a publicação 44. |
| Produção | Vínculo da campanha, URL da instalação e URL ao vivo do projeto conferidos. Consulta de identidade: modo conta, contrato 1, r99; Sites: v44, tipo publicação, concluída com sucesso. Fonte Sites `6a11c4df2cf11a77a2e5d6bc820f4ad97760ab74`. |
| [Fonte r99 incorporada](https://github.com/renatoemydio/Gerador-de-Campanha/tree/a875bf1fab1ac2849277dbc2aac7c1c2e525fa31/integracoes/ficha-2.0/site) | Commit do Gerador `a875bf1fab1ac2849277dbc2aac7c1c2e525fa31`. Árvore Git compartilhada com a fonte do Sites: `f6797a24e7e7cfefe91194472514fbeb37ceba61`. **1.945 arquivos**, 179 modificados, 37 acrescentados, nenhum excluído em relação aos 1.908. Foram comparados os caminhos e identificadores dos arquivos, não apenas o rodapé. |
| [Controle e distribuição](https://github.com/renatoemydio/Gerador-de-Campanha/commit/ea66fa73522a06647e676f69004dc1e9d9275c23) | `main` lido após a gravação: `ea66fa73522a06647e676f69004dc1e9d9275c23`. Além do Site, só mudaram o manifesto da coleção, verificador, teste, instruções de integração, README e operação GitHub. A referência da fonte é o último commit relativo à subpasta; não exigir que o commit que documenta a fonte se autorreferencie. |
| Impressão da aplicação | `5f35dac1ed60aa642b0a0e3f3f85efa363ce838f76ce66993103fb2df676cbce` — recompilação com Node 24 e resposta de `identificar_instalacao_ficha` coincidentes. Fonte distribuível: `c8d9ec96638300c46f60744e31e40a8fadb09065791a1fb7974688d41246ea54`. A árvore Git completa também cobre arquivos fora da compilação. |
| Continuidade da §33 | Mesmas árvores de motor e testes da evidência anterior. Sem transpor os 34/34 da revisão 89. Confirmada correspondência de fonte, implantação e assinatura; não se conclui aprovação mecânica, ausência de cache em cada navegador ou equivalência entre bases de dados. |

**I-001:** a divergência histórica está explicada e a base ativa reconciliada neste marco. A integração se faz na única origem da Ficha 2.0 e na instalação já vinculada. O envio de arquivos ao GitHub não aciona publicação nesta integração. A campanha guarda este registro, não uma segunda cópia do motor nem o estado do personagem. Não se usou a ficha oficial para testar.

### 34.2 Regra de retomada e evidências adicionais

1. Ler o `main` atual de [renatoemydio/Gerador-de-Campanha](https://github.com/renatoemydio/Gerador-de-Campanha), [manifesto](https://github.com/renatoemydio/Gerador-de-Campanha/blob/main/integracoes/ficha-2.0/BASE-COLECAO.json) e [procedimento de conferência](https://github.com/renatoemydio/Gerador-de-Campanha/blob/main/documentacao/Integracao-Ficha-2.0.md#fonte-oficial-para-auditoria-e-manutenção). Recuperar a instalação pela entrada operacional vigente, **não** pela exportação histórica ou pelo nome do jogador. Confirmar publicação ativa, origem e assinatura a cada retomada. Os números acima são ponto de comparação, não uma ordem de voltar à r99 se houver versão posterior.
2. Em checkout limpo, com histórico, verificar a aplicação de origem por `python3 ferramentas/gerador_campanhas/gerar_ficha.py --verificar-publicacao` com JSON das consultas recentes por entrada padrão, conforme o procedimento acima. O validador compara dados fornecidos, árvore Git e recompilação; não consulta serviços por conta própria nem detecta recibo antigo repetido sem nova leitura. Não existe monitoramento em segundo plano. `--verificar-base` é só local. Na falta de consulta, divergência de versão ou mudança concorrente, parar e conciliar antes de eleger a base. Não rebaixar a instalação.
3. **Provas após gravação:** nova leitura do ramo, conferência da árvore inteira, dos arquivos de controle e dos objetos de commit. Em ambiente de teste com as árvores Git conferidas, `--verificar-publicacao` retornou r99/v44 para o mesmo HEAD. Oito controles negativos interromperam a seleção: HEAD incorreto, r89, assinatura diferente, implantação falha, v33, outro projeto, outro commit Sites e uma alteração local. As chaves de atualização guardam impressões de integridade de fontes conhecidas, não cópias históricas instaláveis. Duas simulações locais de preparação (89→99 e 98→99) preservaram configuração e vínculos de armazenamento; não houve instalação, cópia de banco ou teste de migração real.
4. **Controle de isolamento ainda reprovado.** `python3 ferramentas/gerador_campanhas/testes/test_colecao_ficha.py -v`: 5 de 6 passaram, inclusive a nova prova de versões. O teste `Distribution.test_other_accounts`, já existente e mantido sem relaxamento, falhou: a fonte r99 contém o UUID da campanha associado à RC-002 em `dist/motor/progressao.py` e `dist/progressao.js`, também citado em `tests/progressao.py`. Nas revisões 89–98 examinadas esse identificador em `dist` aparecia na configuração da origem, não nesses módulos. Não se encontrou por esse controle uma ficha de personagem exportada. Não confundir adequação à conta em uso com aprovação para distribuir a terceiros. Testes do empacotador são distintos dos 38 scripts da §33.2.
5. **Retenção:** uma árvore ativa. Até duas cópias históricas deliberadas de restauração do site, compactadas, com rotação e sem replicação por ajuste. No escopo das árvores `main` verificadas não foi necessário criar nem excluir pacotes históricos do Site. Commits, manifestos de integridade e versões internas do provedor não são pastas de distribuição. Nada de reescrever a história, eliminar provas ou escolher uma revisão de recuperação como candidata por padrão.

### 34.3 Roteiro para a implementação posterior — não executado

| Frente | Evidência de entrada e condição para aprovação |
|---|---|
| Identidade e isolamento | Partir do marco reconferido; manter projeto, coleção, campanha e fichas existentes. Isolar a política RC-002 da mesa sem propagar a exceção a outras contas. Contraprova: teto comum e exceção autorizada, mesmo código; o teste de isolamento deve passar sem suprimir o controle. |
| Classes, perícias, magias e talentos | Tratar M-023 e os casos §§32.2–33.5 antes de migrar registros. Verificar tipos, requisitos, bônus, avanço ligado à classe, círculos, usos e efeitos. Cobrir todos os itens da matriz §7 e os complementos até M-023, individualmente, sem presumir equivalência entre regra catalogada e efeito executado. |
| Progressão, combate, equipamentos e Bloco 1 | Vincular achados A e M, inclusive os controles já favoráveis e M-022 resolvido, à revisão de ensaio. Preservar a geometria aprovada na §2, mãos, crítico, bônus, cargas e recursos. Tratar diferenças de exportação como investigação, não como licença de edição da ficha. |
| Decisões e alertas | §§15, 19, 29 e 30 prevalecem. Alternativa A: aquisição extraordinária independente, sem motivo obrigatório nem consumo de escolha ordinária, permitir aquisição **e efeitos** com advertência vermelha consultável. Distinguir pré-requisito de integridade técnica; não criar efeitos sem fundamento, corrigir histórico, impor uma decisão narrativa ou extrapolar regra local. |
| Verificação final por mudança | Para cada item: ID, fonte e decisão aplicável, caso mínimo, esperado, obtido antes/depois, controle negativo, impacto e revisão. Usar cópias descartáveis e testar exportação/reimportação, interface, integridade e regressão. Distinguir as cinco falhas históricas do impedimento de navegador. Antes de qualquer entrega autorizada, repetir prova de origem e de produção na candidata correta e conferir ausência de perda de dados. |

**Ponto de parada:** pronta a base para trabalhar, não homologado o produto. A §33.7 permanece válida quanto à conferência individual, às 39 tabelas e à fonte normativa não disponível. O verificador visual continua pendente: existe um lançador `chromium`, mas não o binário esperado; a tentativa de provisionamento isolado do Playwright retornou HTTP 403. Executar o teste original em ambiente com Chromium disponível e no PATH, sem modificar suas asserções. Mantidas a etapa 1 aberta nos limites já indicados e as deliberações das etapas 2 e 3. Sem etapa 4, publicação, mudança no personagem, gravação de dados da ficha no GitHub ou ativação de nova instância.

## 35. Pendências da etapa 1 e decisão sobre XP — 26/12/2026

**Escopo.** A §35 prevalece sobre a orientação de implantação de RC-002 nas §§33.5, 33.6 e 34.2–3. A ordem posterior do jogador autorizou mudar apenas a entrada de experiência. Nenhuma outra correção da auditoria, avanço geral da etapa 4, publicação, migração, retroação de créditos ou alteração de personagem. Esta seção não declara encerrada a etapa 1.

### 35.1 O que ainda exige auditoria

Não refazer a varredura dos 177 IDs de classe, os 1.884 pares classe–nível ou as duas passagens pelas 579 entradas de talentos sem uma mudança pertinente. A prova numérica de §33 não substitui a prova do efeito em jogo. Usar as duas filas abaixo; a divisão diz respeito ao trabalho, não à qualidade do parecer.

| Frente | Chat instantâneo: verificações com resposta objetiva | Raciocínio maior: conferência e parecer |
|---|---|---|
| Classes e suplementos | Abrir as imagens das 39 tabelas incompletas. Marcar página, linha e coluna das 355 posições sem leitura inequívoca, com prioridade para Faerûn. Separar lacuna de extração de divergência confirmada. | Resolver sequência ambígua e exceções. Comparar dado de vida, perícias, requisitos, poderes, conjuração, progressão vinculada e combinações de classes básicas e de prestígio, por ID e nível. |
| Talentos | Rastrear as 70 entradas sem confirmação na janela curta, mantendo traduções, modelos e homônimos separados. Reproduzir os contraexemplos da §33.7, marcando a escolha antes e depois, a advertência e o resultado. | Decidir por situação se um requisito é impedimento técnico, advertência ou escolha. Conferir as 9 cláusulas manuais e os efeitos condicionais, não só a variação de números. Na alternativa A, aquisição extraordinária **e efeitos** com advertência vermelha consultável, sem exigir motivo ou consumir uma vaga normal. |
| Progressão, magia e interações | Reproduzir limites 20/21, saldos, círculos, custos de espaços, tempos e controles negativos já especificados; registrar fonte e saída exatas de cada novo caso. | Aplicar as regras de avanço épico, metamágica e suas exceções, combinações de classe, talentos, itens e canais; conferir a repercussão das falhas de ingresso (M-023) e avanço. Crédito de XP não é implementação de níveis épicos. |
| Falhas e homologação | Distinguir os dois controles históricos de contagem, o preço do bordão, o peso do cinto e a auditoria de pesos conforme §33.2. Repetir apenas os casos afetados pela mudança respectiva e a verificação visual quando houver navegador. | Decidir o que é erro de regra, cadastro incompleto ou teste defasado. Validar bloqueios versus avisos, acúmulo, reconstrução, importação e preservação do histórico nas combinações relevantes. |

**Recursos faltantes, não problemas de raciocínio.** Para a comprovação de Armamento Somático falta o exemplar autorizado de *Complete Mage* (p. 47) ou as páginas pertinentes com contexto. A referência do cadastro não é prova da regra. Para `tipografia_inventario`, um ambiente com o executável Chromium acessível deve rodar as mesmas asserções. Não confundir com as cinco falhas Python reproduzidas. Não marcar como corrigido um achado só por ter encerrado seu diagnóstico.

### 35.2 XP: o que pertence à ficha e o que não pertence

A narração determina a concessão antes do registro. **A ficha registra o valor final informado.** Não selecionar regra por identidade da campanha. Não limitar o crédito por sessão, aventura, nível atual, níveis pendentes ou combinação de classes. Não exigir fracionamento, sessão, comentário, autorização especial de XP ou que o jogador escolha níveis para poder lançar mais. Vínculo de acesso à ficha e controle de duplicidade são questões diferentes da pontuação.

A ficha registra o novo saldo e aponta as opções de progressão. O jogador continua decidindo cada escolha. Não expandir o suporte para o 21º nível por inferência, não rever XP histórico, não editar o saldo oficial. O formulário distingue crédito de ajuste; o segundo permite descontar. Inteiros exatos (até 2⁵³−1), saldo não negativo, conferência do saldo e integridade do histórico são proteções de dados, não limites de prêmio. Se preenchida, a referência de sessão fica como metadado. Nenhuma instrução à narração foi incorporada na ficha. Ver [deliberação e alcance atual](../governanca/atos/rc-002-experiencia-integral.md).

### 35.3 Origem, contraprova e controles

- **Produção reconferida sem dados de personagem:** instalação r99 / publicação 44, árvore `f6797a24e7e7cfefe91194472514fbeb37ceba61` idêntica à da [fonte r99](https://github.com/renatoemydio/Gerador-de-Campanha/tree/ea66fa73522a06647e676f69004dc1e9d9275c23/integracoes/ficha-2.0/site) no ramo `main` do Gerador em `ea66fa73522a06647e676f69004dc1e9d9275c23`. A exceção por campanha e o teto geral descritos na §33.5 continuam nessa publicação. Uma recompensa integral autorizada na mesa não tornava neutro o programa.
- **[Candidata de XP](https://github.com/renatoemydio/Gerador-de-Campanha/tree/c4ae1dc9de2f6f6f200ff62f04d4a14c15413a3c/integracoes/ficha-2.0/site)**: ramo de trabalho `ajuste/ficha-xp-integral-r100`, fonte `b2caf7a165ebf258842462b1b9ba12a96ce15062`, manifesto e controles `c4ae1dc9de2f6f6f200ff62f04d4a14c15413a3c`; árvore da ficha `df99c7e816b93f3ee330be393f7dd5c612cfc85b`. Revisão interna 100, assinatura compilada `5b28813aee9c198c637fb472e5bb01f0dfef669285ba68916d280e7c0bfca6f5`. Os dois repositórios não hospedam duas fichas concorrentes. Nenhum envio ao Sites. O manifesto no ramo aponta a candidata; a última publicação confirmada permanece v44/r99. A referência para o usuário continua sendo a instalação publicada, não o número maior.
- **Comparação controlada:** mesma entrada e mesmo personagem sintético (mago de nível 1, sem vínculo especial), com prévia, aplicação e leitura do histórico. A origem veio da árvore confirmada da publicação, não de um ZIP antigo. Ensaios fora da instalação, sem dados do personagem oficial.

| XP concedido | r99 comum: crédito | r100 candidata: crédito | Níveis disponíveis na candidata | Nível gravado em ambas |
|---:|---:|---:|---:|---:|
| 2.999 | 2.999 | 2.999 | 1 | 1 |
| 3.000 | 2.999 | 3.000 | 2 | 1 |
| 14.027 | 2.999 | 14.027 | 4 | 1 |
| 210.000 | 2.999 | 210.000 | 19 | 1 |

**Regressão sobre a candidata.** Os controles novos de crédito comum e multiclasse falharam contra o motor r99 e passaram contra a r100. Compilação em Node 24, sintaxe dos dois arquivos JavaScript e paridade das três rotinas Python e dois arquivos JS no pacote confirmadas. Ensaios concluídos com código 0:

| Ensaio | Evidência e alcance |
|---|---|
| `tests/progressao.py`, `tests/livros_basicos.py` | Sem campanha, campanha diferente, parâmetros antigos e multiclasse; dois lançamentos de 2.000.000 e 1 XP na mesma sessão, mais um crédito sem sessão; correção, anulação, valor maior que um bilhão, via antiga, histórico com corte anterior preservado. Controle negativo de saldo concorrente, fração e saldo negativo. |
| `tests/operacao_campanha.py`, `tests/reconstrucao.py` | Consulta, confirmação, reabertura dos 14.027 XP sem sessão, sem mudança de nível; reconstruções, escolhas e saldos anteriores. |
| `tests/xp_integral.mjs`, `tests/acervo_r89.mjs` | Formulário real com controles simulados: sessão e comentário opcionais, conferência antes da mutação, edição e ausência de parâmetro de campanha no comando. Identidade da compilação e ensaio de catálogo. Não é homologação visual. |
| Verificações do Gerador | Sincronização e integridade local da base, seis testes da coleção aprovados, inclusive isolamento entre contas sem retirar as verificações dos identificadores. Teste de compatibilidade de atualização com a fonte r99 preservou as configurações da instalação na cópia descartável. O comprovante r99 foi recusado como prova de publicação da r100, como exigido. |

**Antes de qualquer entrega pública autorizada:** reler a identidade e a implantação, conferir a origem outra vez, incluir apenas a mudança revisada na fonte correta e executar ensaio completo do fluxo em navegador e exportação/reimportação em cópia. Não promover, publicar, editar a ficha, abrir nova conta ou duplicar a coleção por este registro. Manter as demais decisões das etapas 2 e 3, inclusive a alternativa A.


## 36. Retomada da homologação técnica r100 — 26/12/2026

**Estado: bloqueada por ambiente; homologação não concedida.** Ordem expressa do jogador: executar os 12 controles técnicos de XP, sem publicar, sem alterar Aelar ou outras frentes da auditoria. Identidade da campanha conferida na entrada operacional. HEAD documental inicial `036ea4f0056b36d6323ae42d34e1c8ae5703c9c7`; Gerador main `ea66fa73522a06647e676f69004dc1e9d9275c23`; candidata `c4ae1dc9de2f6f6f200ff62f04d4a14c15413a3c`. Comparação GitHub efetiva: base ancestral, 2 commits à frente, 0 atrás, 14 arquivos alterados (13 modificados, 1 acrescentado). Manifesto candidato recuperado: revisão 100, mesma identidade de projeto e URL, última publicação registrada 44/r99; não houve nova consulta independente à instalação publicada. A assinatura candidata é a declarada no manifesto, não uma recompilação desta rodada.

**Impedimento reproduzido:** `git ls-remote https://github.com/renatoemydio/Gerador-de-Campanha.git refs/heads/ajuste/ficha-xp-integral-r100` retornou `Could not resolve host: github.com`. Conector de leitura funciona, mas não entrega checkout integral executável; consulta de Actions do ramo retornou zero execuções. Ambiente local: Node 22.16.0, npm, Chromium 144.0.7559.96, binário `/usr/lib/chromium/chromium` presente e Playwright importável. O teste original `tests/tipografia_inventario.py` foi recuperado, mas não executado com a distribuição candidata. Não confundir disponibilidade do binário com aprovação visual.

**Matriz da ordem:** 1 compilação pendente; 2 identidade documental e ancestralidade verificadas, distribuição compilada e publicação ativa pendentes; 3–8 XP, histórico e exportação/reimportação pendentes de execução nova; 9 fluxo real de navegador pendente; 10 tipografia pendente; 11 atualização r99→r100 pendente de nova prova; 12 isolamento pendente de nova prova. Resultados anteriores da §35 permanecem válidos somente em seu escopo. Nenhum teste funcional novo declarado aprovado. Nenhuma correção de código, publicação, alteração de ficha, instalação ou arquivo temporário de projeto criado nesta rodada.

**Retomada:** obter checkout integral autenticado da candidata e base, confirmar HEAD e instalação ativa sem dados de personagem, compilar e executar os 12 controles em estados sintéticos, preservar asserções originais, corrigir somente defeitos autorizados e registrar evidências e releitura. Não executar prompt subsequente dependente de homologação enquanto houver bloqueio.

## 37. Homologação técnica da candidata r100 — 27/12/2026

**Parecer: aprovada a mudança de XP da §35 na candidata, sem publicação.** O impedimento de obtenção da fonte da §36 foi superado. Os 12 controles foram exercitados. A prova de tipografia passou em Chrome real por execução alternativa (§37.3); o processo Python original não conseguiu lançar o Chromium local. Não confundir aprovação funcional com êxito desse comando, homologação geral da etapa 1 ou implantação.

### 37.1 Revisões e método

Ordem expressa do jogador: concluir a homologação e registrar a prova neste arquivo. Retomada de `6fab153281a7aea56e3bf3bd9091872770d60411`; blob anterior `aa5290daa35ef2dd63cc9bc614ed58a74ed4ea4d` idêntico no corte documental `ff683b7d7e0675ef81da100a68b266017a5b70a0`, posterior ao checkpoint. Identidade conferida pela entrada operacional, configuração, instruções, procedimentos, vinculação e fontes, manifesto, retomada e [RC-002](../governanca/atos/rc-002-experiencia-integral.md). A §35.2 prevalece sobre o procedimento histórico. A mesa determina o valor; a ficha registra o crédito sem decidir a progressão.

- **Origem em uso:** `renatoemydio/Gerador-de-Campanha`, main `ea66fa73522a06647e676f69004dc1e9d9275c23`; última mudança da subpasta em `a875bf1fab1ac2849277dbc2aac7c1c2e525fa31`. Identificação da instalação sem consulta a personagem, URL do vínculo e Sites coincidentes. Versão 44 publicada com sucesso, r99, fonte Sites `6a11c4df2cf11a77a2e5d6bc820f4ad97760ab74`, árvore `f6797a24e7e7cfefe91194472514fbeb37ceba61`, SHA-256 da aplicação `5f35dac1ed60aa642b0a0e3f3f85efa363ce838f76ce66993103fb2df676cbce`. A releitura ao encerrar não indicou publicação posterior.
- **Candidata:** [ajuste/ficha-xp-integral-r100](https://github.com/renatoemydio/Gerador-de-Campanha/tree/c4ae1dc9de2f6f6f200ff62f04d4a14c15413a3c/integracoes/ficha-2.0/site) em `c4ae1dc9de2f6f6f200ff62f04d4a14c15413a3c`; fonte `b2caf7a165ebf258842462b1b9ba12a96ce15062`, árvore da ficha `df99c7e816b93f3ee330be393f7dd5c612cfc85b`. Comparação com main: 2 commits à frente, 0 atrás, 14 arquivos de diferença; 11 na árvore da ficha, dos quais 6 em dist. Nenhum ramo do Gerador foi alterado.
- **Recuperação verificável:** sem depender do clone direto de github.com, obteve-se a fonte da versão 44 via Git do Sites, em leitura, com o certificado do ambiente. Com os objetos do conector GitHub, reconstruíram-se os cortes Git das duas revisões: árvores recursivas não truncadas, commits e pais conferidos, arquivos alterados verificados pelo identificador de blob. A árvore integral da ficha na origem coincide com a de main; a da cópia candidata, depois de incorporar os arquivos do ramo, coincide com a subárvore de seu HEAD e com a do commit de fonte. São 1.945 e 1.946 arquivos da ficha, respectivamente. Materialização seletiva fora da aplicação; não é um clone integral de todo o Gerador.
- **Reprodução:** Node 24.24.0, Python 3.12.16. Em `integracoes/ficha-2.0/site`, `npm run build`; verificação de sintaxe de ficha.js e progressao.js; comparação dos três módulos Python e dos dois JS alterados com a saída. Ensaios independentes, extração de regras.zip, módulos da mesma distribuição e diretórios temporários separados. Em `ferramentas/gerador_campanhas/gerar_ficha.py`, `--verificar-base` nas duas revisões e `--verificar-publicacao` com recibo renovado, main e árvore de origem conferidos. Resultado positivo para a r99; a recusa da r100 como produção é o controle negativo esperado.

### 37.2 Resultado por controle

| Nº | Controle | Evidência desta execução |
|---:|---|---|
| 1 | Compilação | Código 0. Identidades: 3.290 entradas, 2.014 referências e 1.285 suplementos integrados. Sem diferença de fonte após compilar. |
| 2 | Identidade e distribuição | Perfil de conta, contrato 1, projeto, vínculo e publicação conferidos. r100 compilada com SHA-256 `5b28813aee9c198c637fb472e5bb01f0dfef669285ba68916d280e7c0bfca6f5`, igual ao manifesto. Assinatura portátil `ee3ab5531a15b96b1e93fcad2efbc9993ad7a123ec277e4f056eb6f6f8d4946e`. A candidata não é a base ativa. |
| 3 | Com e sem sessão | Prévia, gravação e reabertura; 14.027 XP sem sessão nem comentário, nível 1, quatro avanços disponíveis. Sem campanha, com metadados antigos e com outra campanha, crédito igual. |
| 4 | Repetição | Na interface, dois créditos iguais de 210.000 na sessão 7: dois registros distintos e subtotal 420.000. No motor, 2.000.000 + 1 na mesma sessão, depois 1.000.000.001 sem sessão: 1.002.000.002. Mantida a proteção contra gravação com saldo desatualizado. |
| 5 | Muitos níveis | 999 / 1.000 / 2.999 / 3.000 / 210.000 e valores superiores, sem cortes. Saldo de 2.000.000 permite escolher os avanços até 20, sem evolução automática nem perda do excedente. Recusado o avanço ao nível 21. |
| 6 | XP no nível 20 | Guerreiro 20 e guerreiro 17/ladino 2/mago 1: 190.000 + 240.123 + 240.123 = **670.246**, sem alterar o nível ou impor novo avanço. Não se implementaram regras épicas. |
| 7 | Multiclasse | Guerreiro 6/ladino 4/mago 1: crédito de 1.000 nos quatro cruzamentos de recompensa/ajuste com e sem sinalizador antigo de penalidade. Desconto e excedente iguais a zero. |
| 8 | Edição e histórico | No Chrome, saldo 434.027 → 434.028 → 224.027 → 434.027 ao corrigir o último crédito para 210.001, depois 0 e novamente 210.000. Três versões anteriores preservadas. Motor recusou revisão obsoleta, fração, saldo negativo e excesso de precisão; aceitou 2⁵³−1 a partir de zero, recusou mais um ponto sem mutação. |
| 9 | Exportação e reimportação | Baixar cópia → Importar cópia → reabrir → nova exportação na prévia. Mesmos 22.723 bytes, SHA-256 `79d1f281516fb7c7820f43e8aea5036cbd89709f775ffe58252b7ab8ef47c52d`. Conferidos o resumo, o conteúdo comprimido, o histórico e as versões no motor. Nível 1 e 434.027 XP. |
| 10 | Navegador e tipografia | Chrome real em prévia local, conta de ensaio: criação sintética pelo formulário, progressão, prévia antes de gravar, confirmação, sessão opcional, repetição, consulta, edição, anulação, retorno, histórico e cópia. Primeira prévia: 14.027 XP e nível alcançável 5. Ao final: níveis disponíveis até 20, nível efetivo 1. Tipografia detalhada abaixo. |
| 11 | Atualização 99 → 100 | Preparação local descartável com `--atualizar-conta`, sem implantar. Origem portátil r99 `418005fdcf5a2d632a4f35984ab457c7ce0de4a8fc9c577832121246efe94331` reconhecida. Configuração igual exceto revisão; identidade, preferências, vínculos e arquivo de hospedagem preservados. Contraprova real dos motores: em ensaio sem exceção, 14.027 na r99 geraram 2.999 e 11.028 de excedente. A r100 abriu esse estado sem reescrever o passado; os mesmos 14.027 na mesma sessão entraram por inteiro, resultando em 17.026. Não houve migração de banco real. |
| 12 | Isolamento | Seis testes da coleção aprovados, inclusive o controle de outras contas antes reprovado na r99. Simulação no worker com duas campanhas e duas contas: transferência controlada da cópia de 434.027 XP, tentativa de escrita sem autorização recusada; o titular lançou mais 300.001 no destino (734.028). Estado de origem permaneceu idêntico. Ensaios locais de autoria, conflitos, repetição e revogação; nenhuma conta ou instalação real criada. |

**Processos que retornaram 0:** `node tests/{xp_integral,acervo_r89,web,registro-ficha,campanha-backend,colecao-campanhas}.mjs` (um processo por arquivo); `python3 tests/operacao_campanha.py` e `python3 tests/{progressao,livros_basicos,reconstrucao}.py DIR` em processos distintos, além de `python3 ferramentas/gerador_campanhas/testes/test_colecao_ficha.py -v` (6/6) na raiz do Gerador. O ensaio JS de formulário com controles simulados não foi contado como navegador. Nos ensaios adicionais, corrigiram-se a importação de bibliotecas do roteiro temporário e o resumo sintético, que inicialmente não correspondia ao nome exportado; as asserções do produto permaneceram intactas.

### 37.3 Tipografia do inventário — evidência e limite

O original `tests/tipografia_inventario.py` (blob `58872d2de7f6be4153f799f873c5838057e4ed8d`) foi executado, mas saiu com 1 antes da medição: lançador sem executável em /usr/lib/chromium/chromium (127). O provisionamento oficial do Playwright recebeu HTTP 403. **Não é uma falha CSS nem um código 0 do roteiro original.**

Na alternativa, usou-se Chrome gerenciado com Playwright, o HTML de ensaio extraído do script, as sete folhas CSS da compilação conferidas com os originais, a configuração e a leitura de estilos do teste. Dois quadros de 1.440×880 e 390×880, cada qual com monospace/700/italic e serif/400/normal. Exportaram-se as leituras de estilo computado e aplicaram-se as duas asserções Python originais, sem edição, sobre os três elementos em cada caso. **4/4 passaram**: nota, cargas e etiquetas coincidiram em família, peso, estilo, tamanho, cor e altura de linha. Tamanho/altura: 14,56/19,656 px e 16,64/22,464 px, respectivamente. SHA-256 das leituras JSON: `cf49bcf21d2ee14d99b45c899a5edef7cae5d4e3f679d66d8accf2deb4791299`. A adaptação é do modo de execução, não da ficha. Não se usou uma simulação do DOM para a medição. Se exigido o comando Python de ponta a ponta, ainda é preciso um executável local compatível no PATH.

### 37.4 Decisão e continuidade

**Homologação funcional de XP concedida à revisão exata acima.** Nenhum defeito de XP reproduzido, nenhuma correção de código necessária. A prova de tipografia do inventário é favorável com a ressalva de execução da §37.3. O próximo prompt de trabalho que requer a validação do XP pode ser executado. Esta conclusão não encerra a etapa 1 da auditoria nem as demais pendências das §§33–35. Não atesta que o comando Python de tipografia saiu com zero.

Nenhuma autorização de implantação decorre deste registro. Sem publicação, segunda instalação, mudança de vínculo, alteração da ficha oficial ou retroação de XP. A produção continua em r99. Se houver autorização posterior de entrega, reconferir produção, main, ramo, fonte e distribuição antes de qualquer atualização. Preservar alterações supervenientes e não tratar a candidata como publicada.

**Controle documental:** causa `homologacao-xp-r100-c4ae1dc9de2f`. O preparador de documentos operacionais no corte acima recusou o diretório técnico `ficha/` como proprietário não incluído em sua lista. Não se alterou o instrumento nem se deslocou o documento. Registro técnico no arquivo de auditoria já existente, autorizado diretamente, com comparação do original, revisão-pai, alteração unitária e releitura pelo conector. Sem efeito mecânico, recibo de jogo ou mudança de governança.

## 38. Conferência documental complementar — 27/12/2026, recuperação do GitHub e leitura visual das tabelas

**Escopo e causa:** pedido expresso de complementar a etapa 1, preservando as comparações de §33.3 e o histórico de §§33–37. Atividade **somente documental**, sem alteração do motor, publicação, campanha ou ficha. Esta seção foi integrada ao proprietário documental preexistente. São conservados os 177 IDs de §33.8, incluindo 31 classes básicas/PdM e 146 de prestígio; 1.884 pares classe–nível previamente calculados, 5.652 resistências e as 579 entradas de talentos anteriormente percorridas. Repetir esses testes não era necessário para localizar lacunas de leitura.

### 38.1 Identidade da base e limites de autorização

GitHub autenticado em `renatoemydio`; repositório documental `renatoemydio/O-Trono-das-Cinco-Chamas`, ramo `main`, e código em `renatoemydio/Gerador-de-Campanha`, `main`, HEAD observado `ea66fa73522a06647e676f69004dc1e9d9275c23`. Manifesto `integracoes/ficha-2.0/BASE-COLECAO.json`: versão 44, revisão 99, projeto `appgprj_6b12f3b1c5b081919b2becf8804d763f`, impressão digital `5f35dac1ed60aa642b0a0e3f3f85efa363ce838f76ce66993103fb2df676cbce`. Uma **leitura nova de `identificar_instalacao_ficha`** devolveu a mesma instalação, URL, revisão 99 e impressão digital. A conferência completa da implantação via Sites, navegador e `--verificar-publicacao`, que depende de recibos de produção novos, não foi executada nesta conferência: **identidade do código de origem corroborada, não transformar isso em homologação independente de publicação**. A candidata r100 da §37 permanece distinta, não publicada.

No acervo de código vigente, os proprietários documentais dos perfis consultados são `classes_basicas.json` (13 entradas), `complementos.json` (18 básicas e 130 prestígios) e `prestigio.json` (16 prestígios); juntos, 177 identidades. Na extração de fichas/fontes, os nomes são associados exclusivamente ao ID — homônimos e variantes de tradução não se fundem.

### 38.2 Censo das pendências originais e localização das páginas

Da matriz original de §33.8 foram reconstruídas as **39 tabelas incompletas**: 405 níveis naquelas tabelas, 50 correspondências textuais históricas e **355 posições sem sequência inequívoca** na janela original. Distribuição: Guerreiro 3; Mestre 5; Arcano 1; Aventureiro 1; Divino 4; Jogador para Faerûn 25. As 25 de Faerûn envolvem **205 posições originais pendentes**, não 205 defeitos mecânicos.

A coluna `reconhecidas/níveis` a seguir é do leitor textual anterior, **não da inspeção visual atual**. A coluna `PDF` é o número físico da página do exemplar carregado, **não necessariamente o número impresso nem a página genérica registrada no catálogo**. Foram abertas e renderizadas as páginas originais indicadas; cada uma contém a respectiva tabela. A sequência foi cotejada visualmente contra o perfil do código para BBA, Fortitude, Reflexos e Vontade, distinguindo a primeira parcela de ataques iterativos. As tabelas contêm todos os níveis de cada classe. O exame dessas quatro colunas mostrou correspondência com os perfis de cálculo cadastrados nas 39 tabelas **no escopo aritmético dessas colunas**; isso não homologa poderes, DV, requisitos, perícias, conjugação, bônus condicionais, exceções nem efeitos.

| Livro | Classe (ID) | PDF físico / tabela | Texto anterior | Perfil no código (BBA; boas resistências) | Situação atual das quatro colunas |
|---|---|---|---:|---|---|
| Livro Completo do Guerreiro | Batedor Halfling (`ref-62`) | 25 | 0/10 | bom; R | Correspondência visual, níveis 1–10 |
| Livro Completo do Guerreiro | Mestre Bêbado (`ref-288`) | 79 | 2/10 | medio; F+R | Correspondência visual, níveis 1–10 |
| Livro Completo do Guerreiro | Trovador da Espada (`ref-348`) | 95 | 2/10 | bom; R+V | Correspondência visual, níveis 1–10 |
| Livro do Mestre 3.5 | Adepto (`ref-2383`) | 111 | 2/20 | ruim; V | Correspondência visual, níveis 1–20 |
| Livro do Mestre 3.5 | Aristocrata (`ref-2387`) | 112 | 0/20 | medio; V | Correspondência visual, níveis 1–20 |
| Livro do Mestre 3.5 | Combatente (`combatente`) | 113 | 15/20 | bom; F | Correspondência visual, níveis 1–20 |
| Livro do Mestre 3.5 | Discípulo do Dragão (`dragon-disciple`) | 192 | 4/10 | medio; F+V | Correspondência visual, níveis 1–10 |
| Livro do Mestre 3.5 | Plebeu (`ref-2393`) | 113 | 0/20 | ruim; nenhuma | Correspondência visual, níveis 1–20 |
| Livro Completo do Arcano | Mago Selvagem (`ref-5031`) | 53 | 1/10 | ruim; R | Correspondência visual, níveis 1–10 |
| Livro Completo do Aventureiro | Ladrão Arcano (`ref-5488`) | 18 | 0/20 | medio; V | Correspondência visual, níveis 1–20 |
| Livro Completo do Divino | Contemplativo (`ref-6056`) | 25 | 2/10 | ruim; V | Correspondência visual, níveis 1–10 |
| Livro Completo do Divino | Oráculo Divino (`ref-6172`) | 59 | 4/10 | ruim; V | Correspondência visual, níveis 1–10 |
| Livro Completo do Divino | Punho Sagrado (`ref-6201`) | 65 | 9/10 | bom; F+R | Correspondência visual, níveis 1–10 |
| Livro Completo do Divino | Xamã Espiritual (`ref-6036`) | 19 | 9/20 | medio; F+V | Correspondência visual, níveis 1–20 |
| Livro do Jogador para Faerûn | Adepto das Sombras (`ref-7861`) | 49 | 0/10 | ruim; V | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Agente Divino (`ref-7863`) | 51 | 0/5 | medio; R+V | Correspondência visual, níveis 1–5 |
| Livro do Jogador para Faerûn | Agente Harpista (`ref-7864`) | 52 | 0/5 | medio; V | Correspondência visual, níveis 1–5 |
| Livro do Jogador para Faerûn | Campeão Divino (`ref-7866`) | 54 | 0/5 | bom; F | Correspondência visual, níveis 1–5 |
| Livro do Jogador para Faerûn | Campeão Martirizado de Ilmater (`ref-8177`) | 181 | 0/10 | medio; R | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Cavaleiro do Dragão Púrpura (`ref-7867`) | 57 | 0/5 | bom; F | Correspondência visual, níveis 1–5 |
| Livro do Jogador para Faerûn | Caçador do Sangue Negro (`ref-8174`) | 179 | 0/10 | medio; F+R | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Caçador do Shaar (`ref-7865`) | 53 | 0/10 | bom; F+R | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Celebrante de Sharess (`ref-8178`) | 183 | 0/10 | ruim; V | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Conjurador de Runas (`ref-7868`) | 58 | 0/10 | medio; F+V | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Devoto Arcano (`ref-7869`) | 59 | 0/5 | ruim; V | Correspondência visual, níveis 1–5 |
| Livro do Jogador para Faerûn | Discípulo Divino (`ref-7870`) | 60 | 0/5 | medio; F+V | Correspondência visual, níveis 1–5 |
| Livro do Jogador para Faerûn | Donzela da Dor (`ref-8179`) | 185 | 0/10 | medio; R | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Encantatriz (`ref-7871`) | 63 | 0/10 | ruim; V | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Guarda Mágico de Lua Argêntea (`ref-7873`) | 66 | 0/5 | ruim; V | Correspondência visual, níveis 1–5 |
| Livro do Jogador para Faerûn | Guardião das Tumbas de Evereska (`ref-7874`) | 68 | 0/5 | medio; R+V | Correspondência visual, níveis 1–5 |
| Livro do Jogador para Faerûn | Hathran (`ref-7875`) | 70 | 0/10 | medio; F+V | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Ladrão Infiltrador (`ref-8168`) | 176 | 0/10 | ruim; V | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Ladrão das Sombras de Amn (`ref-7877`) | 72 | 0/5 | medio; R | Correspondência visual, níveis 1–5 |
| Livro do Jogador para Faerûn | Martelo de Moradin (`ref-7878`) | 74 | 0/10 | bom; F+V | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Monge da Morte Ampla (`ref-7879`) | 75 | 0/10 | medio; R+V | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Olho de Hórus-Re (`ref-7880`) | 77 | 0/10 | medio; V | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Senhor da Alvorada de Lathander (`ref-7881`) | 79 | 0/10 | medio; F+V | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Supra-Harpista (`ref-8181`) | 188 | 0/10 | medio; R | Correspondência visual, níveis 1–10 |
| Livro do Jogador para Faerûn | Yathrinshee (`ref-8182`) | 190 | 0/10 | ruim; V | Correspondência visual, níveis 1–10 |

**Registro de proveniência:** as referências físicas por tabela, inclusive o deslocamento impresso↔PDF (por exemplo, Livro do Mestre, tabela do Discípulo do Dragão, fólio 188 no PDF físico 192), decorrem da leitura das páginas renderizadas dos exemplares anexados ao Projeto. No Guerreiro, Trovador da Espada aparece no PDF 95, apesar do apontamento de origem próximo a 94; no Aventureiro, Ladrão Arcano no PDF 18, embora seu perfil aponte para a descrição iniciada no PDF 13. Esta divergência é **de localização e extração**, não de ficha.

### 38.3 Matriz de posições, fórmula e estado probatório

Para permitir inspeção de cada célula sem repetir a execução antiga, abaixo estão as quatro posições numéricas **de cada um dos 405 níveis das 39 tabelas incompletas**, lidas no documento em relação ao perfil auditado. Uma célula de BBA apresenta o **primeiro valor do ataque**: a existência de ataques iterativos não modifica o BBA usado para a correspondência. Nível `n`: BBA bom `n`, médio `⌊3n/4⌋`, ruim `⌊n/2⌋`; resistência boa `2+⌊n/2⌋` e ruim `⌊n/3⌋`. A verificação aritmética por padrão **não substitui** leitura da tabela original para escolher qual progressão é aplicável — a escolha do perfil foi comparada na página nomeada em §38.2.

Para classes que tinham `0/N`, as posições inteiras de 1 a N eram originalmente faltantes, e a conferência visual permite identificá-las. Para as demais, o relatório anterior preserva apenas a quantidade `k/N` de níveis textualmente reconhecidos; **não preserva a lista de quais `k` níveis foram reconhecidos**. Por isso a matriz abaixo não atribui retroativamente a determinados níveis um êxito de extração histórico. A melhoria documental é a identificação de **todas as linhas por nível e dos quatro valores visuais correspondentes**, não a reescrita do resultado bruto anterior.

| Fonte/ID | Nível (linha) | BBA (primeiro ataque) | Fortitude | Reflexos | Vontade | Página física | Estado |
|---|---:|---:|---:|---:|---:|---:|---|
| 01/`ref-62` | 1 | +1 | +0 | +2 | +0 | 25 | Visual compatível¹ |
| 01/`ref-62` | 2 | +2 | +0 | +3 | +0 | 25 | Visual compatível¹ |
| 01/`ref-62` | 3 | +3 | +1 | +3 | +1 | 25 | Visual compatível¹ |
| 01/`ref-62` | 4 | +4 | +1 | +4 | +1 | 25 | Visual compatível¹ |
| 01/`ref-62` | 5 | +5 | +1 | +4 | +1 | 25 | Visual compatível¹ |
| 01/`ref-62` | 6 | +6 | +2 | +5 | +2 | 25 | Visual compatível¹ |
| 01/`ref-62` | 7 | +7 | +2 | +5 | +2 | 25 | Visual compatível¹ |
| 01/`ref-62` | 8 | +8 | +2 | +6 | +2 | 25 | Visual compatível¹ |
| 01/`ref-62` | 9 | +9 | +3 | +6 | +3 | 25 | Visual compatível¹ |
| 01/`ref-62` | 10 | +10 | +3 | +7 | +3 | 25 | Visual compatível¹ |
| 01/`ref-288` | 1 | +0 | +2 | +2 | +0 | 79 | Visual compatível¹ |
| 01/`ref-288` | 2 | +1 | +3 | +3 | +0 | 79 | Visual compatível¹ |
| 01/`ref-288` | 3 | +2 | +3 | +3 | +1 | 79 | Visual compatível¹ |
| 01/`ref-288` | 4 | +3 | +4 | +4 | +1 | 79 | Visual compatível¹ |
| 01/`ref-288` | 5 | +3 | +4 | +4 | +1 | 79 | Visual compatível¹ |
| 01/`ref-288` | 6 | +4 | +5 | +5 | +2 | 79 | Visual compatível¹ |
| 01/`ref-288` | 7 | +5 | +5 | +5 | +2 | 79 | Visual compatível¹ |
| 01/`ref-288` | 8 | +6 | +6 | +6 | +2 | 79 | Visual compatível¹ |
| 01/`ref-288` | 9 | +6 | +6 | +6 | +3 | 79 | Visual compatível¹ |
| 01/`ref-288` | 10 | +7 | +7 | +7 | +3 | 79 | Visual compatível¹ |
| 01/`ref-348` | 1 | +1 | +0 | +2 | +2 | 95 | Visual compatível¹ |
| 01/`ref-348` | 2 | +2 | +0 | +3 | +3 | 95 | Visual compatível¹ |
| 01/`ref-348` | 3 | +3 | +1 | +3 | +3 | 95 | Visual compatível¹ |
| 01/`ref-348` | 4 | +4 | +1 | +4 | +4 | 95 | Visual compatível¹ |
| 01/`ref-348` | 5 | +5 | +1 | +4 | +4 | 95 | Visual compatível¹ |
| 01/`ref-348` | 6 | +6 | +2 | +5 | +5 | 95 | Visual compatível¹ |
| 01/`ref-348` | 7 | +7 | +2 | +5 | +5 | 95 | Visual compatível¹ |
| 01/`ref-348` | 8 | +8 | +2 | +6 | +6 | 95 | Visual compatível¹ |
| 01/`ref-348` | 9 | +9 | +3 | +6 | +6 | 95 | Visual compatível¹ |
| 01/`ref-348` | 10 | +10 | +3 | +7 | +7 | 95 | Visual compatível¹ |
| 03/`ref-2383` | 1 | +0 | +0 | +0 | +2 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 2 | +1 | +0 | +0 | +3 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 3 | +1 | +1 | +1 | +3 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 4 | +2 | +1 | +1 | +4 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 5 | +2 | +1 | +1 | +4 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 6 | +3 | +2 | +2 | +5 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 7 | +3 | +2 | +2 | +5 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 8 | +4 | +2 | +2 | +6 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 9 | +4 | +3 | +3 | +6 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 10 | +5 | +3 | +3 | +7 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 11 | +5 | +3 | +3 | +7 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 12 | +6 | +4 | +4 | +8 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 13 | +6 | +4 | +4 | +8 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 14 | +7 | +4 | +4 | +9 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 15 | +7 | +5 | +5 | +9 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 16 | +8 | +5 | +5 | +10 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 17 | +8 | +5 | +5 | +10 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 18 | +9 | +6 | +6 | +11 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 19 | +9 | +6 | +6 | +11 | 111 | Visual compatível¹ |
| 03/`ref-2383` | 20 | +10 | +6 | +6 | +12 | 111 | Visual compatível¹ |
| 03/`ref-2387` | 1 | +0 | +0 | +0 | +2 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 2 | +1 | +0 | +0 | +3 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 3 | +2 | +1 | +1 | +3 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 4 | +3 | +1 | +1 | +4 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 5 | +3 | +1 | +1 | +4 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 6 | +4 | +2 | +2 | +5 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 7 | +5 | +2 | +2 | +5 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 8 | +6 | +2 | +2 | +6 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 9 | +6 | +3 | +3 | +6 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 10 | +7 | +3 | +3 | +7 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 11 | +8 | +3 | +3 | +7 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 12 | +9 | +4 | +4 | +8 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 13 | +9 | +4 | +4 | +8 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 14 | +10 | +4 | +4 | +9 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 15 | +11 | +5 | +5 | +9 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 16 | +12 | +5 | +5 | +10 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 17 | +12 | +5 | +5 | +10 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 18 | +13 | +6 | +6 | +11 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 19 | +14 | +6 | +6 | +11 | 112 | Visual compatível¹ |
| 03/`ref-2387` | 20 | +15 | +6 | +6 | +12 | 112 | Visual compatível¹ |
| 03/`combatente` | 1 | +1 | +2 | +0 | +0 | 113 | Visual compatível¹ |
| 03/`combatente` | 2 | +2 | +3 | +0 | +0 | 113 | Visual compatível¹ |
| 03/`combatente` | 3 | +3 | +3 | +1 | +1 | 113 | Visual compatível¹ |
| 03/`combatente` | 4 | +4 | +4 | +1 | +1 | 113 | Visual compatível¹ |
| 03/`combatente` | 5 | +5 | +4 | +1 | +1 | 113 | Visual compatível¹ |
| 03/`combatente` | 6 | +6 | +5 | +2 | +2 | 113 | Visual compatível¹ |
| 03/`combatente` | 7 | +7 | +5 | +2 | +2 | 113 | Visual compatível¹ |
| 03/`combatente` | 8 | +8 | +6 | +2 | +2 | 113 | Visual compatível¹ |
| 03/`combatente` | 9 | +9 | +6 | +3 | +3 | 113 | Visual compatível¹ |
| 03/`combatente` | 10 | +10 | +7 | +3 | +3 | 113 | Visual compatível¹ |
| 03/`combatente` | 11 | +11 | +7 | +3 | +3 | 113 | Visual compatível¹ |
| 03/`combatente` | 12 | +12 | +8 | +4 | +4 | 113 | Visual compatível¹ |
| 03/`combatente` | 13 | +13 | +8 | +4 | +4 | 113 | Visual compatível¹ |
| 03/`combatente` | 14 | +14 | +9 | +4 | +4 | 113 | Visual compatível¹ |
| 03/`combatente` | 15 | +15 | +9 | +5 | +5 | 113 | Visual compatível¹ |
| 03/`combatente` | 16 | +16 | +10 | +5 | +5 | 113 | Visual compatível¹ |
| 03/`combatente` | 17 | +17 | +10 | +5 | +5 | 113 | Visual compatível¹ |
| 03/`combatente` | 18 | +18 | +11 | +6 | +6 | 113 | Visual compatível¹ |
| 03/`combatente` | 19 | +19 | +11 | +6 | +6 | 113 | Visual compatível¹ |
| 03/`combatente` | 20 | +20 | +12 | +6 | +6 | 113 | Visual compatível¹ |
| 03/`dragon-disciple` | 1 | +0 | +2 | +0 | +2 | 192 | Visual compatível¹ |
| 03/`dragon-disciple` | 2 | +1 | +3 | +0 | +3 | 192 | Visual compatível¹ |
| 03/`dragon-disciple` | 3 | +2 | +3 | +1 | +3 | 192 | Visual compatível¹ |
| 03/`dragon-disciple` | 4 | +3 | +4 | +1 | +4 | 192 | Visual compatível¹ |
| 03/`dragon-disciple` | 5 | +3 | +4 | +1 | +4 | 192 | Visual compatível¹ |
| 03/`dragon-disciple` | 6 | +4 | +5 | +2 | +5 | 192 | Visual compatível¹ |
| 03/`dragon-disciple` | 7 | +5 | +5 | +2 | +5 | 192 | Visual compatível¹ |
| 03/`dragon-disciple` | 8 | +6 | +6 | +2 | +6 | 192 | Visual compatível¹ |
| 03/`dragon-disciple` | 9 | +6 | +6 | +3 | +6 | 192 | Visual compatível¹ |
| 03/`dragon-disciple` | 10 | +7 | +7 | +3 | +7 | 192 | Visual compatível¹ |
| 03/`ref-2393` | 1 | +0 | +0 | +0 | +0 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 2 | +1 | +0 | +0 | +0 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 3 | +1 | +1 | +1 | +1 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 4 | +2 | +1 | +1 | +1 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 5 | +2 | +1 | +1 | +1 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 6 | +3 | +2 | +2 | +2 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 7 | +3 | +2 | +2 | +2 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 8 | +4 | +2 | +2 | +2 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 9 | +4 | +3 | +3 | +3 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 10 | +5 | +3 | +3 | +3 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 11 | +5 | +3 | +3 | +3 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 12 | +6 | +4 | +4 | +4 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 13 | +6 | +4 | +4 | +4 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 14 | +7 | +4 | +4 | +4 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 15 | +7 | +5 | +5 | +5 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 16 | +8 | +5 | +5 | +5 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 17 | +8 | +5 | +5 | +5 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 18 | +9 | +6 | +6 | +6 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 19 | +9 | +6 | +6 | +6 | 113 | Visual compatível¹ |
| 03/`ref-2393` | 20 | +10 | +6 | +6 | +6 | 113 | Visual compatível¹ |
| 05/`ref-5031` | 1 | +0 | +0 | +2 | +0 | 53 | Visual compatível¹ |
| 05/`ref-5031` | 2 | +1 | +0 | +3 | +0 | 53 | Visual compatível¹ |
| 05/`ref-5031` | 3 | +1 | +1 | +3 | +1 | 53 | Visual compatível¹ |
| 05/`ref-5031` | 4 | +2 | +1 | +4 | +1 | 53 | Visual compatível¹ |
| 05/`ref-5031` | 5 | +2 | +1 | +4 | +1 | 53 | Visual compatível¹ |
| 05/`ref-5031` | 6 | +3 | +2 | +5 | +2 | 53 | Visual compatível¹ |
| 05/`ref-5031` | 7 | +3 | +2 | +5 | +2 | 53 | Visual compatível¹ |
| 05/`ref-5031` | 8 | +4 | +2 | +6 | +2 | 53 | Visual compatível¹ |
| 05/`ref-5031` | 9 | +4 | +3 | +6 | +3 | 53 | Visual compatível¹ |
| 05/`ref-5031` | 10 | +5 | +3 | +7 | +3 | 53 | Visual compatível¹ |
| 06/`ref-5488` | 1 | +0 | +0 | +0 | +2 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 2 | +1 | +0 | +0 | +3 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 3 | +2 | +1 | +1 | +3 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 4 | +3 | +1 | +1 | +4 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 5 | +3 | +1 | +1 | +4 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 6 | +4 | +2 | +2 | +5 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 7 | +5 | +2 | +2 | +5 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 8 | +6 | +2 | +2 | +6 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 9 | +6 | +3 | +3 | +6 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 10 | +7 | +3 | +3 | +7 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 11 | +8 | +3 | +3 | +7 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 12 | +9 | +4 | +4 | +8 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 13 | +9 | +4 | +4 | +8 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 14 | +10 | +4 | +4 | +9 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 15 | +11 | +5 | +5 | +9 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 16 | +12 | +5 | +5 | +10 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 17 | +12 | +5 | +5 | +10 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 18 | +13 | +6 | +6 | +11 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 19 | +14 | +6 | +6 | +11 | 18 | Visual compatível¹ |
| 06/`ref-5488` | 20 | +15 | +6 | +6 | +12 | 18 | Visual compatível¹ |
| 07/`ref-6056` | 1 | +0 | +0 | +0 | +2 | 25 | Visual compatível¹ |
| 07/`ref-6056` | 2 | +1 | +0 | +0 | +3 | 25 | Visual compatível¹ |
| 07/`ref-6056` | 3 | +1 | +1 | +1 | +3 | 25 | Visual compatível¹ |
| 07/`ref-6056` | 4 | +2 | +1 | +1 | +4 | 25 | Visual compatível¹ |
| 07/`ref-6056` | 5 | +2 | +1 | +1 | +4 | 25 | Visual compatível¹ |
| 07/`ref-6056` | 6 | +3 | +2 | +2 | +5 | 25 | Visual compatível¹ |
| 07/`ref-6056` | 7 | +3 | +2 | +2 | +5 | 25 | Visual compatível¹ |
| 07/`ref-6056` | 8 | +4 | +2 | +2 | +6 | 25 | Visual compatível¹ |
| 07/`ref-6056` | 9 | +4 | +3 | +3 | +6 | 25 | Visual compatível¹ |
| 07/`ref-6056` | 10 | +5 | +3 | +3 | +7 | 25 | Visual compatível¹ |
| 07/`ref-6172` | 1 | +0 | +0 | +0 | +2 | 59 | Visual compatível¹ |
| 07/`ref-6172` | 2 | +1 | +0 | +0 | +3 | 59 | Visual compatível¹ |
| 07/`ref-6172` | 3 | +1 | +1 | +1 | +3 | 59 | Visual compatível¹ |
| 07/`ref-6172` | 4 | +2 | +1 | +1 | +4 | 59 | Visual compatível¹ |
| 07/`ref-6172` | 5 | +2 | +1 | +1 | +4 | 59 | Visual compatível¹ |
| 07/`ref-6172` | 6 | +3 | +2 | +2 | +5 | 59 | Visual compatível¹ |
| 07/`ref-6172` | 7 | +3 | +2 | +2 | +5 | 59 | Visual compatível¹ |
| 07/`ref-6172` | 8 | +4 | +2 | +2 | +6 | 59 | Visual compatível¹ |
| 07/`ref-6172` | 9 | +4 | +3 | +3 | +6 | 59 | Visual compatível¹ |
| 07/`ref-6172` | 10 | +5 | +3 | +3 | +7 | 59 | Visual compatível¹ |
| 07/`ref-6201` | 1 | +1 | +2 | +2 | +0 | 65 | Visual compatível¹ |
| 07/`ref-6201` | 2 | +2 | +3 | +3 | +0 | 65 | Visual compatível¹ |
| 07/`ref-6201` | 3 | +3 | +3 | +3 | +1 | 65 | Visual compatível¹ |
| 07/`ref-6201` | 4 | +4 | +4 | +4 | +1 | 65 | Visual compatível¹ |
| 07/`ref-6201` | 5 | +5 | +4 | +4 | +1 | 65 | Visual compatível¹ |
| 07/`ref-6201` | 6 | +6 | +5 | +5 | +2 | 65 | Visual compatível¹ |
| 07/`ref-6201` | 7 | +7 | +5 | +5 | +2 | 65 | Visual compatível¹ |
| 07/`ref-6201` | 8 | +8 | +6 | +6 | +2 | 65 | Visual compatível¹ |
| 07/`ref-6201` | 9 | +9 | +6 | +6 | +3 | 65 | Visual compatível¹ |
| 07/`ref-6201` | 10 | +10 | +7 | +7 | +3 | 65 | Visual compatível¹ |
| 07/`ref-6036` | 1 | +0 | +2 | +0 | +2 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 2 | +1 | +3 | +0 | +3 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 3 | +2 | +3 | +1 | +3 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 4 | +3 | +4 | +1 | +4 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 5 | +3 | +4 | +1 | +4 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 6 | +4 | +5 | +2 | +5 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 7 | +5 | +5 | +2 | +5 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 8 | +6 | +6 | +2 | +6 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 9 | +6 | +6 | +3 | +6 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 10 | +7 | +7 | +3 | +7 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 11 | +8 | +7 | +3 | +7 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 12 | +9 | +8 | +4 | +8 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 13 | +9 | +8 | +4 | +8 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 14 | +10 | +9 | +4 | +9 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 15 | +11 | +9 | +5 | +9 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 16 | +12 | +10 | +5 | +10 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 17 | +12 | +10 | +5 | +10 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 18 | +13 | +11 | +6 | +11 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 19 | +14 | +11 | +6 | +11 | 19 | Visual compatível¹ |
| 07/`ref-6036` | 20 | +15 | +12 | +6 | +12 | 19 | Visual compatível¹ |
| 10/`ref-7861` | 1 | +0 | +0 | +0 | +2 | 49 | Visual compatível¹ |
| 10/`ref-7861` | 2 | +1 | +0 | +0 | +3 | 49 | Visual compatível¹ |
| 10/`ref-7861` | 3 | +1 | +1 | +1 | +3 | 49 | Visual compatível¹ |
| 10/`ref-7861` | 4 | +2 | +1 | +1 | +4 | 49 | Visual compatível¹ |
| 10/`ref-7861` | 5 | +2 | +1 | +1 | +4 | 49 | Visual compatível¹ |
| 10/`ref-7861` | 6 | +3 | +2 | +2 | +5 | 49 | Visual compatível¹ |
| 10/`ref-7861` | 7 | +3 | +2 | +2 | +5 | 49 | Visual compatível¹ |
| 10/`ref-7861` | 8 | +4 | +2 | +2 | +6 | 49 | Visual compatível¹ |
| 10/`ref-7861` | 9 | +4 | +3 | +3 | +6 | 49 | Visual compatível¹ |
| 10/`ref-7861` | 10 | +5 | +3 | +3 | +7 | 49 | Visual compatível¹ |
| 10/`ref-7863` | 1 | +0 | +0 | +2 | +2 | 51 | Visual compatível¹ |
| 10/`ref-7863` | 2 | +1 | +0 | +3 | +3 | 51 | Visual compatível¹ |
| 10/`ref-7863` | 3 | +2 | +1 | +3 | +3 | 51 | Visual compatível¹ |
| 10/`ref-7863` | 4 | +3 | +1 | +4 | +4 | 51 | Visual compatível¹ |
| 10/`ref-7863` | 5 | +3 | +1 | +4 | +4 | 51 | Visual compatível¹ |
| 10/`ref-7864` | 1 | +0 | +0 | +0 | +2 | 52 | Visual compatível¹ |
| 10/`ref-7864` | 2 | +1 | +0 | +0 | +3 | 52 | Visual compatível¹ |
| 10/`ref-7864` | 3 | +2 | +1 | +1 | +3 | 52 | Visual compatível¹ |
| 10/`ref-7864` | 4 | +3 | +1 | +1 | +4 | 52 | Visual compatível¹ |
| 10/`ref-7864` | 5 | +3 | +1 | +1 | +4 | 52 | Visual compatível¹ |
| 10/`ref-7866` | 1 | +1 | +2 | +0 | +0 | 54 | Visual compatível¹ |
| 10/`ref-7866` | 2 | +2 | +3 | +0 | +0 | 54 | Visual compatível¹ |
| 10/`ref-7866` | 3 | +3 | +3 | +1 | +1 | 54 | Visual compatível¹ |
| 10/`ref-7866` | 4 | +4 | +4 | +1 | +1 | 54 | Visual compatível¹ |
| 10/`ref-7866` | 5 | +5 | +4 | +1 | +1 | 54 | Visual compatível¹ |
| 10/`ref-8177` | 1 | +0 | +0 | +2 | +0 | 181 | Visual compatível¹ |
| 10/`ref-8177` | 2 | +1 | +0 | +3 | +0 | 181 | Visual compatível¹ |
| 10/`ref-8177` | 3 | +2 | +1 | +3 | +1 | 181 | Visual compatível¹ |
| 10/`ref-8177` | 4 | +3 | +1 | +4 | +1 | 181 | Visual compatível¹ |
| 10/`ref-8177` | 5 | +3 | +1 | +4 | +1 | 181 | Visual compatível¹ |
| 10/`ref-8177` | 6 | +4 | +2 | +5 | +2 | 181 | Visual compatível¹ |
| 10/`ref-8177` | 7 | +5 | +2 | +5 | +2 | 181 | Visual compatível¹ |
| 10/`ref-8177` | 8 | +6 | +2 | +6 | +2 | 181 | Visual compatível¹ |
| 10/`ref-8177` | 9 | +6 | +3 | +6 | +3 | 181 | Visual compatível¹ |
| 10/`ref-8177` | 10 | +7 | +3 | +7 | +3 | 181 | Visual compatível¹ |
| 10/`ref-7867` | 1 | +1 | +2 | +0 | +0 | 57 | Visual compatível¹ |
| 10/`ref-7867` | 2 | +2 | +3 | +0 | +0 | 57 | Visual compatível¹ |
| 10/`ref-7867` | 3 | +3 | +3 | +1 | +1 | 57 | Visual compatível¹ |
| 10/`ref-7867` | 4 | +4 | +4 | +1 | +1 | 57 | Visual compatível¹ |
| 10/`ref-7867` | 5 | +5 | +4 | +1 | +1 | 57 | Visual compatível¹ |
| 10/`ref-8174` | 1 | +0 | +2 | +2 | +0 | 179 | Visual compatível¹ |
| 10/`ref-8174` | 2 | +1 | +3 | +3 | +0 | 179 | Visual compatível¹ |
| 10/`ref-8174` | 3 | +2 | +3 | +3 | +1 | 179 | Visual compatível¹ |
| 10/`ref-8174` | 4 | +3 | +4 | +4 | +1 | 179 | Visual compatível¹ |
| 10/`ref-8174` | 5 | +3 | +4 | +4 | +1 | 179 | Visual compatível¹ |
| 10/`ref-8174` | 6 | +4 | +5 | +5 | +2 | 179 | Visual compatível¹ |
| 10/`ref-8174` | 7 | +5 | +5 | +5 | +2 | 179 | Visual compatível¹ |
| 10/`ref-8174` | 8 | +6 | +6 | +6 | +2 | 179 | Visual compatível¹ |
| 10/`ref-8174` | 9 | +6 | +6 | +6 | +3 | 179 | Visual compatível¹ |
| 10/`ref-8174` | 10 | +7 | +7 | +7 | +3 | 179 | Visual compatível¹ |
| 10/`ref-7865` | 1 | +1 | +2 | +2 | +0 | 53 | Visual compatível¹ |
| 10/`ref-7865` | 2 | +2 | +3 | +3 | +0 | 53 | Visual compatível¹ |
| 10/`ref-7865` | 3 | +3 | +3 | +3 | +1 | 53 | Visual compatível¹ |
| 10/`ref-7865` | 4 | +4 | +4 | +4 | +1 | 53 | Visual compatível¹ |
| 10/`ref-7865` | 5 | +5 | +4 | +4 | +1 | 53 | Visual compatível¹ |
| 10/`ref-7865` | 6 | +6 | +5 | +5 | +2 | 53 | Visual compatível¹ |
| 10/`ref-7865` | 7 | +7 | +5 | +5 | +2 | 53 | Visual compatível¹ |
| 10/`ref-7865` | 8 | +8 | +6 | +6 | +2 | 53 | Visual compatível¹ |
| 10/`ref-7865` | 9 | +9 | +6 | +6 | +3 | 53 | Visual compatível¹ |
| 10/`ref-7865` | 10 | +10 | +7 | +7 | +3 | 53 | Visual compatível¹ |
| 10/`ref-8178` | 1 | +0 | +0 | +0 | +2 | 183 | Visual compatível¹ |
| 10/`ref-8178` | 2 | +1 | +0 | +0 | +3 | 183 | Visual compatível¹ |
| 10/`ref-8178` | 3 | +1 | +1 | +1 | +3 | 183 | Visual compatível¹ |
| 10/`ref-8178` | 4 | +2 | +1 | +1 | +4 | 183 | Visual compatível¹ |
| 10/`ref-8178` | 5 | +2 | +1 | +1 | +4 | 183 | Visual compatível¹ |
| 10/`ref-8178` | 6 | +3 | +2 | +2 | +5 | 183 | Visual compatível¹ |
| 10/`ref-8178` | 7 | +3 | +2 | +2 | +5 | 183 | Visual compatível¹ |
| 10/`ref-8178` | 8 | +4 | +2 | +2 | +6 | 183 | Visual compatível¹ |
| 10/`ref-8178` | 9 | +4 | +3 | +3 | +6 | 183 | Visual compatível¹ |
| 10/`ref-8178` | 10 | +5 | +3 | +3 | +7 | 183 | Visual compatível¹ |
| 10/`ref-7868` | 1 | +0 | +2 | +0 | +2 | 58 | Visual compatível¹ |
| 10/`ref-7868` | 2 | +1 | +3 | +0 | +3 | 58 | Visual compatível¹ |
| 10/`ref-7868` | 3 | +2 | +3 | +1 | +3 | 58 | Visual compatível¹ |
| 10/`ref-7868` | 4 | +3 | +4 | +1 | +4 | 58 | Visual compatível¹ |
| 10/`ref-7868` | 5 | +3 | +4 | +1 | +4 | 58 | Visual compatível¹ |
| 10/`ref-7868` | 6 | +4 | +5 | +2 | +5 | 58 | Visual compatível¹ |
| 10/`ref-7868` | 7 | +5 | +5 | +2 | +5 | 58 | Visual compatível¹ |
| 10/`ref-7868` | 8 | +6 | +6 | +2 | +6 | 58 | Visual compatível¹ |
| 10/`ref-7868` | 9 | +6 | +6 | +3 | +6 | 58 | Visual compatível¹ |
| 10/`ref-7868` | 10 | +7 | +7 | +3 | +7 | 58 | Visual compatível¹ |
| 10/`ref-7869` | 1 | +0 | +0 | +0 | +2 | 59 | Visual compatível¹ |
| 10/`ref-7869` | 2 | +1 | +0 | +0 | +3 | 59 | Visual compatível¹ |
| 10/`ref-7869` | 3 | +1 | +1 | +1 | +3 | 59 | Visual compatível¹ |
| 10/`ref-7869` | 4 | +2 | +1 | +1 | +4 | 59 | Visual compatível¹ |
| 10/`ref-7869` | 5 | +2 | +1 | +1 | +4 | 59 | Visual compatível¹ |
| 10/`ref-7870` | 1 | +0 | +2 | +0 | +2 | 60 | Visual compatível¹ |
| 10/`ref-7870` | 2 | +1 | +3 | +0 | +3 | 60 | Visual compatível¹ |
| 10/`ref-7870` | 3 | +2 | +3 | +1 | +3 | 60 | Visual compatível¹ |
| 10/`ref-7870` | 4 | +3 | +4 | +1 | +4 | 60 | Visual compatível¹ |
| 10/`ref-7870` | 5 | +3 | +4 | +1 | +4 | 60 | Visual compatível¹ |
| 10/`ref-8179` | 1 | +0 | +0 | +2 | +0 | 185 | Visual compatível¹ |
| 10/`ref-8179` | 2 | +1 | +0 | +3 | +0 | 185 | Visual compatível¹ |
| 10/`ref-8179` | 3 | +2 | +1 | +3 | +1 | 185 | Visual compatível¹ |
| 10/`ref-8179` | 4 | +3 | +1 | +4 | +1 | 185 | Visual compatível¹ |
| 10/`ref-8179` | 5 | +3 | +1 | +4 | +1 | 185 | Visual compatível¹ |
| 10/`ref-8179` | 6 | +4 | +2 | +5 | +2 | 185 | Visual compatível¹ |
| 10/`ref-8179` | 7 | +5 | +2 | +5 | +2 | 185 | Visual compatível¹ |
| 10/`ref-8179` | 8 | +6 | +2 | +6 | +2 | 185 | Visual compatível¹ |
| 10/`ref-8179` | 9 | +6 | +3 | +6 | +3 | 185 | Visual compatível¹ |
| 10/`ref-8179` | 10 | +7 | +3 | +7 | +3 | 185 | Visual compatível¹ |
| 10/`ref-7871` | 1 | +0 | +0 | +0 | +2 | 63 | Visual compatível¹ |
| 10/`ref-7871` | 2 | +1 | +0 | +0 | +3 | 63 | Visual compatível¹ |
| 10/`ref-7871` | 3 | +1 | +1 | +1 | +3 | 63 | Visual compatível¹ |
| 10/`ref-7871` | 4 | +2 | +1 | +1 | +4 | 63 | Visual compatível¹ |
| 10/`ref-7871` | 5 | +2 | +1 | +1 | +4 | 63 | Visual compatível¹ |
| 10/`ref-7871` | 6 | +3 | +2 | +2 | +5 | 63 | Visual compatível¹ |
| 10/`ref-7871` | 7 | +3 | +2 | +2 | +5 | 63 | Visual compatível¹ |
| 10/`ref-7871` | 8 | +4 | +2 | +2 | +6 | 63 | Visual compatível¹ |
| 10/`ref-7871` | 9 | +4 | +3 | +3 | +6 | 63 | Visual compatível¹ |
| 10/`ref-7871` | 10 | +5 | +3 | +3 | +7 | 63 | Visual compatível¹ |
| 10/`ref-7873` | 1 | +0 | +0 | +0 | +2 | 66 | Visual compatível¹ |
| 10/`ref-7873` | 2 | +1 | +0 | +0 | +3 | 66 | Visual compatível¹ |
| 10/`ref-7873` | 3 | +1 | +1 | +1 | +3 | 66 | Visual compatível¹ |
| 10/`ref-7873` | 4 | +2 | +1 | +1 | +4 | 66 | Visual compatível¹ |
| 10/`ref-7873` | 5 | +2 | +1 | +1 | +4 | 66 | Visual compatível¹ |
| 10/`ref-7874` | 1 | +0 | +0 | +2 | +2 | 68 | Visual compatível¹ |
| 10/`ref-7874` | 2 | +1 | +0 | +3 | +3 | 68 | Visual compatível¹ |
| 10/`ref-7874` | 3 | +2 | +1 | +3 | +3 | 68 | Visual compatível¹ |
| 10/`ref-7874` | 4 | +3 | +1 | +4 | +4 | 68 | Visual compatível¹ |
| 10/`ref-7874` | 5 | +3 | +1 | +4 | +4 | 68 | Visual compatível¹ |
| 10/`ref-7875` | 1 | +0 | +2 | +0 | +2 | 70 | Visual compatível¹ |
| 10/`ref-7875` | 2 | +1 | +3 | +0 | +3 | 70 | Visual compatível¹ |
| 10/`ref-7875` | 3 | +2 | +3 | +1 | +3 | 70 | Visual compatível¹ |
| 10/`ref-7875` | 4 | +3 | +4 | +1 | +4 | 70 | Visual compatível¹ |
| 10/`ref-7875` | 5 | +3 | +4 | +1 | +4 | 70 | Visual compatível¹ |
| 10/`ref-7875` | 6 | +4 | +5 | +2 | +5 | 70 | Visual compatível¹ |
| 10/`ref-7875` | 7 | +5 | +5 | +2 | +5 | 70 | Visual compatível¹ |
| 10/`ref-7875` | 8 | +6 | +6 | +2 | +6 | 70 | Visual compatível¹ |
| 10/`ref-7875` | 9 | +6 | +6 | +3 | +6 | 70 | Visual compatível¹ |
| 10/`ref-7875` | 10 | +7 | +7 | +3 | +7 | 70 | Visual compatível¹ |
| 10/`ref-8168` | 1 | +0 | +0 | +0 | +2 | 176 | Visual compatível¹ |
| 10/`ref-8168` | 2 | +1 | +0 | +0 | +3 | 176 | Visual compatível¹ |
| 10/`ref-8168` | 3 | +1 | +1 | +1 | +3 | 176 | Visual compatível¹ |
| 10/`ref-8168` | 4 | +2 | +1 | +1 | +4 | 176 | Visual compatível¹ |
| 10/`ref-8168` | 5 | +2 | +1 | +1 | +4 | 176 | Visual compatível¹ |
| 10/`ref-8168` | 6 | +3 | +2 | +2 | +5 | 176 | Visual compatível¹ |
| 10/`ref-8168` | 7 | +3 | +2 | +2 | +5 | 176 | Visual compatível¹ |
| 10/`ref-8168` | 8 | +4 | +2 | +2 | +6 | 176 | Visual compatível¹ |
| 10/`ref-8168` | 9 | +4 | +3 | +3 | +6 | 176 | Visual compatível¹ |
| 10/`ref-8168` | 10 | +5 | +3 | +3 | +7 | 176 | Visual compatível¹ |
| 10/`ref-7877` | 1 | +0 | +0 | +2 | +0 | 72 | Visual compatível¹ |
| 10/`ref-7877` | 2 | +1 | +0 | +3 | +0 | 72 | Visual compatível¹ |
| 10/`ref-7877` | 3 | +2 | +1 | +3 | +1 | 72 | Visual compatível¹ |
| 10/`ref-7877` | 4 | +3 | +1 | +4 | +1 | 72 | Visual compatível¹ |
| 10/`ref-7877` | 5 | +3 | +1 | +4 | +1 | 72 | Visual compatível¹ |
| 10/`ref-7878` | 1 | +1 | +2 | +0 | +2 | 74 | Visual compatível¹ |
| 10/`ref-7878` | 2 | +2 | +3 | +0 | +3 | 74 | Visual compatível¹ |
| 10/`ref-7878` | 3 | +3 | +3 | +1 | +3 | 74 | Visual compatível¹ |
| 10/`ref-7878` | 4 | +4 | +4 | +1 | +4 | 74 | Visual compatível¹ |
| 10/`ref-7878` | 5 | +5 | +4 | +1 | +4 | 74 | Visual compatível¹ |
| 10/`ref-7878` | 6 | +6 | +5 | +2 | +5 | 74 | Visual compatível¹ |
| 10/`ref-7878` | 7 | +7 | +5 | +2 | +5 | 74 | Visual compatível¹ |
| 10/`ref-7878` | 8 | +8 | +6 | +2 | +6 | 74 | Visual compatível¹ |
| 10/`ref-7878` | 9 | +9 | +6 | +3 | +6 | 74 | Visual compatível¹ |
| 10/`ref-7878` | 10 | +10 | +7 | +3 | +7 | 74 | Visual compatível¹ |
| 10/`ref-7879` | 1 | +0 | +0 | +2 | +2 | 75 | Visual compatível¹ |
| 10/`ref-7879` | 2 | +1 | +0 | +3 | +3 | 75 | Visual compatível¹ |
| 10/`ref-7879` | 3 | +2 | +1 | +3 | +3 | 75 | Visual compatível¹ |
| 10/`ref-7879` | 4 | +3 | +1 | +4 | +4 | 75 | Visual compatível¹ |
| 10/`ref-7879` | 5 | +3 | +1 | +4 | +4 | 75 | Visual compatível¹ |
| 10/`ref-7879` | 6 | +4 | +2 | +5 | +5 | 75 | Visual compatível¹ |
| 10/`ref-7879` | 7 | +5 | +2 | +5 | +5 | 75 | Visual compatível¹ |
| 10/`ref-7879` | 8 | +6 | +2 | +6 | +6 | 75 | Visual compatível¹ |
| 10/`ref-7879` | 9 | +6 | +3 | +6 | +6 | 75 | Visual compatível¹ |
| 10/`ref-7879` | 10 | +7 | +3 | +7 | +7 | 75 | Visual compatível¹ |
| 10/`ref-7880` | 1 | +0 | +0 | +0 | +2 | 77 | Visual compatível¹ |
| 10/`ref-7880` | 2 | +1 | +0 | +0 | +3 | 77 | Visual compatível¹ |
| 10/`ref-7880` | 3 | +2 | +1 | +1 | +3 | 77 | Visual compatível¹ |
| 10/`ref-7880` | 4 | +3 | +1 | +1 | +4 | 77 | Visual compatível¹ |
| 10/`ref-7880` | 5 | +3 | +1 | +1 | +4 | 77 | Visual compatível¹ |
| 10/`ref-7880` | 6 | +4 | +2 | +2 | +5 | 77 | Visual compatível¹ |
| 10/`ref-7880` | 7 | +5 | +2 | +2 | +5 | 77 | Visual compatível¹ |
| 10/`ref-7880` | 8 | +6 | +2 | +2 | +6 | 77 | Visual compatível¹ |
| 10/`ref-7880` | 9 | +6 | +3 | +3 | +6 | 77 | Visual compatível¹ |
| 10/`ref-7880` | 10 | +7 | +3 | +3 | +7 | 77 | Visual compatível¹ |
| 10/`ref-7881` | 1 | +0 | +2 | +0 | +2 | 79 | Visual compatível¹ |
| 10/`ref-7881` | 2 | +1 | +3 | +0 | +3 | 79 | Visual compatível¹ |
| 10/`ref-7881` | 3 | +2 | +3 | +1 | +3 | 79 | Visual compatível¹ |
| 10/`ref-7881` | 4 | +3 | +4 | +1 | +4 | 79 | Visual compatível¹ |
| 10/`ref-7881` | 5 | +3 | +4 | +1 | +4 | 79 | Visual compatível¹ |
| 10/`ref-7881` | 6 | +4 | +5 | +2 | +5 | 79 | Visual compatível¹ |
| 10/`ref-7881` | 7 | +5 | +5 | +2 | +5 | 79 | Visual compatível¹ |
| 10/`ref-7881` | 8 | +6 | +6 | +2 | +6 | 79 | Visual compatível¹ |
| 10/`ref-7881` | 9 | +6 | +6 | +3 | +6 | 79 | Visual compatível¹ |
| 10/`ref-7881` | 10 | +7 | +7 | +3 | +7 | 79 | Visual compatível¹ |
| 10/`ref-8181` | 1 | +0 | +0 | +2 | +0 | 188 | Visual compatível¹ |
| 10/`ref-8181` | 2 | +1 | +0 | +3 | +0 | 188 | Visual compatível¹ |
| 10/`ref-8181` | 3 | +2 | +1 | +3 | +1 | 188 | Visual compatível¹ |
| 10/`ref-8181` | 4 | +3 | +1 | +4 | +1 | 188 | Visual compatível¹ |
| 10/`ref-8181` | 5 | +3 | +1 | +4 | +1 | 188 | Visual compatível¹ |
| 10/`ref-8181` | 6 | +4 | +2 | +5 | +2 | 188 | Visual compatível¹ |
| 10/`ref-8181` | 7 | +5 | +2 | +5 | +2 | 188 | Visual compatível¹ |
| 10/`ref-8181` | 8 | +6 | +2 | +6 | +2 | 188 | Visual compatível¹ |
| 10/`ref-8181` | 9 | +6 | +3 | +6 | +3 | 188 | Visual compatível¹ |
| 10/`ref-8181` | 10 | +7 | +3 | +7 | +3 | 188 | Visual compatível¹ |
| 10/`ref-8182` | 1 | +0 | +0 | +0 | +2 | 190 | Visual compatível¹ |
| 10/`ref-8182` | 2 | +1 | +0 | +0 | +3 | 190 | Visual compatível¹ |
| 10/`ref-8182` | 3 | +1 | +1 | +1 | +3 | 190 | Visual compatível¹ |
| 10/`ref-8182` | 4 | +2 | +1 | +1 | +4 | 190 | Visual compatível¹ |
| 10/`ref-8182` | 5 | +2 | +1 | +1 | +4 | 190 | Visual compatível¹ |
| 10/`ref-8182` | 6 | +3 | +2 | +2 | +5 | 190 | Visual compatível¹ |
| 10/`ref-8182` | 7 | +3 | +2 | +2 | +5 | 190 | Visual compatível¹ |
| 10/`ref-8182` | 8 | +4 | +2 | +2 | +6 | 190 | Visual compatível¹ |
| 10/`ref-8182` | 9 | +4 | +3 | +3 | +6 | 190 | Visual compatível¹ |
| 10/`ref-8182` | 10 | +5 | +3 | +3 | +7 | 190 | Visual compatível¹ |

¹ **Limite epistêmico:** `visual compatível` significa concordância entre a tabela aberta e a projeção das quatro progressões numéricas, não validação normativa integral daquela classe, de ataques iterativos adicionais ou de suas características especiais. Se uma linha estiver alterada em nova revisão do código, repetir o cotejo naquele ponto.

### 38.4 Talentos: 70 âncoras lexicais ausentes na janela anterior

As 579 identidades do universo da §33.4 tiveram **509 âncoras lexicais curtas** na §33.7. Faltaram 70: fonte 01 = 6; 02 = 2; 03 = 13; 04 = 1; 05 = 5; 06 = 3; 07 = 3; 10 = 34; fonte fora do índice = 3; 08, 13, 14, 15 e 16 = 0. O catálogo vigente contém 452 entradas suplementares; `suplementos.json` concentra regras de requisitos/efeitos e **não constitui sozinho a prova de localização textual dos 70 IDs**. A auditoria antiga forneceu apenas as quantidades por fonte, sem a relação nominal dos 70 insucessos, sem seus offsets e sem uma lista separada rastreável. **Não atribuir arbitrariamente a 70 IDs o estado de falha da janela** com base somente na contagem ou em busca por nomes; continuam **70 identidades com comprovação lexical individual insuficiente** neste recorte. Nenhum desses resultados equivale a talento inválido, erro do código ou ausência definitiva da fonte. `Complete Mage` não estava comprovado no acervo autorizado no marco anterior; em especial, não homologar a origem de Armamento Somático por um trecho de outro livro.

### 38.5 Classificações, exceções e encaminhamento para auditoria normativa

- **Erro/limite da extração:** o principal caso é o *Livro do Jogador para Faerûn*, cujas 25 tabelas e 205 níveis apareceram como `0/N` na janela curta anterior, embora estejam presentes nas páginas originais e tenham perfis numéricos compatíveis quando lidas visualmente. Também há tabelas de PdM com páginas impressas deslocadas em relação ao número físico do PDF.
- **Tradução e homônimos:** manter os nomes traduzidos do cadastro como alias editorial associado ao ID e nunca substituir identidade por similaridade lexical; exemplares em inglês (como *Player’s Handbook II*) não autorizam fusão de homônimos. Nenhuma divergência concreta de BBA/resistência foi atribuída apenas por variação terminológica.
- **Ausência de fonte:** quando a fonte não pertence aos dezesseis exemplares autorizados ou falta texto integral localizável para determinado talento, classificar como `fonte não comprovada`, sem imputação de erro à ficha.
- **Divergência efetiva:** nenhuma nova incompatibilidade das **quatro colunas numéricas das 39 tabelas** foi demonstrada nesta leitura. Os defeitos funcionais já demonstrados em §33, como M-023, continuam registrados e não são apagados pela conferência aritmética. Ingresso de classe, slots de conjuração, talentos automáticos e efeitos dependem de auditoria normativa e funcional própria.
- **Limite dos totais:** 39 tabelas de progressão tiveram agora localização e inspeção visual; as **355 posições antes indeterminadas por extração textual** receberam caminho e cotejo da tabela, e não há motivo para lançá-las como `355 erros`. **A auditoria normativa ainda não está pronta para homologação total:** faltam confrontos de requisitos/efeitos/exceções por classe e a identificação com comprovação individual dos 70 talentos; também não foi obtido o exemplar `Complete Mage` mencionado na §33.7. A situação final é *conferência numérica de progressão complementar concluída no recorte dos PDFs disponíveis; auditoria normativa integral pendente*.

**Integridade e custódia:** referências e tabelas consolidadas **no documento de auditoria existente**; nenhuma imagem ou material integral dos livros é republicado. As páginas originais são mantidas no acervo do Projeto. Nenhum patch no Gerador, migração, operação mecânica, implantação de r100, atualização de manifesto, publicação ou alteração de ficha foi autorizado ou executado neste ato.


## 39. Homologação técnica r100 — checkpoint de execução CI

27/12/2026. Candidata de referência: `c4ae1dc9de2f6f6f200ff62f04d4a14c15413a3c`, ramo `ajuste/ficha-xp-integral-r100`; execução auxiliar no ramo `homologacao/r100-ci`. Evidência: https://github.com/renatoemydio/Gerador-de-Campanha/actions/runs/52117091673, job 161153117014.

Estado observado: revisão, compilação, XP integral, operação de campanha, progressão e instalação Chromium concluídos com sucesso segundo os estados dos passos do GitHub Actions. Tipografia em execução. A recuperação do log integral retornou 404 BlobNotFound; não se atribui aprovação individual além da evidência disponível. Permanecem pendentes a comprovação do formulário completo em navegador real, migração r99/r100, exportação/reimportação, isolamento e verificação final de identidade da distribuição. Homologação parcial, sem liberação do próximo prompt. Nenhuma publicação ou alteração da ficha oficial autorizada. Preservar as seções anteriores e a execução como prova.


### 39.1. Conclusão da primeira execução CI

Run 52117091673, job 161153117014: concluído com sucesso. Logs recuperados após conclusão, superando o 404 anterior. Tipografia: notas, cargas e etiquetas em quatro cenários aprovadas. Progressão: XP integral, metadados opcionais, sessão repetida, vários níveis, prévia, saldo, correções, histórico, conciliação, revisão concorrente, anulação, retorno e formato anterior conferidos; ajuste de 2.000.000 XP até nível 20. Formulário simulado: prévia, confirmação, edição e sessão vazia. Operação: 1285 suplementos resolvidos e ensaio misto reaberto. Comparação c4ae1dc9de2f6f6f200ff62f04d4a14c15413a3c...6451b2467fdadb4e04b834e8bcf22dc9ccfbcf13 confirma exclusivamente adição de .github/workflows/homologacao-r100.yml. Sem artefatos anexados ao run. Permanecem pendentes fluxo XP real em navegador, migração r99/r100, exportação/reimportação, isolamento e identidade final da distribuição. Não confundir retenção de XP acima do limiar épico com implementação de progressão épica. Homologação parcial; sem publicação.


### 39.2. Ampliação da prova CI — isolamento, identidade e migração

27/12/2026. Run 52118359682 (commit 4073dcadf9b00eea937838c180f47c2807a47f19): compilação, XP integral, operação e progressão novamente bem-sucedidos; isolamento e identidade ainda sem conclusão observada. Run 52118600668 (commit 39e610a08984fd3c24091d8ebd35073c752dcb26): disparo confirmado, na fila. Acrescentada prova de migração com checkout separado da origem r99 ea66fa73522a06647e676f69004dc1e9d9275c23, cujo BASE-COLECAO declara revisão 99 e hash 5f35dac1ed60aa642b0a0e3f3f85efa363ce838f76ce66993103fb2df676cbce, coincidente com o recibo de publicação. O commit Sites 6a11c4df2cf11a77a2e5d6bc820f4ad97760ab74 não é recuperável no repositório Gerador-de-Campanha (422); a equivalência da compilação será exigida pelo teste, não presumida. Reutilizado tests/atualizacao_r88.mjs com origem r99, banco sintético e limpeza própria. Nenhuma aprovação de migração antecipada. Formulário real e exportação/reimportação ainda pendentes. Sem publicação, alteração da ficha oficial ou nova instalação. Próximo prompt bloqueado.

### 39.3. Conclusão da CI e decisão consolidada sobre XP — 27/12/2026

**Homologação técnica da mudança de XP aprovada para a candidata `c4ae1dc9de2f6f6f200ff62f04d4a14c15413a3c`, sem implantação.** Este fechamento substitui o estado parcial das §§39–39.2. Foram confrontados os resultados finais com os 12 controles da §37.2, sem contar uma prova anterior como nova execução.

- **Mesmo código.** Nos três ensaios ([52117091673](https://github.com/renatoemydio/Gerador-de-Campanha/actions/runs/52117091673/job/161153117014), [52118359682](https://github.com/renatoemydio/Gerador-de-Campanha/actions/runs/52118359682/job/161157176052) e [52118600668](https://github.com/renatoemydio/Gerador-de-Campanha/actions/runs/52118600668/job/161157969000)), o GitHub registrou sucesso. A [comparação com o último corte](https://github.com/renatoemydio/Gerador-de-Campanha/compare/c4ae1dc9de2f6f6f200ff62f04d4a14c15413a3c...39e610a08984fd3c24091d8ebd35073c752dcb26) e as outras duas comparações contra a candidata mostram, em cada caso, apenas o acréscimo de `.github/workflows/homologacao-r100.yml`. Nenhuma alteração no produto para passar nos testes.
- **Isolamento e identidade.** Nos dois últimos jobs, passaram o teste da coleção (instalação, projetos, revisão, autorização, revogação e repetição) e a conferência da distribuição compilada. Ambos emitiram revisão 100 e SHA-256 `5b28813aee9c198c637fb472e5bb01f0dfef669285ba68916d280e7c0bfca6f5`, coincidente com o manifesto da candidata e a §37.2.
- **Atualização r99 → r100.** O último job, em `39e610a08984fd3c24091d8ebd35073c752dcb26`, compilou também a origem `ea66fa73522a06647e676f69004dc1e9d9275c23` e exigiu revisão 99 e a assinatura da instalação vigente da §37.1. O teste `tests/atualizacao_r88.mjs` confirmou revisões 99 → 100, 11 tabelas, identidade, estado comprimido, histórico, armazenamento simulado e concorrência. Não houve migração de dados reais.
- **Navegador e cópia.** O roteiro Python original de tipografia passou em Chromium nos quatro cenários, superando a ressalva de execução da §37.3. O formulário real de XP e a exportação → reimportação → reabertura → segunda exportação são provas locais da mesma candidata (§37.2, controles 8–10), não do formulário simulado da CI. A cópia permaneceu idêntica, com 22.723 bytes, histórico preservado, 434.027 XP e nível efetivo 1. Não se repetiu esse fluxo em navegador nesta conferência.

**Decisão:** controles 1–12 atendidos no conjunto das evidências. Fica superado o bloqueio da §39.2 para o próximo trabalho que dependa apenas da homologação de XP. A etapa 1 da auditoria não se encerra aqui. A consulta de identidade, sem leitura de personagem, confirmou produção r99 com a assinatura da §37.1. Nenhuma publicação da r100, mudança na ficha oficial, crédito retroativo, nova instalação ou autorização de entrega. Registro exclusivamente documental no arquivo existente, em continuidade à ordem da §37.1.


## 40. Contraprova complementar da matriz documental — 27/12/2026

**Ato somente documental.** A pedido do jogador, houve nova leitura da governança e das §§33–39, verificação da identidade da aplicação e contraprova da matriz da §38. Não há nova homologação normativa, alteração da ficha, patch, migração ou publicação de aplicativo. Esta seção não reabre os 1.884 pares classe–nível nem substitui o parecer da §33.

- **Autoridade e versão:** conexão GitHub autenticada como `renatoemydio`, leitura e escrita autorizadas na campanha (`main`) e leitura no Gerador. O `main` de `renatoemydio/Gerador-de-Campanha` permanece no commit `ea66fa73522a06647e676f69004dc1e9d9275c23`. `integracoes/ficha-2.0/BASE-COLECAO.json` declara versão publicada 44, revisão 99, assinatura `5f35dac1ed60aa642b0a0e3f3f85efa363ce838f76ce66993103fb2df676cbce`. Consulta nova de `identificar_instalacao_ficha`, **sem ler personagem**, confirmou a mesma URL, identidade, revisão 99 e assinatura. Não houve, nesta rodada, consulta nova ao Sites nem execução de `--verificar-publicacao`: portanto, a publicação não foi novamente homologada ponta a ponta. Candidata r100 é distinta e não substitui automaticamente r99.
- **Censo independente da matriz preexistente:** 39 identidades/tabelas distribuídas em fonte 01 = 3, 03 = 5, 05 = 1, 06 = 1, 07 = 4, 10 = 25; **405 linhas de níveis** na §38.3. Recomputados os quatro campos de cada linha a partir do perfil (`bom`, `medio`, `ruim` e boas resistências) declarado na §38.2: **405/405 linhas aritmeticamente coerentes; zero contradições internas detectadas**. Isto é contraprova da matriz publicada, **não** nova inspeção integral das imagens e **não** prova independente de cada célula perante o livro.
- **Amostra primária visual:** PDF físico 49 do *Livro do Jogador para Faerûn*, impresso 48, tabela 2–2, *Adepto das Sombras* (`ref-7861`), vista na página renderizada e confrontada com a §38.3. Nas dez linhas, BBA `+0,+1,+1,+2,+2,+3,+3,+4,+4,+5`, Fortitude e Reflexos `+0,+0,+1,+1,+1,+2,+2,+2,+3,+3`, Vontade `+2,+3,+3,+4,+4,+5,+5,+6,+6,+7`, coerentes com a matriz. A página também contém requisitos e conjuração, **não auditados normativamente nesta contraprova**. Texto extraído traz artefatos de OCR, de modo que a leitura visual é a referência para esse cotejo. Não houve divergência efetiva confirmada nesta amostra.
- **Aproveitamento e pendência:** a §38 já guarda as 39 localizações físicas e 405×4 campos com seu estado probatório; as **355 posições** são lacunas da leitura textual histórica, não erros mecânicos demonstrados. Das **579 identidades de talentos**, a §38.4 conserva 509 âncoras curtas e **70 ausências de comprovação lexical individual** (distribuição por fonte ali registrada). O levantamento anterior não preservou quais eram os 70 IDs. Sem a relação nominal e os offsets originais, não é legítimo inventar correspondências nem declarar 70 falhas específicas. Permanecem 70 pendências de rastreabilidade lexical, sem diagnóstico individual; `Complete Mage` não integra os dezesseis PDFs originais disponíveis. A avaliação dos pré-requisitos, efeitos, habilidades, exceções e interações permanece na fila da auditoria normativa.

**Resultado desta contraprova:** 39 tabelas/405 linhas recontadas e consistentes no documento, dez linhas de uma tabela confirmadas diretamente contra imagem, zero novas divergências numéricas demonstradas, 70 talentos ainda sem relação nominal comprovada. **Prontidão:** conferência quantitativa do recorte preservada; auditoria normativa integral **não homologável** com a rastreabilidade atual. Preservar distinções entre erro de OCR, nome traduzido/homônimo, falta de fonte e defeito efetivo. Os originais dos livros não foram modificados; a renderização local de amostra é descartável.

## 41. E1-F01 · retomada documental

**27/12/2026 · L01 · ordem exclusiva para diagnosticar a Etapa 1.** Campanha confirmada pelo UUID da entrada. GitHub main, leitura integral até §40 (blob c210578222757b8ad046bd98ecefedf35d38ff73); sem lote E1-F publicado nesse objeto. Configuração, três instrumentos operacionais, manifesto, retomada de direção, mandato e deliberações, FONTES, ACERVO-E-CÓPIAS e RC-001/002/003 consultados. Autorização documental do jogador, acesso administrativo confirmado; nenhuma mudança de política, saldo, ficha ou aplicativo. Não atribuir a uma deliberação sobre XP efeito sobre talentos ou regras oficiais.

**Escopo de revisão para todos os anexos.** Consulta nova: renatoemydio/Gerador-de-Campanha main `ea66fa73522a06647e676f69004dc1e9d9275c23`, diretório integracoes/ficha-2.0/site. Serviço de identidade consultado sem leitura de personagem: r99, mesma instalação, URL e SHA-256 `5f35dac1ed60aa642b0a0e3f3f85efa363ce838f76ce66993103fb2df676cbce`. Sites ativo, URL coincidente, versão 44, fonte 6a11c4df2cf11a77a2e5d6bc820f4ad97760ab74, ID de implantação da versão conferido com a publicação bem-sucedida. Manifesto confere. A r100 é candidata (§39.3), não o motor observado. O acesso Git por histórico falhou na negociação TLS; o conector forneceu objetos por revisão, não checkout completo. Não executei --verificar-publicacao: §34.2 permanece limite de certificação independente, não uma divergência de assinatura. Não usar este ensaio para autorizar implantação. O ZIP de regras da fonte corresponde ao hash exigido pelo worker; sobreposições de dist/motor em cópia isolada, sem dados pessoais. Evidência anterior da §33.1 mantida como histórica.

**Reconciliação.** 16/16 exemplares com SHA-256 igual ao índice. Reconciliação por chave da §33.8: 177 classes, 1.884 níveis. As chaves das 39 com cobertura textual parcial são exatamente as 39 da §38.3. Linhas sem salto de 1 ao máximo: 405; 50 já tinham sequência, 355 eram o complemento. A janela antiga não identifica a ordem das 50; para qualquer nível concreto vale a localização e as quatro células da §38.3, não uma nova marcação especulativa de 355 erros. Reutilizada a prova visual histórica, sem repetir as contas.

**Talentos.** Histórico 509/70 não contém IDs suficientes. Reconstrução separada: 113 do índice (dois também no básico), mais 452 da expansão e 14 da revisão 89, sem duplicidade de chave; 579 incluindo 1 molde oculto. Em 109 do Jogador a página impressa e o número físico podem diferir. A nova janela de ±2 obteve 496/83 (faltas: 02:41, 03:1, 10:36, 16:2, SR:2, CM:1). A chave bibliográfica corrente foi obtida do título do livro, sem forçar os totais da janela antiga. Segunda passagem: 429 J, 108 P, 31 F, 4 A e 5 V = 577 localizações, não 577 benefícios certificados. Duas outras identidades: molde interno recusado e sup-10331, Complete Mage p. 47, exemplar não encontrado nos PDFs, Biblioteca ou busca nominal no Drive. Há ficha bibliográfica e descrição de terceiros de Somatic Weaponry, não prova de edição integral. Na r99, dois predicados de 5 graduações, sem concluir daí o efeito em cada ato de conjuração.

**Conferência direta.** Livro do Mestre PDF 204, Familiar Aprimorado: aquisição de familiar, compatibilidade de tendência e patamar do conjurador, três verificações manuais. Cruzamento do mesmo cânone em 09:36 não autoriza trocar o texto de edição. PDF 195, Foco em Tatuagem: ingresso de Mago Vermelho e restrição da especialização. Livro do Jogador para Faerûn PDF 137: Roubo de Magia Aprimorado, leitura visual do título e de dois mínimos 40, foco épico e habilidade de roubar magia; o último requisito consta do texto, mas não dos quatro predicados em suplementos.json. Player’s Handbook II PDF 82 e 85: títulos Robilar’s Gambit e Wanderer’s Diplomacy quebrados pelo extrator. Preservados IDs, sem fundir homônimos. As páginas de Faerûn importam também pela distinção entre aquisição regional, de iniciado e épica.

**Contraprova funcional por identidade.** Na mesma base lógica, 1.158 aquisições em cópias novas do estado de referência (§33.4); com e sem motivo, mesmos 141 aceites, 436 recusas de requisito, 1 modelo negado e 1 desvio à progressão. Todos os 141 pares preservaram 2 escolhas com motivo e restaram com 1 sem motivo. Nenhuma indisponibilidade automática nessas 141 admissões. Prova funcional, não normativa.

**Retomada — Continue:** reler a última seção E1-F deste arquivo e anexos vinculados, verificar produção e revisão, continuar pelo primeiro objeto pendente. L01 concluído no censo, nova localização e ensaio; não declarar aprovação de efeitos. Segue E1-F02/L02: 177 perfis, ingresso, tabelas e vínculos de conjuração. Pendentes F03 condições e interações, F04 consolidação. Sem abrir etapa seguinte.

- [Talentos: 579 identidades e duas vias de aquisição](AUDITORIA-GERADOR-FICHAS-BLOCO-1-E-MOTOR-2026-12-22-TALENTOS.md) · commit 1292363337adf830d01d82bc921035cbe9879acd · blob f1ed483d1efa91f17aa710f2e3d7db1ecc3b0558.

## 42. E1-F02 · Classes e progressão

L02 · 27/12/2026 · r99 da §41, após 47b0d6e. Reconstituída a matriz após reinicialização local. Preservados os resultados exibidos dos ensaios isolados. 31 classes básicas ou de PdM e 146 de prestígio. Reutilizadas as provas de ingresso e multiclasse da §33.3. Ataque Poderoso reproduziu M-023 apenas em Algoz nesse controle. Dez classes expostas pelo conjunto histórico. As 73 admissões somente por confirmação não provam que os requisitos foram satisfeitos.

**Conforme no cálculo**. progressao.skills_for, catálogo limpo, sem classes anteriores, 44 perícias × 177 classes nos níveis 1 e 20. Em cada corte, 3.023 de 7.788 pares foram de classe. Custo 1 ou 2, máximo 4 ou 2 e 23 ou 11,5 respectivamente. Das 1.941 associações cadastradas, 1.817 nomes localizados perto da referência, com risco de homônimos e trechos vizinhos. edicao.caster_spaces, atributo de teste +10, nove canais, 160 linhas e 748 células disponíveis coincidiram com base mais bônus, sem bônus em zero. Ranger e Paladino usam metade a partir do quarto. INT 22, Mago 6, +1 só no nível de conjurador não abre o quarto círculo. +1 na progressão abriu dois espaços. Não atribuir o resultado sintético a Aelar.

**Implementação ausente, alta**. Em 40 classes de prestígio, 280 posições com avanço indicado sem vínculo automático em prestigio.py 309–338 e progressao.py 363–381. Inclui Lâmina Arcana, 01 PDF 69–70, níveis ímpares, e Adepto das Sombras, 10 PDF 49, dez níveis. Este último tem apenas confirmação genérica apesar de tendência, graduações, talentos e magia exigidos. class_planning devolveu magic nulo nos 60 níveis combinados dessas duas e de Adepto (03 PDF 111, base 3/1) e Duskblade (16 PDF 19–21, base 3/2), ambos sem canal próprio. A Lâmina tem talento adicional no 2º, mas bonus_at não oferece escolha. M-012, Bola de Fogo em canal de mago com armadura leve 20%, aviso de 20%, sem aviso para bardo ou sem gesto. Não há abatimento por classe nessa função. Conferir aplicação completa com a classe antes de inferir probabilidade final.

**Continue** pela E1-F03. Restam a validação semântica das listas, proficiências, concessões por nível, requisitos e exceções por identidade, incluindo os 124 nomes sem correspondência local. Não registrar essas tarefas abertas como indisponibilidade dos livros.

- [Classes e progressão](AUDITORIA-GERADOR-FICHAS-BLOCO-1-E-MOTOR-2026-12-22-CLASSES.md) · 02d8911b727d4803265a7bb7e4f380be235b2a57 · blob 29ac19e0b1ea01b68b0dbd9a62c3708928febebc.

## 43. E1-F03 · Magias e interações

L03 · 27/12/2026 · mesma r99 da §41. Marco anterior e65712b07c9fc019b058f483f366afcdd11d54bf. Complemento de proficiências das 31 básicas gravado e relido em de79e2b55af52422fc41709268b8dd6b625056df. O anexo da §42 agora discrimina armas, armaduras e escudos. A soma nominal de talentos da §33.4 fica retificada pela §41. Os dois registros básicos se sobrepõem ao índice e a revisão 89 tem 14 chaves.

**Magias.** União por ID, 611 do índice, das quais sete também nos básicos, mais 55 da expansão. Recuperados 604 arquivos individuais e 62 registros completos nos agregados. As 470 entradas de consulta ficam fora dos 666 processados. Ensaios em memória das funções da revisão com dependências mínimas e normalização equivalente. effective_spell, time_class, eligible e casting_review, agarrado, nível de teste 3, sem armadura. Foram 623 bloqueios na condição, duas durações de execução não classificadas (Lendas e Histórias e Muralha de Areia) e cinco componentes tratados como incertos (Milagre, Portal, Refúgio Seguro de Leomund e os dois Padrões abaixo). As 666 negativas para acelerar em via espontânea comum e 666 para dispensar voz de bardo passaram. As 87 permissões declaradas nos 55 suplementos passaram com a combinação indicada e falharam no círculo artificial 99. Falta provar exclusividade em círculos vizinhos. Faerûn PDF 104–106 e 116, conferidos Entender Mecanismo, Escudo Maior de Lathander, Espada e Martelo Maior e Possuir Animais, respectivamente 3, 7, 6 e 3.

**M-024 · Não conforme, média.** Livro do Jogador PDF 229, Componentes de Padrão Hipnótico e Padrão Prismático. Voz exclusiva do bardo. O cadastro preserva a condição, mas eligible em metamagia_basica.py 79–98 interpreta V isolado e habilita retirada de voz para Mago nos dois casos. Reproduzir também com Feiticeiro. O ensaio comprova a resposta do predicado, sem inferir consumo de espaço ou falha efetiva de lançamento.

**Talentos.** 2.260 respostas de acquisition nos 452 suplementos. 366 passaram os cinco controles, três apenas na primeira e quinta sondas, 18 regionais apenas na primeira e 65 épicos apenas no 21º. Reaproveitados 939 pares e a cadeia 13→12→13 da §33.4, além dos 1.158 fluxos da §41. M-014/015/021, §30, permanece falha de política extraordinária. Roubo de Magia Aprimorado e Aleijar demonstram cobertura insuficiente dos requisitos estruturados. As nove cláusulas manuais não são as nove identidades ausentes do dicionário.

**Continue** pela consolidação F04. Não há prova universal dos efeitos, das exceções de metamágica nem da recarga de todos os itens.

- [Magias e interações](AUDITORIA-GERADOR-FICHAS-BLOCO-1-E-MOTOR-2026-12-22-MAGIAS.md) · 0c9c914ed2f4bdd0a48814d675a13c7c2bdb144b · blob b77c1a8fc23a0f687ccacb5311385e77d77f2cef.

## 44. E1-F04 · Parecer C e marco de retomada

27/12/2026 · L04 · base r99 da §41. Registros centrais anteriores 47b0d6e, e65712b e 5146f33. Releitura integral em main dos três anexos e do central antes deste acréscimo. Classes em f93fd659b03200f42c30ac322850c5b16ee93801 após detalhamento das proficiências. Talentos e Magias conservam os blobs das §§41 e 43. Originais preservados. Ambiente reiniciado, pasta temporária anterior ausente, reconstrução final em memória. Nenhuma operação de mudança na coleção, personagem, implantação ou governança.

### 44.1 Escopo e revisão adversarial

|Bloco|Evidência reaproveitada e nova|Limite de encerramento|
|---|---|---|
|1A|§§32.2, 33.3, 38, 42. 177 classes, 1.884 níveis, 190 combinações, 40 tabelas com 280 avanços identificados|Classificação normativa parcial. Validar especializações, requisitos regionais, religiosos e raciais, proficiências e 1.340 ocorrências de habilidades inclusive exceções. Não inferir que as demais classes dispensam avanço.|
|1B|§§27–28, 32.2–3, 33.5. 21 listas iterativas, 320 ataques, 126 variações de força, quatro críticos. M-010 reproduzido|Faltam confirmação integrada do crítico, modificadores condicionais, munição e rolagem em cada configuração de mãos.|
|1C|§§10, 32, 33.5, 42. 50 modificadores, 10 cenários de PV, 116 de CA, 320 de iniciativa e 320 de resistência, 168 mitigações e 168 reduções|Distinguir deslocamento sob carga e condições, imunidade, duração, expiração e aplicação no comando. Rever medo e exceções.|
|1D|§§32–33. 234 limites, recipientes, órbita, preços e 16 combinações de bônus|Fechar ocupação de espaços, tesouro, transferência, consumíveis, saldos e reabertura conjunta. Quatro cenários tipográficos da §39.3 têm suporte indireto para r99.|
|1E|§§33, 41–43. 579 registros de talento, 666 magias, nove canais próprios, 87 permissões|Distinguir benefícios efetivos de elegibilidade. Restam origem dos efeitos por ID, nove predicados manuais, exceções dos PDFs 16 p.61 e 07 p.88, domínios vizinhos, recarga diária e gasto de pergaminho, varinha, cajado e armazenamento.|
|1F|§§33–39, 41–44. Identidade, versão, integridade e cobertura reconciliadas até este lote|Diagnóstico aberto. Verificador integral da publicação e fechamento das lacunas acima pendentes.|

O script de tipografia, index.html e sete folhas de estilo têm os mesmos blobs entre ea66fa7 e c4ae1dc. ficha.js diverge, mas a marca exigida pelo teste está nos dois. A prova de CI vale para o recorte de tipografia. Chromium local continuou sem binário. A certificação por histórico Git continua separada. O resultado anterior de 34 scripts da r89 não substitui 32 favoráveis, cinco falhas Python e uma execução local impedida entre 38 da r99. As duas contagens desatualizadas, Bordão, Cinto de Muitos Bolsos e peso zero (§33.2) requerem testes alinhados aos contratos atuais. M-022 resolvido. Um teto de XP eliminado na candidata não constitui publicação ou suporte épico. Não há fundamento para reabrir as decisões de XP ou de talentos. A hipótese de Ranger residual concedendo espaços permanece sem prova. Os 124 nomes sem ocorrência local são associações, não 124 classes ou erros.

### 44.2 Contagem por controle e fila consolidada

A unidade abaixo é o controle agrupado identificado, sem somar exposições, entradas, níveis e execuções. São 17 controles classificados. Permanecem fora da contagem os aspectos ainda sem conclusão da §44.1. Não há total definitivo por objeto.

|ID|Classificação|Resultado, gravidade e dependência|
|---|---|---|
|C1|Conforme|Somas e arredondamento internos §33.3|
|C2|Conforme|Custo e limite nas duas fronteiras §42|
|C3|Conforme|Espaços e bônus sobre tabelas declaradas §42|
|C4|Conforme|Integridade de referência e processamento de 666 magias §43|
|C5|Conforme|87 pares nas listas suplementares §43|
|N1|Não conforme|Alta, M-023, tipo incorreto no ingresso. Prioridade 1 antes de validar combinações.|
|N2|Não conforme|Alta, M-010, duas espadas +12 em vez de +14 sob condições da §32.3. Prioridade 1.|
|N3|Não conforme|Alta, M-014/015/021, motivo, bloqueio e efeitos da aquisição extraordinária §30. Prioridade 1.|
|N4|Não conforme|Alta, M-019, teto residual na r99 fora da exceção de campanha, §35. Não duplicar trabalho da candidata. Prioridade 1.|
|N5|Não conforme|Média, M-018, projeção de apavorado §33.5. Prioridade 2.|
|N6|Não conforme|Média, M-024, voz por classe §43. Prioridade 2.|
|I1|Implementação ausente|Alta, M-001/017 e canais próprios §42. Prioridade 1 antes de reavaliar INT e NC.|
|I2|Implementação ausente|Alta, M-002, verificação individual do ingresso da Lâmina §32.2. Preservar atestados narrativos. Prioridade 1.|
|I3|Implementação ausente|Alta, M-019, avanço ao 21º §33.5, independente do crédito. Prioridade 2.|
|D1|Limitação documental|Complete Mage p.47, Armamento Somático, falta original autorizado com contexto.|
|T1|Limitação técnica|Verificação histórica integral §34.2, recuperar checkout completo no ambiente habilitado.|
|T2|Limitação técnica|Reexecução local do Chromium, evidência indireta delimitada acima.|

Cinco conformes, seis não conformes, três implementações ausentes, zero novas decisões mecânicas, uma limitação documental, duas técnicas e zero não aplicáveis nesta amostra de controles. Sete problemas de gravidade alta e dois média. A fila N1–N6 e I1–I3 cobre somente os controles classificados. M-003, M-009, M-012 e talento adicional de Lâmina 2 exigem confronto integrado, sem excluir as demais entradas anteriores. O parecer C decorre da cobertura incompleta. A existência de defeitos por si só permitiria concluir o diagnóstico.

**Continue** pela primeira lacuna da §44.1, usando os anexos por ID e a revisão confirmada, sem repetir o censo. Em 1A começar por ref-253, ref-7861, ref-2383 e ref-9900. Confrontar as condições e concessões nível a nível, separar o caso de conflito texto/tabela, registrar novas provas e seguir 1B–1F. Conservar a etapa 1 aberta. Nenhuma aprovação, implementação ou autorização para etapa 2 decorre deste parecer.

## 45. E1-F02 · L05 · quatro classes prioritárias

27/12/2026 · recuperação de 12cc9c7, blob b4f8aaf8fa0dbd9f087d8f049094eb1b50468760. Mesma base r99 ea66fa7 de §41. complementos.json em main ainda coincide com a revisão. Releitura direta de 60 níveis nos quatro perfis contra o ensaio class_planning nulo de §42. Reutilizadas as quatro colunas aritméticas já verificadas. As letras C, NC e IA designam conforme, não conforme e implementação ausente apenas no campo examinado.

**ref-253 · Lâmina Arcana · 01 PDF 69–70, tabela 2–25.** C no d8, 2 + INT, seis perícias, sem proficiências novas, BBA +4. IA na aferição individual de seis graduações arcanas, armas simples e comuns, todas as armaduras, magia arcana de segundo círculo e vitória usando apenas armas sem auxílio mágico. A última pede atestado específico. Nos níveis 1/3/5/7/9 a redução é de 10/15/20/25/30 pontos percentuais e há avanço arcano em cada um. A grafia “folha” em 1/5/7 também consta na tabela extraída. Usar a prosa para interpretar falha. No 2º, a escolha entre talento de guerreiro e metamágico não existe em bonus_at. Nos níveis 4/6/8 há 3/4/5 usos diários. O 10º permite dois efeitos ordenados por dois usos e duas ações de movimento. A descrição da classe não comprova o débito, a descarga no golpe ou a expiração em oito horas. Preservar M-012 para ensaio integrado.

**ref-7861 · Adepto das Sombras · 10 PDF 49–50, tabela 2–2.** C no d4, 2 + INT, oito perícias e ausência de proficiência adicional. IA na individualização de tendência não boa, duas graduações mínimas de 8 (Conhecimento arcano e Identificar Magia), Magia da Trama de Sombras, outro metamágico e magia arcana ou divina de terceiro círculo. Em todos os níveis há avanço anterior, inclusive o 5º sem poder novo. A prosa confirma a escolha entre classes elegíveis. NC alta em features. O cadastro só resume o 1º, que concede Magia Traiçoeira, Perniciosa e Tenaz se faltarem. Faltam oito níveis com concessão. 2º visão na penumbra se ausente, 3º/6º/9º defesa profana +1/+2/+3 contra encantamento, ilusão, necromancia e escuridão, 4º/8º escudo e aperfeiçoamento, 7º visão no escuro e andar nas sombras uma vez ao dia, 10º cópia diária. Escudo inicial de +4, camuflagem de 20%, duração diária fracionável por nível de conjurador.

**ref-2383 · Adepto · 03 PDF 111–112, tabela 4–2.** C em d6, 2 + INT com multiplicação inicial, oito perícias, armas simples, nenhuma armadura ou escudo, familiar no 2º. IA alta no canal divino preparado por SAB. Círculos 0 e 1 desde 1º. Círculos 2/3/4/5 iniciam com zero nos níveis 4/8/12/16 e dependem do bônus. A base positiva começa em 5/9/13/17. Do 1º ao 20º nenhum planejamento automático. Controle final 3/3/3/3/3/2 antes de bônus.

**ref-9900 · Duskblade · 16 PDF 19–21, tabela 1–3.** C em d8, dez perícias, 2 + INT, escudos exceto corpo. NC alta na proficiência. A classe permite todas as armaduras, mas o cadastro limita a leves e médias. A dispensa de falha só vale para suas próprias magias, com armadura e escudo leves no 1º, armadura média no 4º e escudo pesado no 7º. Falta Armored Mage no 1º em features. No 13º o 6 anexado ao nome da canalização é o número de espaços de círculo zero. Demais marcos presentes como rótulos. Sintonia no 1º, Combat Casting no 2º, canalização no 3º e ataque total no 13º, aceleração 1–4/dia em 5/10/15/20 e poder +2 a +5 em 6/11/16/18. Sem concessão especial nova em 8/9/12/14/17/19. IA no canal arcano espontâneo por INT nos vinte níveis. Conhece inicialmente dois truques mais bônus de INT e duas de primeiro, acrescenta uma por nível subsequente, troca facultativa nos ímpares desde o 5º. Base diária 3/2 até 6/10/10/10/8/6, novos círculos em 5/9/13/17.

**Retomada**. Acrescentar as duas divergências de cadastro à fila de §44, sem duplicar a falta de canal. Prosseguir com 1B–1F, preservar as 173 demais identidades para confronto semântico e as interações não ensaiadas acima.

## 46. E1-F03/F04 · L06 · combate, condições e recursos

27/12/2026 · r99 ea66fa7 · após 4a5247297facf9e87ebbb15aaf98f14621d9da2a. Ensaios isolados em memória com as funções da revisão. Dependências externas substituídas por valores controlados. Nenhuma escrita na ficha. Delimitação importante para 1F, pois as saídas provam os contratos locais, sem persistência no servidor.

**1B/1C · M-018 · retificação de gravidade para alta.** Livro do Mestre PDF 299 e 304. Apavorado só admite fuga e, sem saída, encolher-se. O erro relevante é deixar uma sequência ordinária utilizável na projeção. Aplicar apenas −2 não resolve. Em condicoes.active_conditions, blocked_action e attack_context, sujeito vivo, 10 PV e zero dano não letal, três sequências iniciais +12/+7 para espada, besta leve e arco. Seis estados, 18 saídas. Sem condição as três foram conservadas. Caído produziu +8/+3, +12/+7 e bloqueado, respectivamente. Aterrorizado e paralisado bloquearam as três. Apavorado deixou as três intactas. Assustado manteve o vetor recebido nesta função, que recebe a penalidade do cálculo anterior (§33.5). A sonda não testa a execução de ataques reais. A interface ficha.js mostra ameaça, multiplicador e efeitos de crítico. Continua faltando comprovar o fluxo inteiro da rolagem até a confirmação.

**1D · consumables.exhausted e inventario_carga.Mass.** Entradas de saldo (1,1), (0,1), (0,0), quantidade igual ao primeiro valor. Varinha comum e cajado sem expiração não foram retirados pelo predicado. Varinha marcada para esgotar e poção esgotaram nas duas últimas situações. Pergaminho de duas inscrições só esgotou na última. São quinze resultados de elegibilidade, sem provar reposição diária nem aposentadoria persistida. Massa conhecida de 5/2 mais parcela desconhecida multiplicada por 0 ou 1 resultou em 5/2 ou total desconhecido. C no tratamento desses dois limites.

**1E · 55 suplementos.** Ampliado o controle C5, sem somar as sondas do lote anterior. Para cada uma das 87 vias de suplementos.permitted, círculos 0 a 9 com e sem classe válida, domínio ou concessão. 1.740 respostas, 87 permissões e 1.653 recusas, zero diferenças em relação à tabela codificada. A comparação incluiu a eventual permissão independente de clérigo. C no roteamento interno.

**1D/1E · nove modelos com spellStorage.** specifications, storage_rule, validate_contents, spell_cost e spell_row sobre data.equipment do acervo. Por modelo, dez círculos isolados e cem pares ordenados de 0 a 9. Custo mínimo codificado 1. Confronto com quantidade, círculo mínimo e capacidade da regra usada na carga. Total 990, zero discrepâncias nesse recorte. Livro do Mestre PDF 228, 233–235 e 266. Capacidades 3/5/10 dos anéis e limite de uma magia de 1º–6º no anel de contramágica conferidos.

|Modelo|Aceita|Recusa|Diferença|
|---|---:|---:|---:|
|Cordas de Armazenar Magia|25|85|0|
|Ring of Greater Counterspells|6|104|0|
|Faervian|4|106|0|
|Pedra-Manto de Vhyridaan|12|98|0|
|Anel de contramágica|6|104|0|
|Anel de armazenar magias (menor)|12|98|0|
|Anel de armazenar magias|25|85|0|
|Anel de armazenar magias (maior)|74|36|0|
|Pedra iônica, prisma roxo brilhante|12|98|0|

**M-025 · alta · controle incompleto da arma.** Faervian, Jogador para Faerûn PDF 122, propriedade Armazenar Magias. O Livro do Mestre PDF 228 exige execução de uma ação e liberação opcional após golpe que cause dano. No comando isolado, Abençoar Água, círculo 1, NC 1, tempo de um minuto no cadastro, foi aceita com confirmed verdadeiro. A entrada só representa nome, círculo e NC. A liberação com triggerConfirmed falso também retirou a magia. O ramo counter rejeita falso nos dois anéis de contramágica. Nos nove modelos houve descarga com verdadeiro e rejeição da reaplicação da mesma chave. Mock de disponibilidade positiva, cópia de estado, registro de atividade inerte e validação limitada a validate_contents. A interface envia verdadeiro na liberação e exibe aviso. Não se comprovou uso indevido pela interface. Distinguir atestado de mesa, advertência da §30 e validação do evento. A hipótese de conflito de capacidade com regra dupla artificial foi descartada para os nove modelos reais.

**1F · Continue.** Conservar C. A lista da §44 é histórica. Acrescentar as divergências da §45 e M-025 e reclassificar M-018 sem contar novamente. Restam as demais classes, os benefícios individuais, testes de interface, persistência, duração, tesouro e reposição. Não houve modificação do motor ou da instalação.

## 47. E1-F02 · L07 · habilidades por nível e ingresso cruzado

Após 6613c5dc4c256fcc6ac1565f0b5e3653c515507a, mesma base. Confronto novo da coluna Especial. O leitor exigiu título da classe e sequência completa dos níveis com quatro campos numéricos, sem recalcular BBA e resistências. Localizou 132 tabelas com 1.462 linhas. As demais 45 continuam com a prova aritmética anterior e precisam de leitura específica da coluna Especial. A janela de leitura por identidade do anexo CLASSES deve se estender à página da tabela indicada abaixo.

**M-026 · NC alta · concessões ausentes de features**. 35 níveis com entrada nominal ausente em cinco perfis. Foram 32 níveis internos e três últimos níveis verificados separadamente, excluindo nomes capturados da prosa seguinte. O que se prova é a lacuna do quadro de habilidades por nível lido por class_planning e project_rules. Eventual efeito codificado por outro caminho exige contraprova própria.

- ref-157, Dervixe, 01 PDF 47, tabela 2–14. Dez níveis vazios. Dança nos ímpares de 1 a 5 usos, evolução de CA em 1/5/9 e movimento em 2/5/8. Faltam também maestria e lâminas no 1º, Ataque em Movimento no 3º, dança da morte no 4º, reação no 6º, aparar no 7º, dança incansável no 9º e milhares de cortes no 10º. BBA +5 estruturado, talentos e perícias em atestado. A prosa de CA deixa dúvida sobre armadura leve ao descrever concessão e perda.
- ref-5503, Ninja, 06 PDF 22–23, tabela 1–4. Vinte níveis vazios. Proficiências conferem. Sem armadura, observar SAB, carga e escudo. Bônus de CA em 5/10/15/20. Ataque súbito nos ímpares de 1d6 a 10d6. Nos pares de 2 a 20, respectivamente, passo invisível, salto, acrobacia e esquiva, ataque fantasma, passo etéreo, acrobacia e evasão, mente, visão, esquiva maior e caminhada. Acrescentar chi e armadilhas em 1, veneno em 3/9, escalada em 7.
- ref-62, Batedor Halfling, 01 PDF 25. Faltam evasão em 7, ataque total montado em 8 e inversão montada em 10. Os níveis 6 e 9 sem poder nessa coluna são controles negativos.
- ref-300, Mestre da Mão Invisível, 01 PDF 81. Faltam nível de conjurador aprimorado e telecinésia versátil em 1. Voo também não consta junto da melhoria no 4º.
- ref-4942, Arcanamaca de Suel, 05 PDF 28. Falta Magias Prolongadas no 3º e a linha do 1º omite Magias Tenazes. Progressão própria com 1 espaço inicial e 4/4/3/3/2 no 10º. Sem canal em BOOK_CASTING.

**M-027 · NC alta · Ninja e Trapaceiro Arcano**. 06 PDF 23, quadro Ataque Súbito e Ataque Furtivo. A equivalência para requisitos de dados é expressa. prestigio.requirement_state, condição sneakAttack de arcane-trickster, mínimo 2d6. Com lista de talentos vazia, simulador de base_classes e níveis 1/2/3/4, classe-ladino deu falso/falso/verdadeiro/verdadeiro. classe-ref-5503 e ref-5503 deram quatro falsos cada. Os dois formatos testam a identidade, não duplicam o defeito. A fórmula soma somente ladino, assassino, algoz e trapaceiro arcano antes de procurar habilidade de nome furtivo. A falha independe da lista vazia de features. Não presume cumprimento dos demais requisitos.

**ref-6233 · controle de edição.** 07 PDF 74–75. Neste exemplar tanto a tabela 2–23 quanto a prosa de conjuração indicam avanço arcano em todos os níveis. Nenhum conflito demonstrado nesse ponto. A referência a servos de Pelor no parágrafo de proficiência exige cautela. O cadastro omite Ordem em 7 e detectar pensamentos em 10. Conhecimento genérico no registro exige testar o custo de especializações distintas de arcano e planos. O atestado não explicita o templo. Acesso às magias de clérigo no 10º não concede espaços adicionais.

**Fila nominal de linhas parciais.** 109 casos em 55 identidades. Em níveis anteriores ao último, após excluir a progressão de magia reconhecível e partes numéricas, o texto cadastrado normalizado é prefixo da célula e sobram ao menos quatro caracteres. Essa condição também detecta qualificadores e colunas vizinhas. Não convertê-la em 109 defeitos. Exemplo confirmado, Wu Jen 1, 05 PDF 20, talento adicional ausente junto de espírito vigilante. Examinar cada indicação contra a prosa.

|ID e classe|Livro/PDF|Níveis|
|---|---|---|
|ref-45 · Assassino do Oculto|01/20|2, 4|
|ref-122 · Cavaleiro do Dragão Púrpura (Guerreiro)|01/39|4|
|ref-76 · Caçador da Floresta Sombria|01/28|4, 5, 7|
|ref-148 · Chantre de Guerra|01/44|1|
|ref-177 · Esmagador|01/51|1, 3|
|ref-185 · Espião Mental|01/53|1|
|ref-195 · Gigante Atirador|01/54|1|
|ref-232 · Justiciar|01/64|2, 3|
|ref-264 · Lâmina Invisível|01/71|1, 3|
|ref-300 · Mestre da Mão Invisível|01/81|2|
|ref-281 · Mestre do Arremesso|01/77|1|
|ref-310 · Metamorfo de Guerra|01/84|1|
|ref-319 · Monge Tatuado|01/86|1|
|ref-321 · Olho de Gruumsh|01/89|1|
|ref-19 · Samurai|01/16|11, 16|
|ref-4928 · Acólito da Pele|05/23|1, 5|
|ref-4942 · Arcanamaca de Suel|05/28|1|
|ref-4957 · Discípulo da Estrela Verde|05/30|1, 2|
|ref-4969 · Dominador|05/33|2, 6, 8|
|ref-4977 · Espiral do Destino|05/37|4|
|ref-4987 · Exobiólogo|05/39|1|
|ref-5013 · Guia dos Viajantes|05/43|1|
|ref-5019 · Iniciado dos Sete Véus|05/47|1, 2, 6|
|ref-4916 · Mago da Guerra|05/15|1|
|ref-5027 · Mago da Ordem Arcana|05/52|1|
|ref-5043 · Mestre Transmogrificador|05/58|1|
|ref-5056 · Peregrino da Canção|05/61|1, 2, 4, 5, 7|
|ref-5070 · Punho Iluminado|05/65|1|
|ref-5076 · Sábio Elemental|05/68|1|
|ref-5094 · Taumaturgo|05/71|1|
|ref-4920 · Wu Jen|05/20|1|
|ref-5530 · Cão de Caça|06/31|2, 3, 4, 5, 6, 9|
|ref-5565 · Exemplar|06/39|1, 2, 4, 8|
|ref-5583 · Explorador de Masmorras|06/41|1, 3|
|ref-5592 · Fantasma Homicida|06/44|6, 7|
|ref-5596 · Infiltrador Noturno|06/46|1, 4, 5, 6, 7, 8, 9|
|ref-5606 · Inquisidor da Luz|06/49|1, 2, 7|
|ref-5618 · Ladrão Acrobata|06/55|1, 2, 3, 4|
|ref-5624 · Lirista Fochlucano|06/59|1|
|ref-5658 · Mestre das Feras|06/71|1, 4, 7|
|ref-5673 · Metamorfo das Adagas Místicas|06/74|1, 2|
|ref-5693 · Predador das Montanhas|06/84|4, 6, 8|
|ref-5709 · Valentão|06/89|3|
|ref-5714 · Vendaval|06/91|3|
|ref-5728 · Virtuoso|06/98|1|
|ref-6065 · Corruptor|07/27|3, 4, 5, 6, 8, 9|
|ref-6078 · Devoto da Guerra|07/33|1|
|ref-6091 · Discípulo do Vácuo|07/34|9, 12|
|ref-6099 · Entropomante|07/37|5|
|ref-6108 · Evangelista|07/39|1, 3|
|ref-6140 · Geomante|07/46|2, 6|
|ref-6167 · Libertador Sagrado|07/56|1, 4|
|ref-6226 · Senhor das Tempestades|07/73|1, 6, 9|
|ref-6233 · Serviçal do Arco-Íris|07/74|7|
|ref-6032 · Shugenja|07/15|1|

**Continue** por essas linhas e pelas tabelas restantes (ref-140, ref-288, ref-348, monge, dwarven-defender, thaumaturgist, mystic-theurge, ref-5031, ref-5638, ref-5647, ref-5663, ref-5683, ref-5696, ref-6056, ref-6172, ref-6026, ref-6201, ref-6237, ref-6244, ref-6036, ref-7861, ref-7863, ref-7864, ref-7866, ref-8177, ref-7867, ref-8174, ref-7865, ref-8178, ref-7868, ref-7869, ref-7870, ref-8179, ref-7871, ref-7873, ref-7874, ref-7875, ref-8168, ref-7877, ref-7878, ref-7879, ref-7880, ref-7881, ref-8181, ref-8182). Para ref-7861 aproveitar §45. Manter a distinção entre campo ausente, efeito automatizado e cobertura não comprovada. Fila de correção somente documental. Parecer C mantido.

## 48. E1-F02/F04 · L08 · resolução das 109 linhas e canais próprios

27/12/2026 · após 9c2d07b3ab1d5a1913a2e7bdbf36741bbb427446 · r99 da §41. Confronto individual das linhas da §47 com features. Notação abaixo usa sufixo de ref- seguido do nível. Cada posição ocorre uma vez. O resultado é de fidelidade da descrição por nível. É preciso verificar separadamente se outra função executa o benefício.

- **O · 63 não conformes**. Uma concessão, restrição ou efeito adicional na mesma linha desaparece do registro. Inclui a falta de Ordem em Serviçal 7, que já estava identificada. 177/1, 177/3, 185/1, 232/3, 264/1, 264/3, 319/1, 321/1, 4928/1, 4928/5, 4942/1, 4957/1, 4969/2, 4969/6, 4977/4, 4987/1, 5013/1, 5019/1, 5019/2, 5019/6, 4916/1, 5027/1, 5043/1, 5070/1, 5076/1, 5094/1, 4920/1, 5530/2, 5530/3, 5530/4, 5530/5, 5530/6, 5565/8, 5583/1, 5596/1, 5596/4, 5596/6, 5596/7, 5606/1, 5606/2, 5606/7, 5618/1, 5618/2, 5618/3, 5618/4, 5624/1, 5658/1, 5673/1, 5673/2, 5709/3, 5714/3, 6078/1, 6091/12, 6099/5, 6140/2, 6140/6, 6167/1, 6167/4, 6226/1, 6226/6, 6226/9, 6233/7, 6032/1.
- **Q · 41 não conformes**. Nome interrompido, variante, graduação, alcance, quantidade ou frequência perdidos. Entre os casos estão Samurai 11/16 e Mestre das Feras 4/7, cujos rótulos atuais não distinguem o avanço. 45/2, 45/4, 122/4, 76/4, 76/5, 76/7, 148/1, 195/1, 232/2, 300/2, 281/1, 310/1, 19/11, 19/16, 4957/2, 4969/8, 5530/9, 5565/1, 5565/2, 5565/4, 5583/3, 5592/6, 5592/7, 5596/5, 5596/8, 5596/9, 5658/4, 5658/7, 5693/4, 5693/6, 5693/8, 5728/1, 6065/3, 6065/4, 6065/5, 6065/6, 6065/8, 6065/9, 6091/9, 6108/1, 6108/3.
- **M · 2 não conformes na coluna Especial**. 5056/1, 5056/4. Peregrino da Canção, 05 PDF 61. No primeiro falta a música de peregrino, no quarto falta o bônus de +2 nas resistências. A canção específica aparece em outra coluna.
- **X · 3 não aplicáveis à comparação de Especial**. 5056/2, 5056/5, 5056/7. A sobra pertence integralmente à coluna Música de Peregrino. Retirar estas três suspeitas da contagem de truncamento. A auditoria de aquisições dessa coluna permanece necessária.

Portanto 106 divergências de descrição, três falsos positivos na busca por prefixo. Não somar esses números aos problemas agrupados da §44. Casos mais sensíveis envolvem habilidades perdidas, como metamagia de Wu Jen, forma selvagem e bônus de deslocamento. Para efeito de prioridade, tratar O e M como alta quando a aquisição depende da linha, Q como média até comprovar impacto numérico. A observação não autoriza transcrever em massa o texto dos livros.

### 48.1 Conjuração própria · ampliação de I1

Confrontadas 21 tabelas com progressão própria, abrangendo 310 níveis de classe, inclusive níveis sem espaços. Nenhum desses IDs figura entre as nove chaves BOOK_CASTING de edicao.py 524–533. As classes básicas dependem de casting, as de prestígio com canal nativo estão limitadas aos dois mapeamentos de progressao.class_planning. Nenhum dos 21 contém casting. **Implementação ausente no planejamento automático**. O achado não implica que todos os níveis concedam espaço nem exclui uma ficha com canal manual. Estes IDs são distintos dos 40 da §42. Adepto, Duskblade e Arcanamaca já estavam diagnosticados e estão dentro dos 21.

|ID|Classe|Livro/PDF da tabela|Níveis examinados no perfil|
|---|---|---|---:|
|ref-118|Cavaleiro do Cálice|01/37|10|
|ref-84|Caçador dos Mortos|01/31|10|
|ref-5|Lâmina Maldita|01/13|20|
|ref-2383|Adepto|03/111|20|
|ref-4939|Acorde Sublime|05/26|10|
|ref-4942|Arcanamaca de Suel|05/28|10|
|ref-4916|Mago da Guerra|05/15|20|
|ref-4920|Wu Jen|05/20|20|
|ref-5488|Ladrão Arcano|06/18|20|
|ref-5718|Vigilante|06/94|10|
|ref-6065|Corruptor|07/27|10|
|ref-6071|Cruzado Divino|07/30|10|
|ref-6167|Libertador Sagrado|07/56|10|
|ref-6192|Perseguidor Consagrado|07/63|10|
|ref-6213|Sacerdote Ur|07/67|10|
|ref-6223|Saqueador de Templos de Olidammara|07/70|10|
|ref-6032|Shugenja|07/15|20|
|ref-9874|Beguiler|16/7|20|
|ref-9900|Duskblade|16/21|20|
|ref-6026|Privilegiado|07/10|20|
|ref-6036|Xamã Espiritual|07/19|20|

Em 07 PDF 15 a tabela 1–3 de Shugenja tem círculos 0–9 e base 5/3 no primeiro nível. Em 07 PDF 10 a tabela 1–1 de Privilegiado inicia em 5/3. Em 07 PDF 19 a tabela 1–5 do Xamã Espiritual inicia em 3/2. As duas últimas tabelas estavam fora das 132 do leitor estrito. Para Acorde Sublime preservar a numeração própria de círculos. A comparação com a inexistência de canal determina a lacuna de integração, sem certificar todas as células de magia de cada livro.

**Continue** pela conferência das demais colunas e das 45 tabelas da §47 com reaproveitamento das leituras já resolvidas. Permanecem pendentes efeitos e circunstâncias de uso, inclusive controles integrados das §§44–46. Parecer C. Nenhuma publicação de aplicativo ou alteração mecânica.

## 49. Publicação efetiva da r100 · Sites 45 · 27/12/2026

**Base operacional da Etapa 1: r100, versão Sites 45. Parecer C; Etapa 1 aberta.** Autorização expressa de Renato em 27/12/2026 para publicação integral da candidata homologada de XP na instalação existente e para os registros e verificações correspondentes. Não abrange outras correções. Este ato sucede as §§34–39.3 e 40–48 sem apagar os resultados históricos. A aprovação técnica dos 12 controles de XP (§§37.2 e 39.3) e sua publicação não homologam o motor integral, não encerram a auditoria, não iniciam as Etapas 2 ou 3 nem autorizam uma sessão.

### 49.1 Origem, entrega e confirmação

- Projeto documental O Trono das Cinco Chamas, entrada operacional e perfil vigente, ramo main, corte anterior `dcf4b85916a8e55e8c1da6ec4a150f5f818f5047`. Instalação de origem vinculada, mesma URL, mesmo proprietário e contrato de conta 1: https://gerador-de-fichas-2.renatoemydio.chatgpt.site. Conferência por GitHub, Gerador de Fichas e Sites. O controle de acesso continuou privativo do proprietário; não houve mudança de audiência.
- **Antes:** GitHub main `ea66fa73522a06647e676f69004dc1e9d9275c23`, fonte `a875bf1fab1ac2849277dbc2aac7c1c2e525fa31`, árvore `f6797a24e7e7cfefe91194472514fbeb37ceba61`, fonte Sites `6a11c4df2cf11a77a2e5d6bc820f4ad97760ab74`, r99 / v44, assinatura da aplicação `5f35dac1ed60aa642b0a0e3f3f85efa363ce838f76ce66993103fb2df676cbce`. Releitura de versão e implantação bem-sucedida, identificação ao vivo e compilação. Versão 44 com arquivo salvo e histórico Git confirmado, apta a reimplantação no próprio projeto se necessário. Sem restauração destrutiva nem novo pacote histórico permanente.
- **Escopo imutável:** ramo `ajuste/ficha-xp-integral-r100`, candidata `c4ae1dc9de2f6f6f200ff62f04d4a14c15413a3c`, dois commits adiante e nenhum atrás. Fonte `b2caf7a165ebf258842462b1b9ba12a96ce15062`, árvore `df99c7e816b93f3ee330be393f7dd5c612cfc85b`. Nas diferenças com a base: 14 arquivos, 11 na ficha (6 em dist, 5 em testes); demais: manifesto, controle da coleção e integração. Sem o fluxo de CI auxiliar. Reconsultadas origem, implantação, versão e ponta dos ramos. Avanço direto protegido de main à candidata, sem força, com releitura. Nenhuma implementação adicional.
- **Preparação e implantação:** fonte v44 recuperada no projeto existente. Cortes seletivos do Gerador com árvores recursivas completas e histórico Git necessário, sem clone integral do repositório privado. Conferência por objetos Git, Node 24, Python 3.12, verificador de publicação r99/v44, verificação da base candidata e preparação oficial com `--atualizar-conta`. Configurações equivalentes exceto revisão; o preparador reformatou o JSON, por isso foi empacotada a árvore exata homologada após conferir a igualdade semântica e a assinatura portátil. Mesma configuração do projeto e de armazenamento. Compilação e conferência da assinatura no empacotamento. Fonte Sites relida `6914d3d5e7e08bafbb78ab2f6d14cfa46f93e988`; árvore Git integral idêntica à da ficha no Gerador. Versão 45 salva no mesmo Site e ativada para a audiência existente. Identificador de versão `appgprj_6b12f3b1c5b081919b2becf8804d763f~appgver_4b01a32611d081918420a79dac4ea152`; implantação `appgdep_6b316973a4d48191931094dfc5f963fc`, tipo `publish`, estado `succeeded`, confirmação 2026-12-27 19:39:54 UTC.
- **Resultado ativo:** r100. SHA-256 do aplicativo compilado, manifesto e identificação ao vivo: `5b28813aee9c198c637fb472e5bb01f0dfef669285ba68916d280e7c0bfca6f5`. Fonte distribuível `d8a51ab32b7632a0e01c200ca813ef02e1640309327323dacb37f16dffc3a217`; portátil `ee3ab5531a15b96b1e93fcad2efbc9993ad7a123ec277e4f056eb6f6f8d4946e`. O identificador do pacote salvo no Sites é distinto da impressão da aplicação. Releitura da versão, publicação, endereço, conta, controle de acesso, conexão, revisão e assinatura. A v44 permaneceu disponível. Não foi necessário reverter.
- **Sincronização:** [Gerador main no fechamento](https://github.com/renatoemydio/Gerador-de-Campanha/commit/eaee73dd699931cd4e8d37aad7270a3b0a689891) `eaee73dd699931cd4e8d37aad7270a3b0a689891`, apenas [BASE-COLECAO.json](https://github.com/renatoemydio/Gerador-de-Campanha/blob/eaee73dd699931cd4e8d37aad7270a3b0a689891/integracoes/ficha-2.0/BASE-COLECAO.json) (blob `b543df9236160c8dac722a5724a2fb8493be09e4`) e [instruções de integração](https://github.com/renatoemydio/Gerador-de-Campanha/blob/eaee73dd699931cd4e8d37aad7270a3b0a689891/documentacao/Integracao-Ficha-2.0.md) (blob `bf3ba1f4ab7fedc35b6e76f161027ba225b6c7e4`). Ambos relidos no ramo e comparados integralmente. Objetos, árvore e pai conferidos. `--sincronizar-base` sem diferença residual no manifesto, coleção 6/6, `--verificar-publicacao` após novas consultas, sem reutilizar o recibo da origem: revisão 100, publicação 45, árvore e commit de fonte acima. A última modificação da subpasta é a fonte, não o commit documental.

### 49.2 Controles da entrega e preservação

- **Produção, somente consulta.** Mesma instalação, política de acesso, conexão e ambiente da implantação; hospedagem, banco, arquivos, worker e migrações sem mudança no código de infraestrutura. Esquema das 11 tabelas preservado. Comparações antes, após implantação e após abertura no navegador: mesmos resultados nas dez tabelas de negócio consultadas, inclusive coleção, vínculo, transferência e 263 linhas de registro, sem omitir páginas. Dois campos abreviados no leitor administrativo: conferência adicional da ficha inteira pelo conector autorizado, com identidade, sequência, estado, resumo e operações idênticos nas três leituras. Não foram copiados estados ou identificadores de personagem para este registro. Não foi feito inventário de credenciais, cópia de banco real ou comparação binária de todos os objetos do armazenamento. Não houve alteração de segredos, vínculos, permissões ou armazenamento pelo procedimento.
- **Navegador em produção:** rodapé revisão 100, coleção, abertura da única ficha salva pelo vínculo, carga do motor, visualização de abas, Progressão, histórico e diálogo Registrar XP. Sessão opcional, orientação de crédito integral sem avanço automático, quantidade e conferência presentes. Diálogo fechado sem digitar ou confirmar. Nenhum lançamento, crédito retroativo, migração de personagem ou modificação narrativa.
- **Ensaios isolados:** compilação local e da distribuição preparada, sintaxe, comandos de experiência e progressão, operação de campanha, isolamento e atualização simulada 99→100. Após implantação, novo ensaio de formulário com controles simulados, motor, coleção, histórico, concorrência e 11 tabelas sintéticas. A prévia e o registro de 14.027 XP sem sessão mantiveram o nível 1 e quatro avanços disponíveis em ensaio. Valores repetidos, crédito acima de vários limiares, saldo concorrente, correção, anulação e formato anterior exercitados. Conferência da página, do arquivo JS agregado, de seus módulos de XP, dos recursos compilados e da assinatura do pacote. Sem ensaios de mutação em produção. Nenhuma distribuição ou instalação externa.
- **Alcance:** a homologação de referência segue sendo a das §§37 e 39.3 para a mesma árvore, incluindo navegador com gravação sintética, exportação/reimportação, tipografia e CI. Não contar esses três fluxos como novas execuções completas nesta implantação. Não se comprovou a ausência de cache em cada dispositivo. A versão anterior tem fonte e pacote para reimplantação, mas não se simulou restauração de banco em produção.

### 49.3 Reconciliação da Etapa 1

1. **Reutilizáveis integralmente no recorte original:** referências às fontes e páginas dos livros, IDs e censos de 177 perfis de classe, 1.884 pares classe–nível e 579 talentos; matriz numérica e conferência documental das §§33, 38, 40–43, 45, 47–48 sobre entradas não alteradas; provas de dados de magias, equipamentos e circunstâncias da §46 quando independentes de progressão. C1–C5 mantêm seu valor de prova no recorte descrito, não como nova execução global. Preservar os 12 controles da mesma árvore (§39.3), a contraprova da §35 e as evidências r99 como origem histórica.
2. **Atualizadas ou a atualizar:** I-001, fonte ativa, assinatura, URL, manifesto e instalação atualizados aqui. Substituir nas próximas execuções as referências operacionais r99 pelas da §49.1. Atualizar expectativas de XP e distinguir o vínculo de autorização do cálculo. Reavaliar conclusões dependentes de classes básicas, prévia, progressão, formulário ou distribuição quando houver interação. A §44.2 é histórica; não recalcular a fila apenas por subtração.
3. **Invalidados para atestar a nova base:** recibo v44 como prova da atualidade, asserções de r99 em tela/pacote, corte de 3.000 ou 210.000 para 2.999 como saída correta, necessidade de sessão ou UUID especial para crédito, desconto automático e reprovação de isolamento por aquela exceção. Preservar como contraprovas de origem, não como defeitos atuais demonstrados.
4. **Repetidos e a repetir:** identidade, compilação, migração sintética, concorrência, isolamento, ensaios de XP e conferência de abertura acima. Na retomada, repetir somente controles afetados de integração com aquisição por nível, multiclasse, histórico legado e progressão efetiva nos casos ainda abertos; revalidar publicação a cada novo corte (§34.2). Distinguir os dois testes antigos de contagem, preço do bordão e peso do cinto. Nova prova visual de inventário se necessária no ambiente-alvo; não confundir com a prova de CI. Não reiniciar o censo nem repetir os 12 controles por mera mudança documental.
5. **Resolvidos no escopo r100:** N4 da §44.2, parcela de M-019 relativa ao corte de crédito, dependência da identificação particular da campanha para esse cálculo, campos compulsórios de sessão/comentário e falha de isolamento da §34.2 ligada à exceção. Crédito integral do valor válido já decidido, histórico preservado e avanço humano. Não recalcular o passado, não atribuir XP, não alterar decisões de narração.
6. **Abertos:** I3/M-019 (avanço ao 21º), I1–I2 e N1–N3/N5–N6 com a reclassificação de M-018 da §46; ingresso, multiclasse e habilidades (inclusive M-023, M-026 e M-027), combate, aquisição extraordinária e efeitos, condições, conjuração e canais próprios, controle M-025, divergências da §45 e demais achados não saneados. Manter D1 (fonte autorizada), T1 (histórico integral além do corte seletivo) e o limite de T2 (tipografia local, sem invalidar a prova de CI). Não somar defeitos de linhas aos agrupamentos anteriores.

**Marco de retomada — E1-F02/F04 após L08, §48.1, sobre a r100/v45 reconferida.** Continuar pelas demais colunas e pelas 45 tabelas da §47. Reutilizar a classificação das 109 linhas (106 divergências de descrição e três falsos positivos quanto a Especial); manter separadas as aquisições de Música de Peregrino e os 21 perfis de canal próprio da §48.1. Prosseguir com os efeitos e as circunstâncias de uso e os controles integrados das §§44–46. Não reiniciar a auditoria, não implementar correções neste ato. Parecer C, Etapa 1 aberta.

### 49.4 Releitura e encerramento desta entrega

Conferido no main o [registro de publicação](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/d8327439e26ae006e44119d8ffab050239f8cf60) `d8327439e26ae006e44119d8ffab050239f8cf60`, blob `6c0dcbb1b02dd04cf0b1052baa492e53befbd8ce`: leitura integral idêntica à escrita, um arquivo, 31 linhas adicionadas, nenhuma exclusão, prefixo anterior íntegro até a §48.1. O main do Gerador foi novamente confirmado em `eaee73dd699931cd4e8d37aad7270a3b0a689891` e a identidade em produção permaneceu na revisão 100 com a assinatura da §49.1. Releituras da consolidação, manifesto, integração, versão Sites e implantação descritas acima. A confirmação do presente adendo é feita por releitura do objeto no ramo e reportada na entrega, sem gerar cadeia de recibos. Etapa 1 permanece aberta no marco da §49.3.


## 50. E1-01 — Reconciliação da base operacional da Etapa 1 · 27/12/2026

**Estado: E1-01 concluída no recorte documental e de verificação objetiva disponível; E1-02 liberada para auditoria diagnóstica, sem autorização de código, publicação ou alteração mecânica.** Esta seção complementa a reconciliação já feita na §49, sem repeti-la nem revogar §§1–49. As E1-01 a E1-05 são operações de fechamento **diagnóstico** da Etapa 1. Um defeito pode ter diagnóstico encerrado com requisito, observação, causa, abrangência, exceções e impacto determinados; não é necessário corrigir o software para diagnosticar. Falta de prova sobre a abrangência, entretanto, não se converte em diagnóstico concluído.

### 50.1 Identidade, fonte, instalação e fronteira da prova

- Identidade da campanha conferida na entrada operacional: `1f5b0631-cee3-42a1-aa4a-b7fb67453163`; proprietário documental `renatoemydio/O-Trono-das-Cinco-Chamas`, ramo `main`. GitHub autenticado como `renatoemydio`, com leitura e escrita nos repositórios documental e de código; pasta da campanha no Drive identificada, sem necessidade de movimentação de arquivos.
- Corte documental lido: `6ced8eaae3852aee00443174dbff76ac17e0360a`; registro central anterior blob `f2d310eb5ebcb3730a5b0e9cbecd3b93e937fac1`. Recuperadas a configuração, entrada, instruções, procedimentos, vinculação, manifesto, retomada e deliberações pertinentes; §§1–49 do central e anexos CLASSES (`f93fd659b03200f42c30ac322850c5b16ee93801`), MAGIAS (`b77c1a8fc23a0f687ccacb5311385e77d77f2cef`) e TALENTOS (`f1ed483d1efa91f17aa710f2e3d7db1ecc3b0558`).
- Identificação nova da instalação pelo conector da Ficha 2.0, sem leitura de personagem: `mode=conta`, contrato 1, projeto `appgprj_6b12f3b1c5b081919b2becf8804d763f`, URL `https://gerador-de-fichas-2.renatoemydio.chatgpt.site`, **r100** e assinatura `5b28813aee9c198c637fb472e5bb01f0dfef669285ba68916d280e7c0bfca6f5`. Coincide com a §49 e o manifesto da coleção (blob `b543df9236160c8dac722a5724a2fb8493be09e4`), que declara **Sites 45**, fonte `b2caf7a165ebf258842462b1b9ba12a96ce15062`, árvore `df99c7e816b93f3ee330be393f7dd5c612cfc85b`, commit Sites `6914d3d5e7e08bafbb78ab2f6d14cfa46f93e988`, version ID `appgprj_6b12f3b1c5b081919b2becf8804d763f~appgver_4b01a32611d081918420a79dac4ea152` e deployment ID `appgdep_6b316973a4d48191931094dfc5f963fc`. A §49 registra publicação `succeeded` em 27/12/2026 19:39:54 UTC e verificação no navegador/Sites. **Nesta E1-01 houve releitura independente da identidade ao vivo e do manifesto; não houve nova consulta independente à API de implantação do Sites nem repetição do verificador offline `--verificar-publicacao`.** Portanto as provas de implantação completa são as da §49, preservadas no respectivo alcance, não ensaios novos.
- GitHub do Gerador, `main` observado em `eaee73dd699931cd4e8d37aad7270a3b0a689891`, filho imediato da candidata `c4ae1dc9de2f6f6f200ff62f04d4a14c15413a3c`. O commit posterior sincronizou manifesto e documentação; nenhuma revisão de produto após r100 foi observada nessa ponta. A documentação `documentacao/Integracao-Ficha-2.0.md`, blob `bf3ba1f4ab7fedc35b6e76f161027ba225b6c7e4`, foi relida. A revisão operacional não é o número de HEAD do repositório: é r100/v45 e assinatura acima. Fonte da r99: `ea66fa73522a06647e676f69004dc1e9d9275c23`, r99/v44, assinatura `5f35dac1ed60aa642b0a0e3f3f85efa363ce838f76ce66993103fb2df676cbce`.

### 50.2 Comparação de revisão e mudanças com repercussão probatória

Comparação GitHub r99 `ea66fa7` → candidata `c4ae1dc`: **2 commits adiante, 0 atrás, 14 caminhos**: seis de produto em `site/dist` (`campanha.json`, `ficha.js`, `motor/classes_basicas.py`, `motor/previa.py`, `motor/progressao.py`, `progressao.js`); cinco testes em `site/tests` (`acervo_r89.mjs`, `livros_basicos.py`, `operacao_campanha.py`, `progressao.py`, novo `xp_integral.mjs`); `BASE-COLECAO.json`, `documentacao/Integracao-Ficha-2.0.md` e `ferramentas/gerador_campanhas/testes/test_colecao_ficha.py`. O commit subsequente de sincronização não modificou a árvore de produto. Confrontados os blobs r99/r100 diretamente em cinco módulos do produto: `progressao.py` `4de6e3e→a58735d`, `classes_basicas.py` `179dd5f→210b625`, `previa.py` `30a9fb7→353b1ef`, `progressao.js` `f5c2757→861dc5d`, `ficha.js` `76a656e→33d736e`.

Efeitos pertinentes da mudança: remoção do teto e desconto de XP por sessão/nível/campanha, sessão opcional, registro integral, prévia e histórico compatíveis, avanços dependentes de escolha humana; revisão do formulário, roteamento e testes dessa fronteira. Em `progressao.status` da **r100**, persistem `range(effective + 1, 21)` e `nextXp=None` após o nível 20, o que é prova direta de que o suporte ao **21º nível continua não implementado neste caminho**. `MAX_SAFE_XP=2**53-1` limita representação numérica, não recompensa de jogo por nível. Não extrapolar para todo outro caminho épico ou regra de suplementos sem ensaio próprio. Os arquivos de catálogo, livros, tabelas, semântica de talentos, magia e equipamentos não aparecem como modificados na comparação; isso preserva seus atestados de dados no recorte original, não prova efeitos não ensaiados.

### 50.3 Classificação das evidências anteriores

|Referência e objeto|Classificação na r100|Justificativa/ação de alcance|
|---|---|---|
|§§33.1, 38, 40–43 e anexos: 16 fontes, 177 classes, 1.884 níveis, matriz documental, 579 talentos, 666 magias, tabelas e IDs inalterados|**Integralmente reutilizável** quanto a identidade, localização, dados e aritmética nos respectivos recortes|Não refazer censos; falhas de rastreabilidade e efeito já ressalvadas continuam lacunas.|
|§§45, 47–48.1: 60 níveis prioritários, 35 omissões M-026, M-027, 109 linhas (106 divergências e 3 falsos positivos), 21 canais próprios/310 níveis|**Integralmente reutilizável** quanto a confronto normativo dos registros inalterados; **parcialmente reutilizável** quanto à repercussão no motor|Avanço e prévia foram alterados; comprovar impacto integrado apenas onde o resultado depende deles. Não somar categorias de linhas a controles agrupados.|
|§§33.3–33.8, 41–44 e anexos: C1–C5, aritmética, listas e ensaios condicionais|**Parcialmente reutilizável** para avaliação integrada r100|Preservar funções/dados não alterados, repetir somente caminho que atravesse progressao, classes_basicas, previa ou interface alterada.|
|§§37.2, 39.3 e 49.2: 12 controles de XP, CI, isolamento, formulário, simulações, histórico e migração sintética|**Integralmente reutilizável** para a mesma árvore candidata agora publicada; controles adicionais da §49 já comprovados|Não duplicar os 12 controles; diferenças de dispositivo/cache e fluxo de produção não ensaiado mantêm seus limites expressos.|
|§§34–35, 41 e 44: corte e defeito de XP r99, sessão compulsória, exceção por UUID, saldo cortado, N4 e parcela de M-019|**Superada por alteração comprovada** como diagnóstico de defeito **atual**; preservada como contraprova histórica|§49 e código r100 removem a política indevida. Sem crédito ou retroatividade; não apagar os recibos da falha antiga.|
|§§32, 33, 35 e 44: avanço a 21º (I3/M-019)|**Necessita de reexecução** nos casos integrados; **limitação de implementação ainda demonstrada** pelo código r100|O cálculo de status termina em 20. Não classificar progressão épica como resolvida pelo lançamento integral de XP.|
|§§33, 41–43: ingresso, habilidade concedida, multiclasse, aquisição extraordinária, combatentes, recursos e persistência quando percorrem funções modificadas|**Necessita de reexecução** para o novo percurso afetado|As provas r99 são casos e causas históricas; reusar fixtures e expectativas normativas; não certificar comportamento r100 por mera continuidade.|
|D1 Complete Mage p.47, T1 histórico integral, T2 navegador local, 45 tabelas pendentes, exceções individuais|**Inconclusiva** quanto ao escopo ainda não coberto|Não transformar falta de fonte, ambiente ou teste em ausência de defeito. A execução de Chromium em CI (§39.3) é prova delimitada de tipografia, não certificação universal de inventário.|

### 50.4 Estado conciliado das questões transversais

- **XP — diagnóstico de defeito anterior superado no recorte publicado.** r100/v45, assinatura conferida ao vivo. Créditos sem limite artificial, sem redução, sessão opcional e sem alteração automática de níveis. O registro antigo de N4 e a parcela de M-019 relativa ao teto são históricos; não remover M-019/I3 relativo ao 21º. Integridade de saldo, lançamento, correção, concorrência, histórico e migração sintética coberta pelas §§39.3 e 49.2, sem inferir migração efetiva de personagem.
- **Isolamento — exceção de XP por UUID retirada.** O teste de isolamento dessa exceção passou na mesma árvore (§§39.3,49). Não é certificação de neutralidade de **todos** os outros subsistemas nem prova de redistribuição a outra conta.
- **Progressão — diagnóstico pendente por extensão e combinações.** I1, I2, I3, N1, M-023, M-026, M-027, múltiplos canais, proficiências e requisitos não foram eliminados pela r100. Conferência independente do código r100 reafirma o limite do cálculo ao nível 20. A distinção entre XP disponível e nível concedido permanece.
- **Integridade — não presumir corrupção nem atestar universalidade.** Manifesto/assinatura conferidos; §49 comprova conservação da instalação e de registros na amostra coberta, testes sintéticos de atualização e integridade. Persistência real, todas as combinações e cache em todos os dispositivos não foram novamente examinados nesta E1-01. Nenhuma alteração em ficha, coleção ou dados foi efetuada.

### 50.5 Plano nominal de encerramento diagnóstico (E1-01 a E1-05)

|Operação|Escopo restante e critério de diagnóstico|Estado|
|---|---|---|
|**E1-01 — Reconciliação**|Fixar versão publicada, confrontar r99/r100, classificar provas e preservar rastreabilidade.|**Concluída no recorte indicado**.|
|**E1-02 — Classes, ingresso e progressão**|Continuar E1-F02, §§42,45,47–48, classes e anexos. Resolver 45 tabelas ainda sem leitura de Especial, demais concessões por nível, 21 canais próprios, 40 progressões de prestígio e efeitos pertinentes; 109 linhas já classificadas (não refazer); M-001/002/003/012/023/026/027, N1, I1–I3, avanço épico e combinações de multiclasse. Reexecutar caminhos realmente afetados pela r100, documentar norma, causa, extensão, exceções e impacto.|**Pendente**.|
|**E1-03 — Magias, talentos e interações**|Continuar E1-F03, §§33,41,43,46. Requisitos e benefícios de 579 talentos, inclusive nove cláusulas manuais, RC-003 e aquisição extraordinária M-014/015/021; 666 magias, listas, escolas, componentes, metamágica, duração, preparação, recarga e canais; M-024, M-025 e 87 permissões. D1 Somatic Weaponry permanece sem exemplar primário; marcar limitação sem invenção. Cruzar com E1-02, sem dupla contagem.|**Pendente**.|
|**E1-04 — Combate, condições, equipamento e interface**|Continuar E1-F04, §§27–28,33,44,46. M-010 e N2 (duas armas), M-018/N5 (apavorado, bloqueio e efeitos), críticos integrados, munição, CA/PV/resistências, duração e expiração, recipientes, ocupação, tesouro, consumíveis, transferência, reabertura e controles visuais; M-025 quando envolver uso/descarga. Distinguir limite de tipografia T2 da prova já passada em CI; revisão dos testes históricos com valor/peso desatualizados.|**Pendente**.|
|**E1-05 — Validação adversarial e parecer final da Etapa 1**|Reconciliar todos os diagnósticos de E1-02–04, cobrir lacunas de abrangência e limites D1/T1/T2, reexecutar regressões imprescindíveis à classificação, conferir IDs, fontes, causas, gravidade, exceções e impactos. Emitir parecer de auditoria diagnóstica por objeto; defeitos corretamente caracterizados podem permanecer **não corrigidos** e seguem a etapa posterior somente se autorizada. Preservar registros e critérios de aceite históricos. Não homologar implementação por diagnóstico.|**Pendente**.|

**Sequência:** E1-01 → **E1-02** → E1-03 → E1-04 → E1-05. As denominações E1-F01/F02/F03/F04, L01–L08, C1–C5, N1–N6, I1–I3 e M-xxx permanecem identificadores históricos de prova, **não** operações duplicadas ou novas correções. Depois de E1-05, avaliação separada sobre Etapa 2, mediante autorização. Não iniciar Etapa 2 por conclusão de diagnóstico.

### 50.6 Persistência e alcance do fechamento

Esta seção registra exclusivamente reconciliação da auditoria. **Próxima operação E1-02, liberada no âmbito diagnóstico.** O registro da §49 continua sendo a fonte da prova de publicação; a nova leitura ao vivo confirmou r100/assinatura. Nenhum Site foi publicado, nenhuma migração ou edição de personagem, dado de coleção, código ou regra ocorreu. Não foram criadas cópias de arquivos ou bancos paralelos. O recibo deste acréscimo é o commit que contiver esta seção, com releitura posterior pelo conector.

## 51. E1-02 — Classes e progressões • 27/12/2026

Ordem de Renato para o UUID da §50.1, main. Continuidade de E1-01 em 1cd8bd078cca3bb23d156255c644d2b1502544b0. Revisão pública no sentido de efetivamente publicada, r100 Sites 45, instalação e assinatura verificadas, código b2caf7a165ebf258842462b1b9ba12a96ce15062. Sem mudança de visibilidade, versão, código, coleção ou ficha. Ver [anexo de classes, lotes I a XII](AUDITORIA-GERADOR-FICHAS-BLOCO-1-E-MOTOR-2026-12-22-CLASSES.md). As retificações nele registradas prevalecem nos pontos correspondentes, preservado o histórico.

### 51.1 Universo e contagem

177 IDs, 31 básicos/PdM e 146 de prestígio. Leitura da coluna Especial terminada por 132 tabelas anteriores e 45 restantes, 1.462 e 422 pares respectivamente, total 1.884. A conferência numérica anterior permanece válida com ressalva expressa de Hathran, 10 PDF 70, BBA excessivo em 3–10. Os 1.340 registros foram reencontrados em projeção isolada, 927 com instrução genérica e 413 com descrição específica ou comum. Não há efeito embutido nessas linhas. O comportamento depende das funções externas comprovadas nos lotes IV e IX. 73 linhas adicionais de projeção são derivadas.

Matriz XI relida em main, 177 identidades sem duplicação. São 14 controles por identidade e 2.478 células. Conforme 1.410, Não conforme 97, Implementação ausente 117, Decisão necessária 1, Limitação documental 1, Limitação técnica 0, Não aplicável 852. O denominador é exclusivo da matriz XI. Não converter em índice de aprovação do produto. As constatações transversais, limites de outras fontes e decisões de campanha ficam fora dessa soma.

### 51.2 Causas, impacto e prioridade diagnóstica

1. Alta, I2/N1 e M-002/017/023/027. Admissão por atestado em 130 suplementares, 73 sem outra verificação. A confirmação funciona como confirmação em 402 controles, mas não valida fatos mecânicos. Vinte cláusulas feat em dez classes falham no caminho positivo. Lista separada de armas comuns rejeita seis perfis no Cavaleiro Arcano. Ataque súbito não satisfaz o teste de furtivo conforme a equivalência do Ninja, e o caminho nominal não filtra inativos. Retorno por última classe bloqueia 13 exceções e não impede dois retornos vedados. Não generalizar a bloqueio universal de ingresso.
2. Alta, I1 e M-001/003/004/012. Ausência de vínculo em 58 perfis e 418 posições, união de 40/280 com 18/138. Cinco alternativas e avanço duplo discriminados, sem inflar por tradição. Outras 23 classes com progressão própria não integrada, 330 níveis de perfil incluindo níveis sem espaços. União mágica 81 IDs distintos. Dois psíquicos à parte. Nove canais próprios nativos com 210 linhas numéricas confrontadas. Bardo e Assassino podem perder escolhas na transição de espaço zero. Bruxo possui rota própria, que não incorpora o avanço do Acólito da Pele.
3. Alta, M-026. Ausência nominal em 196 pares de 36 perfis, 35 históricos, 154 em Faerûn e sete nos outros livros. Os 106 textos divergentes e três falsos positivos de §48 ficam preservados em série separada. Funções de escolhas, talentos, recursos, proficiência, armadura, movimento, condições e ataque não são inferíveis do texto. Exemplos concretos nos lotes II–X. Repercussão sobre ataque e defesa em Vendaval, Pirata Temível, Samurai, Dervixe e estilos de ranger.
4. Alta, M-006/011/016. O primeiro ataque da Hathran afeta também limites de ingresso. DV e parcela de perícia nos localizadores do lote V. Generalização de Conhecimento demonstrada em 86 perfis, com 23 negativas de perícias em 12 perfis em teste distinto. Não somar os conjuntos. Decisão editorial ref-5558 em 06/35, parcela não localizada de ref-5007 em 05/41 e remissões do apêndice de Faerûn no lote XII.
5. Alta, I3/M-019. Crédito de XP conciliado na r100, porém a oferta de progressão termina em 20 antes de escolher a classe. Reexecução no lote I. Não pressupor que uma classe de prestígio possa superar o seu próprio teto. Outras matérias dos M-001 a M-027 conservam os proprietários e recortes da §50.5.

### 51.3 Referência e parecer

Leitura autorizada seq. 283. Guerreiro 1/Mago 6/Lâmina Arcana 1. BBA atual 5, duas graduações arcanas para requisito de seis. O histórico de ingresso depende de decisão do jogador e da prova da condição especial. Nível efetivo de Mago 6 e nível de conjurador 7 são medidas diferentes. A simulação mantendo INT permanente 23 e acrescentando somente o avanço muda 4/5/5/3 para 4/6/5/3/2. Não efetivar o cenário. Ranger sem níveis ativos não concede estilo. A redução de falha de 10 pontos percentuais falhou no controle sintético. O talento do 2º e a canalização do 4º não são aquisições de Lâmina 1.

**Parecer.** Encerradas a leitura das 45 tabelas e a investigação dos controles delimitados na matriz XI. As falhas demonstradas podem ser encaminhadas como diagnóstico sem correção prévia. Não há certificação integral de cada combinação de requisitos. Permanecem sem classificação exaustiva a equivalência de cada texto das 413 descrições com todos os efeitos independentes, a integralidade das listas de perícias e proficiências fora das verificações identificadas, as condições de perda e recuperação por ex-membros e as exceções de talentos e de troca de conhecidas fora dos testes enumerados. O índice XII é mínimo, não transcrição integral de cláusulas. Essas pendências são análise restante, não limitação de fontes nem requisito de implementação. E1-02 permanece aberta apenas para o complemento de cobertura. Não executar E1-03 ou Etapa 2 por este registro.

Recibos relidos na ordem — 7fb94f7, 7682306, 487819a, 5bdc455, c2fc58d, c022060, 8081a11, f9ee970, c53452d, c816f57, dfa784f e b4e92cf. O recibo do parecer é o commit desta seção.

## 52. E1-02 — Parecer consolidado em 28/12/2026

Complementa §51, preserva a base operacional de §51.1 e substitui o estado de cobertura de §51.3 nos controles abaixo. Referência documental inicial 64c3723703b0b3cbb75cd70e3f8cf543644f31fa. Recibos do anexo CLASSES relidos integralmente após gravação.

|Lote|Commit|Resultado delimitado|
|---|---|---|
|XIII|44c17c2f713d0af1abb1927dc38333bbc0c547b4|Teto do personagem separado do teto da classe. As 39 classes curtas não justificam extensão automática.|
|XIV|a3beb9852039954c144dbab7bf6f78ba86a8b54e|1.062 consultas de proteção, ex-membros, adicionais e janelas de substituição. As 876 indeterminações de prestígio demonstram perda do campo no bloco projetado. Não são 876 proibições.|
|XV|ac0b36509b1e0a80b43a756b15ab85c195ac3afa|413 ocorrências em 48 perfis com descrição específica ou comum. 21 com rota funcional identificada, 160 parciais, 221 descritivas no recorte e 11 de gestão manual. As 927 genéricas integram as 1.340 registradas.|
|XVI|af69652608c3cfea8cac52621310bf559ba485b8|Famílias de perícias e exceções, domínio do clérigo, Ladino Mental, Ladrão Infiltrador, Trapaceiro Arcano e Arqueiro Arcano. Imagens de 10/177 e 03/185,200 conferidas diretamente.|

**Parecer diagnóstico.** Encerrada a investigação estrutural das 177 identidades e 1.884 posições ordinárias, incluindo o saldo das 45 tabelas. Mantêm-se as prioridades e quantidades de §51, com os acréscimos acima. Para triagem, tratar primeiro admissão e retorno, canais de conjuração e concessões que afetam a ficha corrente. Em seguida, separar dados ausentes de dados ignorados pela projeção, corrigibilidade editorial e escolhas humanas. A apuração do teto épico independe de haver personagem em progressão épica. Nenhuma prescrição de alteração nesta etapa.

Não há contagem global de defeitos por soma dos lotes. O quadro XI classifica 2.478 controles e não absorve as verificações adicionais. Os índices XV e XVI não autorizam declarar integralmente conforme uma classe. A ressalva de cobertura remanescente diz respeito à comparação semântica de cada efeito independente das descrições e dos textos genéricos, às especializações e equivalências individuais de armas e às exceções de combinação fora das rotas demonstradas. São verificações não esgotadas, sem imputar falta aos livros. Portanto o encerramento é válido para o diagnóstico estrutural e os requisitos individualizados nas evidências. O encerramento irrestrito de cada requisito solicitado permanece pendente dessas verificações, independentemente de qualquer correção do produto.

Próximo recorte ainda em E1-02 se retomada a cobertura residual — decompor efeitos independentes por ID e posição de XV e das 927 genéricas, cruzar exceções de XVI sem reabrir controles válidos. Preservar §51.3 para Aelar e não aplicar a simulação. Sem lançamento, alteração mecânica, Etapa 2 ou E1-03.


## 53. E1-02 — Fechamento do diagnóstico de classes • 29/12/2026

Conciliação diagnóstica B06 v2, sobre a base documental §§50–52 e a árvore mecânica fixada do Gerador `ed835f8cbf32927853a29173dac86c811b9b953c`. A denominação Ficha 2.5/r101 não equivale a correção da mecânica r100. Parecer circunscrito às fontes adotadas e aos mecanismos e trajetos comprovados, sem homologação funcional.

### 53.1 Cobertura verificável, sem somar universos

| Universo | Cobertura | Alcance |
|---|---:|---|
| Identidades | 177 (27 básicas, 4 PdM, 146 prestígio) | 1.884 posições ordinárias de nível; sem ampliar fontes adotadas |
| Chaves de concessão registradas | 1.340/1.340 indexadas | 413 descrições específicas/comuns, 927 genéricas; 396 básicas, 943 prestígio e 1 PdM; 171 perfis com todas as chaves indexadas, seis sem concessão registrada |
| Matriz XI histórica | 2.478 controles | C 1.410, NC 97, IA 117, DN 1, LD 1, LT 0, NA 852; manter denominador próprio |
| Resíduos documentais | 656 IDs + 1 histórico individualizado = 657 | 334 configurações de conjuração ausentes, 154 grupos de nível sem concessão no cadastro e 168 demais casos; classificação individual não é contagem de defeitos |
| B02 | 413 posições | 353 recortes canônicos, 10 contraprovas primárias, 50 suplementares; 21 F, 160 P, 221 D, 11 M no controle limitado; seis posições compostas e sete coefeitos não somados como posições |
| B03 | 927 posições, 116 casos semânticos, 36 históricos corroborados na revisão | 52 campos B04 separados; o identificador histórico `COV-5565-L8-SHARE-TALENT` completa a série 657; `COV-264-P1-DEFENSE` é suplementar B02, não recontado |
| B04 | 52 especificações em nove unidades | F01 5, F03 21, F05 24, F06 2; F02/F04/F07/F08/F09 são transversais, não zero defeitos ou prova universal |
| B05 | 25 verificações integradas reais isoladas, 12 correspondências, 13 divergências | Dois ensaios válidos; primeira tentativa com zero controles válidos excluída por preparação do ambiente; 46 arquivos dist verificados por SHA |

A matriz posicional, a matriz residual, as provas [B02](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/B02.json), [B03](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/B03.json), [B04](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/B04.json) e [B05](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/B05.json) permanecem identificáveis por suas revisões; resultados positivos, falsos positivos históricos, contraprovas e escolhas legítimas não são apagados. Os 657 IDs não equivalem a 657 defeitos independentes, nem os 334/154 a defeitos em cada nível. Não se somam as séries §§51–52 e 53. A prova [COV-003](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/COV-003.json) já individualizou os dois componentes ausentes N3/N5 do ref-5709 e indexou cinco chaves; [COV-074](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/COV-074.json) releu ambos IDs. O ponteiro XXXIII-SE do anexo estava desatualizado e é reconciliado, não representa nova investigação.

### 53.2 Classificação e prioridade

Preservam-se as sete classificações de §51.1: C (conforme no recorte), NC (divergência demonstrada), IA (implementação específica ausente quando a prova sustenta ausência naquele mecanismo), DN (decisão humana legítima), LD (limitação documental identificada), LT (limitação técnica efetivamente observada) e NA (controle não aplicável). F/P/D/M são classificações de XV, não novo censo de C–NA: as 21 rotas F são C quanto à existência, P são NC no recorte de resolução, D apenas IA na automatização específica analisada, M pode ser NA para automatização não exigida; conteúdo nominal C não implica efeito funcional C. Preservar DN de ref-5558, LD de ref-5007 e exceções/remissões do lote XII; D1, T1, T2 permanecem nos seus escopos §50.3. Não classificar falta de teste, ambiguidade de fonte ou escolha legítima como falha observada. Limitação de execução não é limitação documental.

| Família/ID da prova B05 | Classe, gravidade e impacto delimitado | Causa/caminho, ressalva e tratamento |
|---|---|---|
| DRUID_SKILL_BONUSES | NC alta; duas projeções abaixo da expectativa (3→1; 5→3) | Classificação/projeção do bônus específico na aquisição guiada e efeito passivo; não generalizar todas as perícias |
| DRUID_LANGUAGE_GRANT | NC média-alta; idioma automático não concedido | Fluxo integrado de nível inicial; não simula entrada manual, não certificar outras línguas |
| CLERIC_DOMAIN_SKILLS_COST | NC alta; três manifestações da mesma integração | Domínios Viagem e Enganação salvos (C), mas disponibilidade e custo de classe incorretos no plano subsequente; caminho de classificação e planejamento; COV-071 direto preservado, não somar como novo defeito |
| HOSPITALARIO_HISTORY / HOSPITALARIO_PROFICIENCY | NC alta; duas frentes diferentes | Histórico sintético declarado: retorno após intercalar paladino aceita corretamente, terceiro ingresso deveria bloquear e não bloqueia; não simula conduta/penitência. Projeção da concessão de armas não observada, controle Guerreiro positivo; não representa combate, todos os requisitos ou todas as proficiências |
| BARD_OPTIONAL_EXCHANGE | NC alta na oferta de planejamento | Ausência da opção separada de troca quando elegível; não houve execução de substituição, nem se afirma falha universal de repertório |
| DR_DAMAGE_APPLICATION | NC alta; duas fronteiras de uma mesma aplicação, dano físico bruto 6→6 (esperado 5) e 1→1 (esperado 0) | Rota canônica adaptada e isolada; não físico e dano manual previamente mitigado corretos, sem duplicar desconto; distinguir concessão nominal e aplicação, não todos os tipos ou interface |
| YATHRINSHEE_DUAL_CASTING / UR_PRIEST_OWN_CASTING | NC alta; duas opções de planejamento ausentes | Progressão guiada declarada do prestígio, canais vinculados e próprio separados; não presumir causa comum, nem realização de magia. Controle Teurgo Místico bem-sucedido com ambos vínculos persistidos |
| RAGE_ACTIVATION / RAGE_END_FATIGUE | Registro nominal e recurso C no escopo, limite de integração expressamente não demonstrado | Uso genérico contabiliza recurso sem alterar atributos; não é ativação ou falha de ativação. COV-069 prova cálculo/condição sintética e capacidade, não ativação/encerramento/fadiga automática. Encaminhar avaliação do mecanismo a E1-04, não reexecutar este controle |

Outros resultados C delimitados: escolha de inimigo/estilo e nível do ranger sobrevivem exportação/reimportação; aquisição guiada até nível 7 e recurso genérico de fúria; escolhas arcanas e divinas do Teurgo Místico persistem. Mantêm-se as causas e prioridades das §§51.2 e 52: ingresso/retorno e equivalências, canais de conjuração, lacunas em DV/BBA/perícias, teto épico de status no 20º, diferenças entre níveis efetivo e conjurador. Evidências de XP §39.3/49.2 permanecem válidas no recorte, sem repetição, sem eliminar o limite 21º. A primeira execução B05 inválida não integra diagnóstico de defeito.

### 53.3 Parecer e retomada

B02, B03 e B04 concluídos quanto aos resíduos documentais e semânticos especificados; B05 concluído com revisão independente favorável ao diagnóstico, sem nova execução ou exigência de corrigir primeiro. O saldo documental individualizado é suficiente para concluir E1-02 na auditoria diagnóstica do catálogo adotado. Os defeitos e escolhas identificados seguem para parecer/correção posteriores. Não há demonstração universal de todas as combinações, de todas as interfaces, retenção/recuperação e efeitos de uso; estas fronteiras permanecem registradas, não como nova repetição do levantamento. A simulação de personagem em §51.3 permanece histórica e não foi efetivada.

**RETOMADA:** próxima operação **E1-03 — Magias, talentos e interações**, nos recortes de §50.5 (C00–C08, 579 talentos, 666 magias, 87 permissões, nove predicados manuais e regras adotadas). Inventariar e cruzar evidências anteriores por ID antes de ampliar microtarefas; preservar classificação e limitações D1 e T1/T2. E1-04 e E1-05, depois F00/F01/F02, implementação e homologação condicionadas aos respectivos gates; não iniciar fase posterior por este documento. Nenhuma ficha, dado, código, regra operacional ou instalação foi alterada. Diagnóstico não equivale a homologação funcional.

## 54. E1-03 — Fechamento do diagnóstico de magias, talentos e interações · 30/12/2026

### 54.1 Escopo e rastreabilidade

A base mecânica auditada continua a revisão 100; o rótulo comercial Ficha 2.5/r101 não constitui homologação funcional. Pin do Gerador: `ed835f8cbf32927853a29173dac86c811b9b953c` (46 arquivos publicados do motor, ZIP `999f49e6b3ab26009da9712630109a74a7e67611`). Preservam-se os recortes §33, §§38–43, §46, §50.3–5 e anexos MAGIAS/TALENTOS. A prova contemporânea de E1-03 é a família C00–C08 do [Kanban](https://github.com/renatoemydio/Kanban-Gepeto/tree/main/boards/trono/KG-TR-FICHA25-001/evidencias); os recibos distinguem versões, escopos e fontes. O resumo vivo derivado (não prova independente) está em `boards/trono/KG-TR-FICHA25-001/cobertura/resumo.json`, conferido no commit `b403e0177e0c61799ea979b75c66bdff962ed6f1`, blob `661b46384dc6655f3ebc784c09a1f66be5c842a0`. Não houve repetição dos 579 verbetes de talento (577 fontes localizadas, um molde editorial e uma fonte indisponível), 939 predicados anteriores e 9 cláusulas manuais, 666 inscrições de magias anteriormente tratadas, 470 consultivas, 87 permissões × 20 verificações (1.740 casos), 990 verificações de capacidade em nove modelos e 15 controles de elegibilidade. Esses universos não são somáveis. Não se tomam 46 identidades com requisitos textuais, 27 referências de efeito direto e 17 delegadas, 30 talentos metamágicos suplementares e cinco recortes de itens como contagem de defeitos. C01–C06 concluíram o diagnóstico delimitado com revisão independente; D1 permanece LD (Complete Mage, p. 47, fonte primária não localizada).

### 54.2 Controles executados e achados delimitados

C07 v2: [resultado sintético real](https://github.com/renatoemydio/Kanban-Gepeto/blob/25699e7b157aed87c221259524cb5dc3ebb87568/boards/trono/KG-TR-FICHA25-001/evidencias/C07-resultados-v2.json), blob `38e26b61f2e35c5861205ce7eb6741ef0cb5141e`. Os cinco logs integrais foram conferidos em [commit de preservação](https://github.com/renatoemydio/Kanban-Gepeto/commit/ccd88044ad660c6cc1d4a4d5175ca62f6b212969), 5/5 blobs e hashes das saídas; [parecer C07](https://github.com/renatoemydio/Kanban-Gepeto/blob/d386d697420d9ac9dd527f4865d0db3186664351/boards/trono/KG-TR-FICHA25-001/evidencias/C07.json) favorável ao diagnóstico. Cinco execuções, 91 observações, 80 correspondências (incluindo uma mutação deliberada detectada), 11 não correspondências brutas: dez divergências/limites de rotas delimitadas e uma observação exploratória de duração sem requisito demonstrado. Zero erro de fixture nos cinco ensaios válidos; tentativas inválidas de cache, importação e precedência de módulos foram excluídas. Não são onze defeitos independentes. Aplicam-se as sete classificações de §51.1 (C, NC, IA, DN, LD, LT e NA); o apêndice não transforma cobertura nominal ou explicação em execução observada.

|Mecanismo/controle|Classificação e prioridade diagnóstica|Observação e limite|
|---|---|---|
|M-012 Lâmina Arcana (AF1/3/9)|NC alta, uma família|Com 30% de falha total, esperados 20%, 15% e 0%; observado 30% nos três níveis declarados. Classe ausente e magia sem gestos produziram controles esperados. Não é prova de todas as armaduras ou efeitos.|
|S12/S14 conjuração com reserva alterada|NC de rastreio, alta|Débito único, repetição de chave e último registro corretos; zero execução canônica na alteração de espaço, versus uma na conjuração ordinária comparável. Não confundir saída de saldo com rastreabilidade da conjuração.|
|DM02 escolha de domínios|NC no validador específico, prioridade média; DN quando adjudicada|Par distinto mas incompatível com patrono declarado aceito pelo validador. Guarda de acesso suplementar após mudança declarada rejeita e não debita (DM03–05). Não é mapa exaustivo de divindades, nem prova sobre edição por interface.|
|§30 M-014/M-015/M-021 (E02/E04)|NC alta, política já aprovada|Ingresso ordinário abaixo da exigência rejeitado; a rota de concessão com justificativa também rejeita (E02 mediu rejeição, esperado `false`, observado `true`). Fixture excepcional mantém o talento ativo, mas não apresenta a pendência no consumidor de status verificado. Preservar alternativa A (benefício e advertência consultável, sem narrativa ou vaga ordinária obrigatórias); demais consumidores ainda não demonstrados.|
|ST04 cajado com duas classes|LT/NC no contrato de seleção, prioridade média|Alternativas projetadas com NC 11/12; o parâmetro da classe efetiva foi recusado. Ativação válida, duas cargas, bloqueio semanal e renovação manual sem recarga, todos C. Não confundir classe projetada com consumidor, nem renovação adjudicada com tempo automático; Complete Arcane 3.5 semanal, Magic of Faerûn anterior dezena, respeitar versão adotada.|
|NC04 Iniciado de Selûne|NC na concessão automática específica, prioridade alta|Talento fonte-vinculado elegível; Augúrio e magia alheia ambos NC 5, esperados 10/5. Efeito configurado manualmente e desativação NC01/02 corretos. Não concluir ausência universal de bônus ou aumento de espaços.|
|T04 Magia Rápida suplementar|IA na oferta automática específica/NC da seleção, prioridade média|Predicado de expulsão/fascinação ativo, mas opção não oferecida; regra de tempo excepcional distinta de Acelerar Magia comum. Não inferir ausência de resolução manual nem gerar efeito para outras entradas.|
|I06 armazenamento e duração|LT/DN exploratório, não defeito confirmado|Registro de liberação sem duração e encerrado; a ficha sintética não fornecia duração no conteúdo armazenado. I23–25 comprovam duração configurada de poder, persistência e término explícito. Expiração temporal automática e exigência de duração do efeito devem ser delimitadas, não presumidas.|
|D1 Armamento Somático sup-10331|LD|Concentração 4/5 com Identificar Magia fixo 5 testadas anteriormente, nota gestual preserva materiais/foco; fonte primária não encontrada, sem inferir regra integral ou falha mecânica.|

Controles C adicionais delimitados: armazenamento por exemplar e reimportação com preservação do conteúdo; duas inscrições independentes e aposentadoria apenas quando todas as reservas explicitamente consumíveis esgotam; varinha comum esgotada permanece materialmente, consumo único; gastos fixo/variável e saldo de cajado; Bardo não oferece retirada verbal, Feiticeiro oferece com gesto/materiais/foco preservados, CD 14/14/16 e NC fixo; preparo, descarte, restauração confirmada, perfil não restaura saldo gasto sem confirmação e morte descarta preparo; recuperação do marcador diário não prova efeito automático; configuração de atributo preserva reserva usada e separa capacidade/NC; mutação deliberada detectada, não contada como falha de produção. Não se repete o caso M-025 negativo já provado; adiciona-se controle positivo da descarga declarada.

### 54.3 Parecer e retomada

C00–C07 concluídos no diagnóstico, C07 com parecer independente favorável após recuperação dos cinco logs e correção da interpretação de E02. O parecer C08 v2 é favorável ao fechamento documental, com a localização do resumo derivado e E02 retificados. Este acréscimo registra a suficiência diagnóstica; o fechamento operacional depende da efetivação, releitura e recibo C08, nunca de relato isolado. **RETOMADA:** E1-04, D00, somente após o recibo C08 e as dependências/autorizações próprias; preservar achados e não reexaminar os controles já aceitos. E1-04 investiga os resíduos mecânicos de combate, atributos, condições, carga, equipamentos, recursos e interface; E1-05 consolida as regressões indispensáveis. F02 e J00 continuam gates distintos; nenhuma alteração de regra, ficha real, sessão, código de produção ou instalação decorre do diagnóstico.

## 55. E1-04 — Consolidação diagnóstica do motor e integridade · 30/12/2026

### 55.1 Base, escopo e rastreabilidade

Base mecânica r100, Gerador fixado em `ed835f8cbf32927853a29173dac86c811b9b953c`; r101 corresponde à denominação, não a homologação. D00 inventariou lacunas; quinze recortes D01–D05 foram materializados e aceitos em diagnóstico documental delimitado (três por família), com pareceres independentes favoráveis aos pais. D06 v2 executou ensaios sintéticos reais e teve rejeição formal preservada; D06 v3 aceitou a evidência diagnóstica existente após reordenação expressa da prova visual, sem repetir testes. D07 v2, autorização AUTH-FICHA25-DIAGNOSTIC-20261228, r2852/global2920 em execução no momento deste apêndice; conclusão depende da releitura, parecer e recibo próprios.

|Família e recibo|Achado/causa/impacto delimitado|Prova preservada e saldo necessário|
|---|---|---|
|[D01](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/D01.json) v2, blob `186c57ddf247121fadac6a83e2442ee8868fd55c`|M010/N2: lacuna de associação entre capacidade, elegibilidade e penalidade; projeção não resolve crítico ou consumo.|D06 A01/A03/A04 positivos, A02 candidato. Falta resolução efetiva ameaça/confirmação/imunidade, multiplicação e parcelas não multiplicáveis, recarga e consumo por disparo ponta a ponta; distinguir substituição manual e elegibilidade.|
|[D02](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/D02.json) v2, blob `08972e8e8451486ca8899ff6be227179a5d896c1`|CON, vida, escudo/CA, resistências, redução de dano e composição tipada; B05 demonstrou a divergência física RD1 apenas na rota testada, não ausência universal.|D06 M01–04, M06/07, M13/14 compatíveis nos casos sintéticos; ferimentos, reserva temporária, dano misto sem RD adicional e limites não letais. Preservar B05 bruto vs. previamente resolvido; saldo restrito a combinações não comprovadas (RD/resistência/propriedades/imunidade, exceções de toque e limites por rodada), sem repetição.|
|[D03](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/D03.json) v2, blob `2708d92a22988f5f29ae91640a20e2d6917d57cd`|M018 permanece NC de projeção alta; comando sob medo/fúria não se deduz da projeção. Recurso genérico não é ativação, reversão ou fadiga normativa. Término explícito I23–25 não prova expiração automática.|D06 M05/09/10/12 compatíveis; M08/M11 candidatos. Discriminar fuga e comando real; elegibilidade, ativação, duração, reversão e fadiga da fúria, exceção de nível, CON/PV e recurso diário, supressão e expiração por fonte explicitamente vinculada ao relógio.|
|[D04](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/D04.json) v2, blob `7e70cec0155501d3fbedc2de26eb7579a90f6052`|Peso/valor com procedência: estimativa ≠ aquisição, peso desconhecido ≠ zero. M020 alerta de regra não é ciclo estrutural; M009/RC001 suporte, órbita, slots e efeitos ativos têm contratos distintos.|D06 P12–15 compatíveis: aninhamento e transferência preservam referências, ciclo estrutural recusado e estado de entrada íntegro. Não repetir esses controles; verificar somente combinações residuais de massa/capacidade, suporte/equipagem, interrupção e projeção.|
|[D05](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/D05.json) v2, blob `94023e388bb750fff96aaf7f1a10ecadd3298c28`|Tesouro, recursos, consumo, exportação, importação, recuperação e isolamento. Candidato: recuperação da mesma intenção após perda de resposta versus nova importação deliberada; identidade do conteúdo não basta. Sem novo defeito geral de persistência.|D06 P01–11 e P16–18 compatíveis: conservação, destino inválido, lote e falha sem alterar estado de entrada, chaves duplicadas, checkpoint, integridade e replay; adaptador direto, não commit HTTP/servidor. Falta recuperação após reload, CAS concorrente, commit misto e isolamento real entre contas/coleções sintéticas.|

### 55.2 D06 — resultados e limites efetivos

[Resultados v2](https://github.com/renatoemydio/Kanban-Gepeto/blob/ff7754a89eceff3db1d836958e8ab88e9748cc76/boards/trono/KG-TR-FICHA25-001/evidencias/D06-resultados-v1.json), blob `d7a2836ed7198575d6b580222b0989ef1345816b`: cinco ensaios do adaptador real e núcleo empacotado, **36/33/3** (4/3/1 ataques; 5/4/1 relógio/dano; 16/16/0 integrados; 3/3/0 replay; 8/7/1 residuais). Fixture inicial inválida de crítico excluída, não falha do produto. [Cinco logs e manifesto](https://github.com/renatoemydio/Kanban-Gepeto/commit/2673b6bd7887eb6f47f847b97346ecb37321ad24), manifesto `7226511ff26620be45e42fe92be414d2b5750079`, relidos pelo coordenador e revisor; coordenador conferiu localmente cinco hashes de logs, SHA-256 do ZIP, 48/48 membros (44 exclusivos, quatro sobreposições) e 46/46 arquivos da distribuição, sem executar novamente. Revisor confirmou documentação e contagem, não recalculou binário. Python 3.12.16/Node 24.24.0/Playwright 1.62.0.

|ID|Esperado/observado|Interpretação e saldo|
|---|---|---|
|A02|[-1,-5] / [1,-5]|Candidato M010: intervenção manual assimétrica; capacidade declarada legítima funcionou (A01). Distinguir contrato de consulta/substituição e cálculo normativo.|
|M08|false / true|Exploratório: recurso genérico admitido sob pânico; pode representar contabilização/fuga, não demonstra ação de ataque nem defeito universal. M018 anterior permanece.|
|M11|true / false|Exploratório: relógio avançou e atividade manual persistiu sem vínculo explícito demonstrado; não inferir expiração universal.|

Três não correspondências brutas não são três novos defeitos confirmados. Preservam-se B05 25/12/13 (§53) e C07 91/80/11 (§54, uma observação exploratória); suas divergências não são somáveis como defeitos independentes. T2: sete fontes CSS conferidas, quatro controles tipográficos históricos preservados, **zero screenshots e zero medições atuais**; Chromium sem executável (127), instalação oficial HTTP403, ambiente de navegador não funcional para o ensaio. Não é defeito comprovado do produto nem atestado de correção visual.

### 55.3 Reordenação autorizada e retomada obrigatória

D06 v2 rejeitada formalmente e liberada sem efeito, [recibo histórico](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/evidencias/D06-attempt-v2-blocked.json). Renato aprovou em 30/12 às 08h24 BRT a [transferência obrigatória de T2 a E00](https://github.com/renatoemydio/Kanban-Gepeto/blob/main/boards/trono/KG-TR-FICHA25-001/cobertura/D06-E00-visual-reorder-v1.json), blob `0564bf342aec4c0ead006fb02b94b81575d8c58c`, sem dispensa e sem reescrever contratos. [D06 v3](https://github.com/renatoemydio/Kanban-Gepeto/blob/49e62d86ee0688eff5b2eb2d62f5245c6ab646be/boards/trono/KG-TR-FICHA25-001/evidencias/D06.json), blob `c519a111de8467ec0ed3c1f9e5067dce83e379cb`, aceito e liberado com parecer independente favorável ao diagnóstico.

**RETOMADA E1-05 — E00**, só após D07 aceito e liberado, com as autorizações próprias. Prova obrigatória real: capturas/medições T2, contêiner externo, simetria e margens de Resistências, tipografia, sobreposição e overflow em desktop/mobile e escalas pertinentes; distinguir componente isolado de aplicação completa. Ensaios compostos ainda necessários: recuperação de importação/reload da mesma intenção versus nova operação, CAS HTTP e commit misto, isolamento sintético de contas/coleções, confirmação de crítico/munição por disparo e política de fúria/atividade/duração explicitamente ligada ao relógio; completar saldos das famílias acima só onde não demonstrados. Registrar esperado/observado, versão, logs e limitações, sem repetir positivos válidos. **E00 permanece bloqueado se faltar prova visual real; nenhuma substituição por análise estática, mockup ou imagem simulada.** F02 requer aceitação explícita própria após E00 e demais gates; J00 é gate final distinto. Nenhuma implementação, alteração de ficha real, sessão, código de produção, publicação ou instalação por este parecer. Diagnóstico suficiente no escopo, não homologação funcional.


## 56. Parecer final da Etapa 1 — conclusão diagnóstica delimitada (PROPOSTA)

**Objeto e fundamento.** Propõe-se o encerramento da Etapa 1 exclusivamente quanto à cobertura diagnóstica documentada da Ficha 2.5, sem declarar o motor funcionalmente completo, corrigido ou homologado. Fundamentam o parecer E00 v4, E01 v2, E02 v2 e as quatro submatrizes B/C/D/E referenciadas por identidade, posição, caso e blobs imutáveis em `cobertura/E01-matriz-v2.json` (`5f022396bbca6b32a952d980739bbb52e22495b4`). A revisão adversarial E02 foi favorável à E03 **com ressalvas**, sem impedimento material à conclusão estritamente diagnóstica.

**Cobertura e alcance.** A família B abrange classes, progressões, concessões, perícias e conjuração; C, talentos, magias, pré-requisitos e efeitos; D, combate, condições, equipamentos, inventário e persistência; E, integração transversal, integridade e interface. Das 1.340 posições registradas, 1.340 possuem índice documental, o que não comprova execução correta. Permanecem 656 resíduos individuais classificados e um agregado histórico reconciliado separadamente, totalizando 657 ocorrências documentais, **não 657 defeitos**. As 13, 11 e 3 não correspondências brutas dos ensaios B05, C07 e D06, respectivamente, incluem causas relacionadas, controles exploratórios e aliases não aditivos. Preservam-se os 46 controles anteriores de E00 (17 HTTP/SQLite e 29 mecânicos) e as evidências reais de V4: 12 capturas em Chrome isolado (6 componente, 6 aplicativo sintético), quatro controles de importação compatíveis, uma divergência e uma leitura corroborativa, nove ensaios mecânicos (sete compatíveis e dois candidatos) e quatro sondas do registro. Os controles de V4 não serão somados às contagens documentais; nenhum teste anterior válido foi repetido por mera ordem de catálogo. [Recibo E00](https://github.com/renatoemydio/Kanban-Gepeto/blob/735796ce1226e5cbc076dfae5742a30423560229/boards/trono/KG-TR-FICHA25-001/evidencias/E00.json).

**Falhas comprovadas e correções prioritárias.** Persistem divergências delimitadas na validação histórica de classes, progressões e canais de conjuração, benefícios automáticos, perícias de domínio, redução de falha arcana da Lâmina Arcana, rastreabilidade de conjurações, redução de dano bruto e recuperação de importação após perda de confirmação e recarregamento. Prioridade P0: integridade de aquisição/progressão, identidade durável da operação de importação e contratos de ataque, confirmação de crítico, imunidade do alvo e munição por disparo. Prioridade P1: demais efeitos tipados, escolhas elegíveis, inventário, condições, duração e geometria visual. As rotas compostas ainda não executadas ou não comprovadas em produção permanecem pendências, não falhas universais demonstradas. Em particular, contabilizar a Fúria de bárbaro não demonstrou ativação dos bônus; vínculo da atividade do item ao equipamento não equivale automaticamente a vínculo ao relógio. Não foram demonstrados confirmação integrada de crítico, imunidade do alvo e consumo por disparo: a rota de registro recusa categorias de ataque e crítico; a matemática e os ajustes manuais de lotes foram preservados. As regras de operação que não estavam definidas devem ser deliberadas apenas quando realmente novas. [Matriz B/C/D/E](https://github.com/renatoemydio/Kanban-Gepeto/blob/908b6ec004d3d90a93662c6e57a5b5c80bee3ee9/boards/trono/KG-TR-FICHA25-001/cobertura/E01-matriz-v2.json) e [parecer transversal E02](https://github.com/renatoemydio/Kanban-Gepeto/blob/bbe1d0068e2d0e7e602a479b20eae4a0d72c1e1c/boards/trono/KG-TR-FICHA25-001/evidencias/E02.json).

**Ressalvas D1/T1/T2.** D1 conserva restrição de certificação normativa por fonte primária específica não disponível. T1 dispõe de provas limitadas de integração e persistência sintética, sem equivalência demonstrada com toda a instalação hospedada. T2 possui seis capturas reais do aplicativo completo, confrontadas com o componente, mas mantém divergência de altura/geometria em desktop (+18,1875 a +18,75 px no aplicativo em escala tipográfica 1→1,2), apesar de margens simétricas de 12 px e ausência de transbordamento horizontal no recorte; o resumo móvel foi exibido, trilho oculto e resistência desktop não aplicável ao recorte móvel. Não há homologação móvel geral. Nenhuma dessas ressalvas foi corrigida pela auditoria.

**Decisões preservadas.** Conforme §30, a alternativa A autoriza aquisição extraordinária de talentos mesmo sem pré-requisitos e a aplicação de seus efeitos, com **advertência vermelha consultável**, sem exigir motivo ou narrativa, consumir escolha ordinária, corrigir automaticamente o personagem ou relaxar a integridade técnica. Aquisições ordinárias inválidas continuam recusadas. A revisão **r100** é referência mecânica; **r101** altera somente a denominação, não constituindo correção mecânica.

**Conclusão e autorização.** Recomenda-se o aceite humano da **conclusão diagnóstica delimitada — PROPOSTA**, vinculado à versão E03 v2, ao texto efetivamente acrescentado, à releitura do documento canônico e ao recibo correspondente. Deficiências comprovadas e candidatos não corrigidos permanecem abertos. O aceite E03 **não aprova implementação, alteração de ficha real, migração, efeitos produtivos, homologação funcional, publicação ou dispensa de provas futuras**.

Somente após o aceite e a conciliação do recibo poderá ser liberado **F00**, exclusivamente para elaborar o plano de correções. **F01** tratará apenas de deliberações normativas genuinamente novas; **F02** exigirá autorização específica para implementação; **J00** constituirá decisão posterior e independente de publicação. Nenhuma dessas etapas é executada ou automaticamente aprovada por este parecer.

## 57. Ficha 2.5 — publicação controlada e verificação delimitada · 31/12/2026 (J01/J02)

### 57.1 Ato autorizado, versões e rastreabilidade

O parecer técnico I02 v2 foi aceito por Renato às 03h21 BRT, com ressalvas. O gate J00 recebeu autorização humana específica às 07h27 BRT para publicação controlada, com risco residual expresso e congelamento das alterações durante a verificação. J01 v2 concluiu a implantação no mesmo ambiente e audiência, nova versão hospedada **v47**, estado **SUCCEEDED**, sob `AUTH-FICHA25-J00-ACEITE-20261231-0727`. É a efetivação da Ficha 2.5 no escopo testado; não se confunde com a renomeação histórica r101 nem converte ressalvas diagnósticas em testes universais.

[Recibo J01](https://github.com/renatoemydio/Kanban-Gepeto/blob/c945350ff97e42c479b8efd18645fae844f28a6a/boards/trono/KG-TR-FICHA25-001/evidencias/J01.json), blob `1e42256e18822a10d97121d4643d11bc2d2ddbaa`. Candidato fixado por hash `ba4ffe0d411a531d48236c2e31727b83abc5c421`; fonte oficial hospedada identificada pelo hash `e58d71491a3449293888cf2431be05e27b52f281`; assinatura esperada da aplicação SHA-256 `671043d021360a986ce47e17060c66526a7a3d920cfff3ae3eb0eb977e1d8449`, revisão de aplicação 101. Pacote local de 3.645 arquivos conferido, arquivo SHA-256 `b31357f27c8525e2fd549f45ee781b83153ea3085ce2b7c732cfc06ffa9fae31`; metadado do TAR normalizado salvo SHA-256 (bytes hospedados não recuperados) `6c58ca88745b8764031a364c8a3ca5a0e6a4df917386800632fa9e697c962223`. Provas opacas privadas: `PRIVATE:FICHA25:J01:PACKAGE_AND_POSTLIVE`, SHA-256 do pacote `35e6c1ae4da1cae3402c831d5fb47856c05624590af0cb6f0026f6bcf64e3981`, SHA-256 pós-publicação `612e000a7fb8390e0521e0b5c9c0db6cec7a30387fef6545f45b3f025f1e9e17`. Nenhum endereço privado, fonte integral protegida ou conteúdo bruto de ficha integra este registro.

### 57.2 Evidência de implantação e limites

Na verificação pós-J01, 14 tabelas: 11 anteriores com 323 linhas preservadas exatamente no recorte verificado, três novas vazias. Checkpoint do personagem revisão 328 conferido sem mudança; isto é revisão do dado individual, não revisão de aplicação. Abertura real da ficha de Aelar observada pelo coordenador em somente leitura, sem erro. A publicação não autoriza escrita experimental, alteração de personagem ou execução de sessão. Os testes sintéticos e privados são prova do escopo executado, não certificação de todos os caminhos reais da instalação.

A evidência I02 de 16 famílias, 30 grupos, 43 associações e 199 referências vinculadas revisadas não apresenta defeito material aberto confirmado no recorte testado; não equivale à ausência universal de falhas. H02-C permanece sem execução, 442 posições sem automação e em guarda conservadora (não contá-las como defeitos independentes), fonte normativa específica D1 ainda não comprovada. Orçamento/combinações de espaços, navegadores e dispositivos fora dos recortes não são homologados universalmente.

O backup de 11 tabelas/323 linhas foi recuperado em ensaio local, não restauração integral da instalação hospedada. O pacote de runtime anterior não foi recuperado e a cobertura/estado R2 não foram comprovados; restauração integral do ambiente remoto ainda não demonstrada. Reversão de código não implica reversão da base de dados. O aceite de risco residual J00 não suprime esses limites.

### 57.3 Fechamento documental

**Parecer J02 independente favorável à homologação delimitada da Ficha 2.5 publicada, no escopo efetivamente testado.** Releitura posterior à abertura, em somente leitura, em 31/12/2026 às 07h40 BRT: 26/26 páginas e 14 tabelas exatamente iguais à verificação pós-implantação; 23 páginas das 11 tabelas antigas e 323 linhas idênticas à base pré-implantação; três tabelas adicionadas vazias; checkpoint oficial revisão 328 integralmente idêntico às duas bases de comparação. Metadados, ambiente, política de acesso e assinatura da aplicação permanecem coerentes com J01: v47, revisão 101, fonte e SHA-256 acima. O coordenador observou pessoalmente a abertura de Aelar na interface correta (revisão 101) sem erro; o revisor independente confirmou ausência de deriva documental e de dados depois dessa abertura, não observou a interface pessoalmente. Prova final privada `PRIVATE:FICHA25:J02:FINAL-POST-OPEN`, SHA-256 `955018086d42acdad2d0241109ad696b3ffd63e1165a910a90375b04e00da2ab`.

O censo é comparativo, não snapshot atômico; não houve ensaio de escrita em produção. As limitações da seção anterior permanecem: não se comprova restauração remota integral, arquivo de runtime efetivo não recuperado, inventário R2 desconhecido, H02-C não executado e nenhuma correção universal presumida. O parecer e o aceite de risco residual respaldam homologação limitada; não atestam todos os dispositivos, regras e operações. Registrar encerramento do quadro e liberar o congelamento somente depois de publicação documental autorizada e releitura exata dos bytes, com prova central efetiva da operação, sem dispensar essas ressalvas. Nenhum XP, CP11, andamento narrativo ou alteração de ficha é autorizado por este registro.
