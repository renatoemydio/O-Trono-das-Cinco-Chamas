# Ficha 2.0 — Registro de decisões visuais, auditoria do motor e plano de correção

**Projeto:** O Trono das Cinco Chamas — campanha `1f5b0631-cee3-42a1-aa4a-b7fb67453163`  
**Personagem de referência:** Aelar Valethor — `3ad564a8-ebff-41eb-8cb2-a8e7c1d6f70a`  
**Data do registro:** 22/12/2026  
**Origem:** deliberações e investigações conduzidas em conversa do Projeto ChatGPT nesta data, com referências a conversas anteriores sobre inventário, revisão 98 e revisão 99.  
**Proprietário dos dados mecânicos:** coleção **Ficha 2.0**, vinculada a `https://gerador-de-fichas-2.renatoemydio.chatgpt.site`. Este arquivo é **documento de acompanhamento**, não ficha substituta, regra da casa, autorização de modificação mecânica, adoção de suplemento ou homologação do motor.  
**Repositório documental:** `renatoemydio/O-Trono-das-Cinco-Chamas`, ramo `main`.  
**Estado geral:** desenho do Bloco 1 aprovado com ressalva de alinhamento; etapa 1 (auditoria) ainda incompleta; nenhuma correção de código ou ficha aprovada para execução como efeito deste documento.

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
