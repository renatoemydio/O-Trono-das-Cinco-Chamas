# Etapa 1 · Índice nominal de talentos e prova de aquisição

Parte de [§41 do registro único](AUDITORIA-GERADOR-FICHAS-BLOCO-1-E-MOTOR-2026-12-22.md#41-e1-f01--retomada-documental). Fonte Git: Gerador-de-Campanha, r99. A chave é a última parte do ID em `dist/acervo`: srd:talento para núcleo, livro:talento para sup-, ref-, tattoo-focus e multiattack. Livros numerados segundo indice-complementar.json. Os PDFs são os exemplares do Projeto. A página à esquerda é a do cadastro, a da direita é física, contada de 1. Não reproduzir livros nem assumir que uma ocorrência seja a descrição da regra.

## Como ler
- **±2**: janela nova literal, normalizada sem acentos e pontuação, preservando espaços, admitindo título, nome original, aliases e variante sem parênteses, na página indicada e duas de cada lado. Sinal negativo = falha dessa leitura. Não é o conjunto histórico. Correção de paginação e retirada de separações de sílabas ocorrem apenas na segunda passagem.
- **J** nome normalizado sem espaços perto da referência; **P** ocorrência após compensar quatro páginas do arquivo; **F** outro local (pode ser menção ou tabela); **A** alternativa lexical, confirmar equivalência; **V** inspeção direta descrita na §41. **D** fonte não disponível no conjunto; **X** modelo interno oculto. Uma remissão usa o mesmo identificador canônico no índice complementar; não herda automaticamente edição ou autoridade. Sem remissão não significa sem fonte.
- **Verificador**: predicados em requisitos_talento.py e motor/suplementos.json; ref indica conferir cláusulas próprias do lote 89. Conferência manual não equivale a cálculo. **Teste**: guerreiro humano 1, catálogo real, confirmação, primeira opção ou Evocação de controle; duas chamadas independentes a editar_caracteristica, sem edição persistente. OK = registro aceito com e sem motivo (2 e 1 escolhas restantes e zero pendência automática); PR = recusa por pré-requisito nesse estado, sem atribuir a todas as cláusulas o motivo da recusa; PROG = encaminhado à progressão; MOD = modelo recusado. O resultado é do comando, não aprovação do benefício nem indicação para adquirir. Decisões §§15/19/30 prevalecem sobre a política do programa.
- Fontes 01–16 e respectivos resumos de integridade:

|Nº|Livro|Páginas|SHA-256 do PDF|
|---|---|---|---|
|01|Livro Completo do Guerreiro|166|b190c024976a53f81537b01f6c14c33be36c82346157f2ccbdd9aa8d3da50660|
|02|Livro do Jogador 3.5|268|13c848ce52362df0b91005008c68d7906d60d0ae505d8324d2125845c55c13da|
|03|Livro do Mestre 3.5|328|e9c5249977ec8b25d4688839729e18d2ae9b2584f60a73d38628875e9c3d180b|
|04|Livro dos Monstros 3.5|328|137bf4ff3e80da2269d2ec4d0f47ad82aed9853e336b0f1b4d5beb7654cb56d5|
|05|Livro Completo do Arcano|198|d6d5fd511422a7b5e6a36e4af55532f2157d7ed66293307390da2703c09cdb66|
|06|Livro Completo do Aventureiro|198|e7a49ff61149f2d99ae71e5aef1d28c1ae897e145420ad6ae4a540ffbb73d588|
|07|Livro Completo do Divino|198|e3aa1f0f5344dc9887ab38077b6423fe0fbb4586791dc8e23cabfcdee2e393ee|
|08|Dungeon Master’s Guide II|286|4dae9a424ad3973b5d4514d4cef1b59a2da87acc3f0f9cede9f883e74823249e|
|09|Forgotten Realms · Cenário de Campanha|323|bab8fd40f0a5694a2ab9fd0f6c1711a03a435595ebd3a58b66290cb67ab6eb5c|
|10|Livro do Jogador para Faerûn|194|0dd6e62b89942254310dbfa9f86dd84c28951f446df3bead756f5a5e650dbf39|
|11|Magia de Faerûn|194|b75bf9513a2a55c91ccfd5a50a87d90be966438e7b4a3b7d311e98d588ac2a7f|
|12|Monster Manual II|240|3f907a38aa30da42c718e912e5eec3bc967479c3a135daa7ff1c9f4fea665700|
|13|Monster Manual III|233|e980ea1d161ca610bce0f057aaae1d5859a10696c0f9bf23ced28d09cf52eace|
|14|Monster Manual V|226|93245965670f442f17c507b5720b811ab41b44846c3fba5ab0da4a6a96e0c72e|
|15|Monster Manual IV|222|95710cc35f6d7d9d2c590da13e35a6a6a21b3206ce56b948276b78b13d2374de|
|16|Player’s Handbook II|225|534315423f0a5e9eefa1727b0d4dd37b440d399564789973c59cfe5dfafb8703|

## Identidades

|ID T (sufixo)|Nome no catálogo|Origem→PDF|±2|Verificador|Teste|Remissões por identidade|
|---|---|---|---|---|---|---|
|sup-357|Aleijar|01:100→100/J|+|bab|PR|—|
|sup-358|Arquearia Montada Aprimorada|01:100→100/J|+|feat,feat,skill|PR|—|
|sup-359|Arquearia Zen|01:100→100/J|+|attribute,bab|OK|—|
|sup-360|Arremessar Arma|01:100→100/J|+|attribute,bab|PR|—|
|sup-361|Arremesso Defensivo|01:100→100/J|+|attribute,feat,feat,feat,feat|PR|—|
|sup-362|Ataque Poderoso Predileto|01:100→100/J|+|bab,feat,class|PR|—|
|sup-363|Ataques Atordoantes Adicionais|01:100→100/J|+|bab,feat|PR|—|
|sup-364|Atordoamento Acelerado|01:101→101/J|+|bab,feat,feat|PR|—|
|sup-365|Atordoar com Escudo|01:101→101/J|+|bab,feat,feat|PR|—|
|sup-366|Bloqueio Ambidestro Aprimorado|01:101→101/J|+|attribute,bab,feat,feat|PR|—|
|sup-367|Bloqueio Ambidestro Maior|01:101→101/J|+|attribute,feat,feat,feat,bab|PR|—|
|sup-368|Brado Kiai|01:101→101/J|+|attribute,bab|PR|—|
|sup-369|Brado Kiai Aprimorado|01:101→101/J|+|attribute,bab,feat|PR|—|
|sup-370|Chute Giratório|01:101→101/J|+|attribute,feat,feat|PR|—|
|sup-371|Combater Engajado|01:102→102/J|+|bab|PR|—|
|sup-372|Combater no Solo|01:102→102/J|+|attribute,bab,feat|PR|—|
|sup-373|Congelar o Sangue|01:102→102/J|+|attribute,bab,feat,feat|PR|—|
|sup-374|Cura Veloz|01:103→103/J|+|baseSave|PR|—|
|sup-375|Defesa Aprimorada com Broquel|01:103→103/J|+|feat|PR|—|
|sup-376|Desarmar à Distância|01:103→103/J|+|attribute,bab,feat,feat|PR|—|
|sup-377|Destruição Adicional|01:103→103/J|+|bab|PR|—|
|sup-378|Empunhadura Primata|01:103→103/J|+|bab|OK|—|
|sup-379|Especialização em Combate Aprimorada|01:103→103/J|+|attribute,bab,feat|PR|—|
|sup-380|Falange|01:104→104/J|+|bab,feat|PR|—|
|sup-382|Familiaridade Racial Aprimorada|01:104→104/J|+|bab|OK|—|
|sup-383|Fúria Adicional|01:104→104/J|+|—|OK|—|
|sup-384|Fúria Assustadora|01:105→105/J|+|—|OK|—|
|sup-385|Fúria Destrutiva|01:105→105/J|+|—|OK|—|
|sup-386|Fúria Instantânea|01:105→105/J|+|—|OK|—|
|sup-387|Fúria Prolongada|01:105→105/J|+|—|OK|—|
|sup-388|Garra de Águia|01:105→105/J|+|attribute,feat,feat|PR|—|
|sup-389|Golpe Arcano|01:105→105/J|+|bab|PR|—|
|sup-390|Golpe Arterial|01:105→105/J|+|bab|PR|—|
|sup-391|Golpe Axiomático|01:106→106/J|+|feat|PR|—|
|sup-392|Golpe Cármico|01:106→106/J|+|attribute,feat,feat|PR|—|
|sup-393|Golpe Defensivo|01:106→106/J|+|attribute,attribute,feat,feat|PR|—|
|sup-394|Inimigo Predileto Aprimorado|01:106→106/J|+|bab,class|PR|—|
|sup-395|Investida com Escudo|01:107→107/J|+|bab,feat|PR|—|
|sup-396|Ligeiro|01:107→107/J|+|—|OK|—|
|sup-397|Linha de Frente|01:107→107/J|+|bab,feat|PR|—|
|sup-398|Lutador Astuto|01:107→107/J|+|feat|PR|—|
|sup-399|Lutar em Equipe|01:107→107/J|+|attribute,bab|PR|—|
|sup-400|Olhos na Nuca|01:107→107/J|+|attribute,bab|OK|—|
|sup-401|Pontaria Aguçada|01:107→107/J|+|bab,feat,feat|PR|—|
|sup-402|Presteza|01:107→107/J|+|attribute,feat|PR|—|
|sup-403|Punhos de Ferro|01:107→107/J|+|bab,feat,feat|PR|—|
|sup-404|Resistência Maior|01:108→108/J|+|—|OK|—|
|sup-405|Salto do Louva-a-Deus|01:108→108/J|+|attribute,skill,feat,feat|PR|—|
|sup-406|Saque Relâmpago|01:108→108/J|+|attribute,feat,skill|PR|—|
|sup-407|Separar à Distância|01:108→108/J|+|attribute,feat,feat,bab|PR|—|
|sup-408|Sobrepujar Escudos|01:109→109/J|+|bab,feat|PR|—|
|sup-409|Sucesso Decisivo Poderoso|01:109→109/J|+|bab,feat|PR|—|
|sup-410|Tiro de Imobilização|01:109→109/J|+|attribute,bab,feat,feat|PR|—|
|sup-411|Tiro Rápido Aprimorado|01:109→109/J|+|feat,feat,feat|PR|—|
|sup-412|Toque da Dor|01:109→109/J|+|attribute,bab,feat|PR|—|
|sup-413|Toque do Enfraquecimento|01:109→109/J|+|attribute,bab,feat,feat|PR|—|
|sup-415|Escudo Divino|01:110→110/J|+|feat,turning|PR|—|
|sup-416|Força Divina|01:110→110/J|+|attribute,feat,turning|PR|—|
|sup-417|Purificação Divina|01:110→110/J|+|turning|PR|—|
|sup-418|Resistência Divina|01:110→110/J|+|feat,turning|PR|—|
|sup-419|Tolerância Divina|01:110→110/J|+|turning|PR|—|
|sup-420|Vingança Sagrada|01:110→110/J|+|turning|PR|—|
|sup-422|Alvo Evasivo|01:112→112/J|+|feat,feat,bab|PR|—|
|sup-423|Ave de Rapina|01:112→112/J|+|attribute,skill,bab|PR|—|
|sup-424|Combate Brutal|01:112→112/J|+|feat,feat,bab|PR|—|
|sup-425|Combate Solar|01:113→113/J|+|bab|PR|—|
|sup-426|Combater em Formação|01:113→113/J|+|bab|PR|—|
|sup-429|Investida de Cavalaria|01:114→114/J|+|feat,feat,feat,bab|PR|—|
|sup-430|Ruína dos Gigantes|01:114→114/J|+|skill,bab|PR|—|
|sup-431|Tropa de Choque|01:114→114/J|+|feat,feat,bab|PR|—|
|sup-432|Alabarda Giratória|01:116→116/J|+|feat,feat,feat|PR|—|
|sup-433|Bigorna do Trovão|01:116→116/J|+|attribute,feat,feat,feat,feat,feat|PR|—|
|sup-434|Cajado Veloz|01:116→116/J|+|feat,feat,feat,feat|PR|—|
|sup-435|Espada Alta, Machado Baixo|01:116→116/J|+|feat,feat,feat,feat|PR|—|
|sup-437|Lâmina do Martelo|01:117→117/J|+|attribute,feat,feat,feat,feat|PR|—|
|sup-438|Lua Crescente|01:117→117/J|+|feat,feat,feat,feat,feat|PR|—|
|sup-439|Maça Relâmpago|01:117→117/J|+|feat,feat,feat|PR|—|
|sup-440|Presa do Urso|01:117→117/J|+|attribute,feat,feat,feat,feat|PR|—|
|sup-441|Rede e Tridente|01:117→117/J|+|attribute,feat,feat,feat|PR|—|
|sup-442|Três Montanhas|01:117→117/J|+|attribute,feat,feat,feat,feat|PR|—|
|sup-517|Armadura de Pele|01:155→155/J|+|level|PR|—|
|sup-518|Arquearia em Combate|01:155→155/J|+|level,feat,feat,feat|PR|—|
|sup-519|Especialização Épica em Combate|01:156→156/J|+|level,attribute,feat,bab|PR|—|
|sup-520|Intuição em Combate (épico)|01:156→156/J|+|level,feat,feat,bab|PR|—|
|sup-521|Redução de Dano|01:156→156/J|+|level,attribute|PR|—|
|sup-522|Cavaleiro Lendário|01:157→157/J|+|level,skill|PR|—|
|sup-523|Combater com Duas Armas Perfeito|01:157→157/J|+|level,attribute,feat,feat,feat|PR|—|
|sup-524|Foco em Arma Épico|01:157→157/J|+|level,feat,feat|PR|—|
|sup-525|Poderio Épico|01:157→157/J|+|level|PR|—|
|sup-526|Separar Épico|01:157→157/J|+|level,attribute,feat,feat,feat|PR|—|
|sup-527|Usar Arma Gigante|01:157→157/J|+|level,attribute,feat,bab|PR|—|
|sup-528|Vitalidade Épica|01:157→157/J|+|level|PR|—|
|quicken-spell|Acelerar Magia|02:74→78/P|–|—|OK|02:78|
|acrobatic|Acrobático|02:75→79/P|+|—|OK|02:79|
|agile|Ágil|02:75→79/P|+|—|OK|02:79|
|animal-affinity|Afinidade com Animais|02:75→79/P|–|—|OK|02:79|
|improved-grapple|Agarrar Aprimorado|02:75→79/P|–|attribute,feat|PR|02:79|
|improved-shield-bash|Ataque com Escudo Aprimorado|02:75→79/P|–|feat|PR|02:79|
|improved-unarmed-strike|Ataque Desarmado Aprimorado|02:75→79/P|–|—|OK|02:79|
|magical-aptitude|Aptidão Mágica|02:75→79/P|+|—|OK|02:79|
|mounted-archery|Arquearia Montada|02:75→79/P|–|skill,feat|PR|02:79|
|snatch-arrows|Apanhar Objetos|02:75→79/P|–|attribute,feat,feat|PR|02:79|
|spring-attack|Ataque em Movimento|02:75→79/P|–|attribute,feat,feat,bab|PR|02:79|
|stunning-fist|Ataque Atordoante|02:75→79/P|–|attribute,attribute,feat,bab|PR|02:79|
|weapon-finesse|Acuidade com Arma|02:75→79/P|–|bab|OK|02:79|
|whirlwind-attack|Ataque Giratório|02:75→79/P|–|attribute,attribute,feat,feat,feat,feat,bab|PR|02:79|
|widen-spell|Ampliar Magia|02:75→79/P|–|—|OK|02:79|
|athletic|Atlético|02:78→82/P|+|—|OK|02:82|
|enlarge-spell|Aumentar Magia|02:78→82/P|–|—|OK|02:82|
|greater-two-weapon-fighting|Combater com Duas Armas Maior|02:78→82/P|–|attribute,feat,feat,bab|PR|02:82|
|improved-counterspell|Contramágica Aprimorada|02:78→82/P|+|—|OK|02:82 09:35|
|improved-overrun|Atropelar Aprimorado|02:78→82/P|+|attribute,feat|PR|02:82|
|improved-two-weapon-fighting|Combater com Duas Armas Aprimorado|02:78→82/P|+|attribute,feat,bab|PR|02:82|
|mounted-combat|Combate Montado|02:78→82/P|+|skill|PR|02:82|
|power-attack|Ataque Poderoso|02:78→82/P|+|attribute|OK|02:82|
|run|Corrida|02:78→82/P|+|—|OK|02:82|
|self-sufficient|Auto-Suficiente|02:78→82/P|+|—|OK|02:82|
|two-weapon-defense|Bloqueio Ambidestro|02:78→82/P|+|attribute,feat|PR|02:82|
|two-weapon-fighting|Combater com Duas Armas|02:78→82/P|+|attribute|PR|02:82|
|craft-magic-arms-and-armor|Criar Armaduras e Armas Mágicas|02:79→83/P|+|caster|PR|02:83|
|craft-rod|Criar Bastão|02:79→83/P|+|caster|PR|02:83|
|craft-staff|Criar Cajado|02:79→83/P|+|caster|PR|02:83|
|craft-wand|Criar Varinha|02:79→83/P|+|caster|PR|02:83|
|craft-wondrous-item|Criar Item Maravilhoso|02:79→83/P|+|caster|PR|02:83|
|deflect-arrows|Desviar Objetos|02:79→83/P|+|attribute,feat|PR|02:83|
|diehard|Duro de Matar|02:79→83/P|+|feat|PR|02:83|
|diligent|Diligente|02:79→83/P|+|—|OK|02:83|
|improved-disarm|Desarme Aprimorado|02:79→83/P|+|attribute,feat|PR|02:83|
|nimble-fingers|Dedos Lépidos|02:79→83/P|+|—|OK|02:83|
|spell-mastery|Dominar Magia|02:79→83/P|+|mago|PR|02:83|
|combat-expertise|Especialização em Combate|02:80→84/P|+|attribute|OK|02:84|
|greater-weapon-specialization|Especialização em Arma Maior|02:80→84/P|+|manual,feat,feat,feat,guerreiro|PR|02:84|
|heighten-spell|Elevar Magia|02:80→84/P|+|—|OK|02:84|
|improved-bull-rush|Encontrão Aprimorado|02:80→84/P|+|attribute,feat|PR|02:84|
|scribe-scroll|Escrever Pergaminho|02:80→84/P|+|caster|PR|02:84|
|weapon-specialization|Especialização em Arma|02:80→84/P|+|manual,feat,guerreiro|PR|02:84|
|deceitful|Fraudulento|02:81→85/P|+|—|OK|02:85|
|dodge|Esquiva|02:81→85/P|+|attribute|PR|02:85|
|eschew-materials|Ignorar Componentes Materiais|02:81→85/P|+|—|OK|02:85|
|extend-spell|Estender Magia|02:81→85/P|+|—|OK|02:85|
|extra-turning|Expulsão Adicional|02:81→85/P|+|turning|PR|02:85|
|forge-ring|Forjar Anel|02:81→85/P|+|caster|PR|02:85|
|great-fortitude|Fortitude Maior|02:81→85/P|+|—|OK|02:85|
|greater-spell-focus|Foco em Magia Maior|02:81→85/P|+|feat|PR|02:85 09:37|
|greater-weapon-focus|Foco em Arma Maior|02:81→85/P|+|manual,feat,guerreiro|PR|02:85|
|improved-feint|Fintar Aprimorado|02:81→85/P|+|attribute,feat|PR|02:85|
|improved-turning|Expulsão Aprimorada|02:81→85/P|+|turning|PR|02:85|
|skill-focus|Foco em Perícia|02:81→85/P|+|—|OK|02:85|
|spell-focus|Foco em Magia|02:81→85/P|+|—|OK|02:85|
|weapon-focus|Foco em Arma|02:81→85/P|+|manual,bab|OK|02:85|
|blind-fight|Lutar às Cegas|02:82→86/P|+|—|OK|02:86|
|combat-casting|Magias em Combate|02:82→86/P|–|—|OK|02:86|
|deft-hands|Mãos Leves|02:82→86/P|+|—|OK|02:86|
|greater-spell-penetration|Magia Penetrante Maior|02:82→86/P|+|feat|PR|02:86 09:38|
|improved-initiative|Iniciativa Aprimorada|02:82→86/P|+|—|OK|02:86|
|improved-trip|Imobilização Aprimorada|02:82→86/P|+|attribute,feat|PR|02:86|
|investigator|Investigador|02:82→86/P|+|—|OK|02:86|
|leadership|Liderança|02:82→86/P|+|level|PR|02:86 03:110|
|natural-spell|Magia Natural|02:82→86/P|+|attribute,wildShape|PR|02:86|
|ride-by-attack|Investida Montada|02:82→86/P|+|skill,feat|PR|02:86|
|silent-spell|Magia Silenciosa|02:82→86/P|+|—|OK|02:86|
|spell-penetration|Magia Penetrante|02:82→86/P|+|—|OK|02:86|
|spirited-charge|Investida Implacável|02:82→86/P|+|skill,feat,feat|PR|02:86|
|still-spell|Magia sem Gestos|02:82→86/P|+|—|OK|02:86|
|alertness|Prontidão|02:83→87/P|+|—|OK|02:87|
|augment-summoning|Potencializar Invocação|02:83→87/P|+|feat|PR|02:87|
|brew-potion|Preparar Poção|02:83→87/P|+|caster|PR|02:87|
|empower-spell|Potencializar Magia|02:83→87/P|+|—|OK|02:87|
|maximize-spell|Maximizar Magia|02:83→87/P|+|—|OK|02:87|
|mobility|Mobilidade|02:83→87/P|+|attribute,feat|PR|02:87|
|negotiator|Negociador|02:83→87/P|+|—|OK|02:87|
|persuasive|Persuasivo|02:83→87/P|+|—|OK|02:87|
|rapid-reload|Rapidez de Recarga|02:83→87/P|+|manual|OK|02:87|
|track|Rastrear|02:83→87/P|+|—|OK|02:87|
|trample|Pisotear|02:83→87/P|–|skill,feat|PR|02:87|
|combat-reflexes|Reflexos de Combate|02:84→88/P|–|—|OK|02:88|
|far-shot|Tiro Longo|02:84→88/P|–|feat|PR|02:88|
|improved-critical|Sucesso Decisivo Aprimorado|02:84→88/P|–|manual,bab|PR|02:88|
|improved-sunder|Separar Aprimorado|02:84→88/P|–|attribute,feat|PR|02:88|
|lightning-reflexes|Reflexos Rápidos|02:84→88/P|–|—|OK|02:88|
|point-blank-shot|Tiro Certeiro|02:84→88/P|–|—|OK|02:88|
|quick-draw|Saque Rápido|02:84→88/P|–|bab|OK|02:88|
|shot-on-the-run|Tiro em Movimento|02:84→88/P|–|attribute,feat,feat,feat,bab|PR|02:88|
|stealthy|Sorrateiro|02:84→88/P|–|—|OK|02:88 09:37|
|cleave|Trespassar|02:85→89/P|–|attribute,feat|PR|02:89|
|endurance|Tolerância|02:85→85/A|+|—|OK|02:89|
|great-cleave|Trespassar Maior|02:85→89/P|–|attribute,feat,feat,bab|PR|02:89|
|improved-precise-shot|Tiro Preciso Aprimorado|02:85→89/P|–|attribute,feat,feat,bab|PR|02:89|
|manyshot|Tiro Múltiplo|02:85→89/P|–|attribute,feat,feat,bab|PR|02:89|
|martial-weapon-proficiency|Usar Arma Comum|02:85→89/P|–|—|OK|02:89|
|precise-shot|Tiro Preciso|02:85→89/P|–|feat|PR|02:89|
|rapid-shot|Tiro Rápido|02:85→89/P|–|attribute,feat|PR|02:89|
|armor-proficiency-heavy|Usar Armadura (Pesada)|02:86→90/P|–|feat,feat|PR|02:90|
|armor-proficiency-light|Usar Armadura (Leve)|02:86→90/P|–|—|OK|02:90|
|armor-proficiency-medium|Usar Armadura (Média)|02:86→90/P|–|feat|PR|02:90|
|exotic-weapon-proficiency|Usar Armas Exóticas|02:86→90/P|–|bab,exoticStrength|OK|02:90|
|iron-will|Vontade de Ferro|02:86→90/P|–|—|OK|02:90|
|shield-proficiency|Usar Escudo|02:86→90/P|–|—|OK|02:90|
|simple-weapon-proficiency|Usar Armas Simples|02:86→90/P|–|—|OK|02:90|
|toughness|Vitalidade|02:86→90/P|–|—|OK|02:90|
|tower-shield-proficiency|Usar Escudo de Corpo|02:86→90/P|–|feat|PR|02:90|
|tattoo-focus|Foco em Tatuagem|03:191→195/V|–|—|OK|—|
|sup-2642|Ataque Atordoante Aprimorado|03:213→213/J|+|level,attribute,attribute,feat,feat|PR|—|
|sup-2643|Ataque Furtivo Aprimorado|03:213→213/J|+|level|PR|—|
|sup-2644|Capacidade Mágica Aprimorada|03:213→213/J|+|level|PR|—|
|sup-2645|Conhecimento Mágico|03:213→213/J|+|level|PR|—|
|sup-2646|Destruição Maior|03:213→213/J|+|level,attribute|PR|—|
|sup-2647|Expulsão Planar|03:214→214/J|+|level,attribute,attribute|PR|—|
|sup-2648|Forma Selvagem Elemental Aprimorada|03:214→214/J|+|level,attribute|PR|—|
|sup-2649|Fúria Aterradora|03:214→214/J|+|level,skill|PR|—|
|sup-2650|Inimigo Predileto Aprimorado (épico)|03:214→214/J|+|level|PR|—|
|sup-2651|Inspiração Duradoura|03:214→214/J|+|level,skill|PR|—|
|sup-2652|Magia do Familiar|03:214→214/J|+|level|PR|—|
|sup-2653|Metamagia Aprimorada|03:214→214/J|+|level,skill,featGroup|PR|—|
|sup-2654|Sucesso Decisivo Avassalador|03:214→214/J|+|level,attribute,feat,feat,feat,feat,feat|PR|—|
|multiattack|Ataques Múltiplos|04:304→304/J|+|naturalWeapons|PR|—|
|ref-4768|Acelerar habilidade similar à magia|04:308→308/J|+|ref|OK|—|
|ref-4769|Arma natural aprimorada|04:308→308/J|+|ref|PR|—|
|ref-4770|Armadura natural aprimorada|04:308→308/J|+|ref|PR|—|
|ref-4771|Arrebatar|04:308→308/J|+|ref|OK|—|
|ref-4773|Combater com múltiplas armas|04:309→309/J|+|ref|PR|—|
|ref-4774|Fabricar constructo|04:309→309/J|+|ref|PR|—|
|ref-4775|Foco em habilidade|04:309→309/J|+|ref|OK|—|
|ref-4776|Golpe Avassalador|04:309→309/J|+|ref|PR|—|
|ref-4777|Inversão|04:309→309/J|+|ref|OK|—|
|ref-4778|Investida aérea|04:309→309/J|+|ref|OK|—|
|ref-4779|Pairar|04:309→309/J|+|ref|OK|—|
|ref-4780|Potencializar habilidade similar a magia|04:309→309/J|+|ref|OK|—|
|sup-5108|Acelerar Súbito|05:77→77/J|+|feat,feat,feat,feat,feat,feat|PR|—|
|sup-5109|Alma do Norte|05:77→77/J|+|—|OK|—|
|sup-5111|Ampliar Magia Súbito|05:79→79/J|+|—|OK|—|
|sup-5112|Ancestral Dracônico|05:79→79/J|+|class|PR|—|
|sup-5113|Assombração Noturna|05:80→80/J|+|—|OK|—|
|sup-5114|Ataque com Varinha|05:80→80/J|+|skill|PR|—|
|sup-5115|Comunicador|05:80→80/J|+|—|OK|—|
|sup-5116|Conhecimento Negro de Moil|05:80→80/J|+|feat,caster|PR|—|
|sup-5117|Conjurador Bélico|05:80→80/J|+|—|OK|—|
|sup-5119|Corrente de Magia|05:81→81/J|+|featGroup|PR|—|
|sup-5120|Criar Magia Contingente|05:81→81/J|+|caster|PR|—|
|sup-5121|Defesa Arcana|05:81→81/J|+|feat|PR|—|
|sup-5122|Dividir Raio|05:81→81/J|+|featGroup|PR|—|
|sup-5123|Elevar Habilidade Similar a Magia|05:81→81/J|+|—|OK|—|
|sup-5124|Esculpir Magia|05:81→81/J|+|featGroup|PR|—|
|sup-5125|Especialização em Magias à Distância|05:82→82/J|+|caster,feat|PR|—|
|sup-5126|Especialização em Magias de Toque|05:82→82/J|+|caster|PR|—|
|sup-5127|Espírito Guardião|05:82→82/J|+|—|OK|—|
|sup-5128|Estender Súbito|05:82→82/J|+|—|OK|—|
|sup-5129|Fortificar Magia|05:82→82/J|+|—|OK|—|
|sup-5130|Garras Dracônicas|05:82→82/J|+|feat|PR|—|
|sup-5131|Invocação Adicional|05:82→82/J|+|—|OK|—|
|sup-5132|Legado Dracônico|05:82→82/J|+|featGroup|PR|—|
|sup-5133|Lugar Adicional|05:82→82/J|+|caster|PR|—|
|sup-5134|Maestria Arcana|05:83→83/J|+|—|OK|—|
|sup-5135|Magia Adicional|05:83→83/J|+|caster|PR|—|
|sup-5136|Magia Cooperativa|05:83→83/J|+|featGroup|PR|—|
|sup-5137|Magia Explosiva|05:83→83/J|+|—|OK|—|
|sup-5139|Magia do Santuário|05:84→84/J|+|featGroup|PR|—|
|sup-5142|Magia Secreta Adicional|05:84→84/J|+|—|OK|—|
|sup-5143|Magia Sem Gestos Súbita|05:84→84/J|+|—|OK|—|
|sup-5145|Manipulador Arrojado de Varinhas|05:85→85/J|+|feat,skill|PR|—|
|sup-5146|Mãos Místicas|05:85→85/J|+|—|OK|—|
|sup-5148|Maximizar Habilidade Similar a Magia|05:85→85/J|+|—|OK|—|
|sup-5149|Maximizar Súbito|05:86→86/J|+|featGroup|PR|—|
|sup-5150|Mesclar Energias|05:86→86/J|+|feat|PR|—|
|sup-5151|Nascido dos Três Trovões|05:86→86/J|+|skill,feat|PR|—|
|sup-5152|Nascido na Necrópole|05:86→86/J|+|—|OK|—|
|sup-5153|Obter Familiar|05:86→86/J|+|skill,caster|PR|—|
|sup-5154|Pele Dracônica|05:86→86/J|+|feat|PR|—|
|sup-5155|Penetrar Camuflagem Mágica|05:86→86/J|+|attribute,feat|PR|—|
|sup-5156|Penetrar Proteção Mágica|05:87→87/J|+|attribute|PR|—|
|sup-5157|Poder Dracônico|05:87→87/J|+|feat|PR|—|
|sup-5158|Portador da Varinha Dupla|05:87→87/J|+|feat,feat|PR|—|
|sup-5159|Potencializar Súbito|05:87→87/J|+|featGroup|PR|—|
|sup-5161|Presença Dracônica|05:87→87/J|+|feat|PR|—|
|sup-5162|Repetir Magia|05:87→87/J|+|featGroup|PR|—|
|sup-5163|Resistência Dracônica|05:87→87/J|+|feat|PR|—|
|sup-5165|Senhor do Suprafrio|05:88→88/J|+|skill,feat|PR|—|
|sup-5166|Silenciar Súbito|05:88→88/J|+|—|OK|—|
|sup-5167|Sopro Dracônico|05:88→88/J|+|feat|PR|—|
|sup-5168|Substituir Energia|05:88→88/J|+|skill,featGroup|PR|—|
|sup-5169|Substituir por Contusão|05:88→88/J|+|skill,featGroup|PR|—|
|sup-5170|Vantagem Adicional|05:88→88/J|+|—|OK|—|
|sup-5171|Visionário|05:88→88/J|+|—|OK|—|
|sup-5172|Voo Dracônico|05:88→88/J|+|feat|PR|—|
|sup-5466|Aprendiz Precoce|05:185→185/J|+|—|OK|—|
|sup-5467|Mago Colegiado|05:185→185/J|+|attribute,class|PR|—|
|sup-5471|Acelerar Magia Automático|05:194→194/J|+|level,skill,feat|PR|—|
|sup-10324|Foco em Magia Épico|05:195→195/J|+|level,feat|PR|—|
|sup-5472|Aprimorar Magia|05:195→195/J|+|level,feat|PR|—|
|sup-5473|Magia Sem Gestos Automática|05:195→195/J|+|level,skill,feat|PR|—|
|sup-5474|Magia Silenciosa Automática|05:195→195/J|+|level,skill,feat|PR|—|
|sup-10325|Magia Penetrante Épica|05:196→196/J|+|level,feat|PR|—|
|sup-10326|Magias em Combate Aprimorado|05:196→196/J|+|level,skill,feat|PR|—|
|sup-10327|Mestre em Cajado|05:196→196/J|+|level,skill,feat|PR|—|
|sup-10328|Mestre em Varinha|05:196→196/J|+|level,skill,feat|PR|—|
|sup-5760|Armadilheiro Tático|06:107→107/J|+|—|OK|—|
|sup-5762|Arremesso Poderoso|06:107→107/J|+|attribute,feat|PR|—|
|sup-5764|Artista Devotado|06:109→109/J|+|class,class|PR|—|
|sup-5765|Artista Versátil|06:109→109/J|+|skill|PR|—|
|sup-5766|Ataque Arrasador|06:110→110/J|+|caster|PR|—|
|sup-5767|Ataque Duplo|06:110→110/J|+|feat,feat|PR|—|
|sup-5768|Avaliar Item Mágico|06:110→110/J|+|skill,skill,skill|PR|—|
|sup-5769|Caçador Asceta|06:110→110/J|+|feat,class|PR|—|
|sup-5770|Canção Duradoura|06:110→110/J|+|—|OK|—|
|sup-5771|Cavaleiro Asceta|06:110→110/J|+|feat|PR|—|
|sup-5772|Combater com Duas Armas Grandes|06:111→111/J|+|attribute,feat|PR|—|
|sup-5773|Concentração Extraordinária|06:111→111/J|+|skill|PR|—|
|sup-5774|Conhecimento Obscuro|06:111→111/J|+|—|OK|—|
|sup-5775|Conjuração em Movimento|06:111→111/J|+|skill|PR|—|
|sup-5776|Disfarçar Magia|06:111→111/J|+|skill|PR|—|
|sup-5777|Distração Aprimorada|06:111→111/J|+|skill|PR|—|
|sup-5778|Especialista Tático|06:112→112/J|+|attribute,bab,feat|PR|—|
|sup-5779|Faz-Tudo|06:112→112/J|+|attribute|OK|—|
|sup-5780|Golpe Desconcertante|06:112→112/J|+|bab|PR|—|
|sup-5781|Golpe Hábil|06:112→112/J|+|attribute,feat,skill|PR|—|
|sup-5782|Golpe Mortal|06:112→112/J|+|bab,feat|PR|—|
|sup-5783|Incitar|06:112→112/J|+|attribute,bab|PR|—|
|sup-5784|Infra-Som|06:112→112/J|+|skill|PR|—|
|sup-5785|Inquisidor Devotado|06:113→113/J|+|—|OK|—|
|sup-5786|Intuição em Combate|06:113→113/J|+|bab,skill|PR|—|
|sup-5787|Ladino Asceta|06:113→113/J|+|feat|PR|—|
|sup-5788|Mago Asceta|06:114→114/J|+|feat|PR|—|
|sup-5789|Mente Aberta|06:114→114/J|+|—|PROG|—|
|sup-5790|Mergulho de Proteção|06:114→114/J|+|baseSave|PR|—|
|sup-5791|Mira Arcana Extraordinária|06:114→114/J|+|skill|PR|—|
|sup-5792|Música Adicional|06:114→114/J|+|—|OK|—|
|sup-5793|Natação Aprimorada|06:115→115/J|+|skill|PR|—|
|sup-5794|Oportunismo Hábil|06:115→115/J|+|attribute,feat|PR|—|
|sup-5795|Ouvidos Verdes|06:115→115/J|+|skill|PR|—|
|sup-5796|Ouvir o Invisível|06:115→115/J|+|feat,skill|PR|—|
|sup-5797|Personalidade Forte|06:115→115/J|+|attribute|PR|—|
|sup-5798|Rastreador Devotado|06:115→115/J|+|feat|PR|—|
|sup-5799|Reconhecimento Rápido|06:115→115/J|+|skill,skill|PR|—|
|sup-5800|Cântico da Pele Férrea|06:116→116/J|+|skill|PR|—|
|sup-5801|Reflexos Visionários|06:116→116/J|+|—|OK|—|
|sup-5802|Saltar e Golpear|06:116→116/J|+|feat,skill|PR|—|
|sup-5803|Salto Símio|06:116→116/J|+|skill,skill|PR|—|
|sup-5804|Senso do Perigo|06:116→116/J|+|feat|PR|—|
|sup-5805|Vínculo Natural|06:116→116/J|+|animalCompanion|PR|—|
|sup-5806|Voo Aprimorado|06:116→116/J|+|—|OK|—|
|sup-5807|Agarrar Selvagem|06:117→117/J|+|wildShape|PR|—|
|sup-5808|Cântico de Fortitude|06:117→117/J|+|skill|PR|—|
|sup-5809|Magia Lírica|06:117→117/J|+|skill|PR|—|
|sup-5810|Escalar como um Gorila|06:118→118/J|+|wildShape|PR|—|
|sup-5811|Faro|06:118→118/J|+|wildShape|PR|—|
|sup-5812|Sentido Cego|06:118→118/J|+|skill,wildShape|PR|—|
|sup-5813|Visão da Águia|06:118→118/J|+|wildShape,skill|PR|—|
|sup-5814|Visão do Puma|06:118→118/J|+|wildShape,skill|PR|—|
|sup-6014|Acrobata Lendário|06:195→195/J|+|level,attribute,skill,skill|PR|—|
|sup-6015|Alquimia Aumentada|06:195→195/J|+|level,attribute,skill|PR|—|
|sup-6016|Ataque Súbito Aprimorado|06:195→195/A|+|level|PR|—|
|sup-6017|Escalador Lendário|06:196→196/J|+|level,attribute,skill,skill|PR|—|
|sup-6018|Escaramuça Aprimorada|06:196→196/J|+|level|PR|—|
|sup-6019|Esquiva Épica|06:196→196/J|+|level,attribute,skill,feat|PR|—|
|sup-6020|Foco em Perícia Épico|06:196→196/J|+|level,selectedSkill|PR|—|
|sup-6021|Inspirar o Grupo|06:196→196/J|+|level,skill|PR|—|
|sup-6022|Poliglota|06:196→196/J|+|level,attribute|PR|—|
|sup-6023|Rastreador Lendário|06:196→196/J|+|level,attribute,skill,skill,feat|PR|—|
|sup-6024|Reputação Épica|06:196→196/J|+|level|PR|—|
|sup-6025|Saltador Lendário|06:196→196/J|+|level,skill|PR|—|
|sup-6249|Acelerar Expulsão|07:83→83/J|+|turning|PR|—|
|sup-6250|Armas Gloriosas|07:83→83/J|+|turning|PR|—|
|sup-6251|Asas da Águia|07:83→83/J|+|wildShape|PR|—|
|sup-6252|Bote do Leão|07:83→83/J|+|wildShape|PR|—|
|sup-6254|Consagrar Magia|07:83→83/J|+|—|OK|—|
|sup-6255|Corromper Magia|07:83→83/J|+|—|OK|—|
|sup-6256|Couro de Elefante|07:84→84/J|+|wildShape|PR|—|
|sup-6257|Cura Ampliada|07:84→84/J|+|skill|PR|—|
|sup-6258|Cura Elemental|07:84→84/J|+|—|OK|—|
|sup-6259|Cura Espontânea|07:84→84/J|+|attribute,skill|PR|—|
|sup-6260|Cura Sagrada|07:84→84/J|+|skill,turning|PR|—|
|sup-6261|Destruir Aprimorado|07:84→84/J|+|attribute|PR|—|
|sup-6262|Destruir Elementais|07:85→85/J|+|—|OK|—|
|sup-6263|Discípulo Arcano|07:85→85/J|+|skill,skill|PR|—|
|sup-6264|Discípulo do Sol|07:85→85/J|+|turning|PR|—|
|sup-6265|Domínio Espontâneo|07:86→86/J|+|turning,domain|PR|—|
|sup-6266|Fé Verdadeira|07:86→86/J|+|—|OK|—|
|sup-6267|Ferocidade do Javali|07:86→86/J|+|wildShape|PR|—|
|sup-6268|Foco em Domínio|07:86→86/J|+|domain|PR|—|
|sup-6269|Foco em Magia de tendência|07:86→86/A|+|descriptor|PR|—|
|sup-6270|Forma Selvagem Acelerada|07:86→86/J|+|attribute,wildShape|PR|—|
|sup-6271|Forma Selvagem Adicional|07:86→86/J|+|wildShape|PR|—|
|sup-6272|Fúria do Carcaju|07:86→86/J|+|wildShape|PR|—|
|sup-6273|Garras do Urso|07:86→86/J|+|wildShape|PR|—|
|sup-6274|Impulso Profano|07:86→86/J|+|turning|PR|—|
|sup-6275|Impulso Sagrado|07:88→88/J|+|turning|PR|—|
|sup-6276|Infligir Espontâneo|07:88→88/J|+|attribute,skill|PR|—|
|sup-6277|Invocação Espontânea|07:88→88/J|+|attribute,skill|PR|—|
|sup-6278|Magia de Alcance|07:88→88/J|+|—|OK|—|
|sup-6279|Magia Rápida|07:88→88/J|+|turning|PR|—|
|sup-6281|Metamagia Divina|07:88→88/J|+|turning,knownMetamagic|PR|—|
|sup-6282|Nadar como um Peixe|07:88→88/J|+|wildShape|PR|—|
|sup-6283|Poder Mágico Divino|07:89→89/J|+|turning|PR|—|
|sup-6284|Potencializar Expulsão|07:89→89/J|+|turning|PR|—|
|sup-6285|Resistência do Carvalho|07:89→89/J|+|wildShape|PR|—|
|sup-6286|Santificar Relíquia|07:89→89/J|+|—|OK|—|
|sup-6287|Velocidade do Guepardo|07:89→89/J|+|wildShape|PR|—|
|sup-6292|Veneno da Serpente|07:90→90/J|+|wildShape|PR|—|
|sup-6296|Aura de Energia Positiva|07:93→93/J|+|level,attribute|PR|—|
|sup-6298|Domínio Adicional|07:94→94/J|+|level,attribute|PR|—|
|sup-6299|Explosão de Energia Negativa|07:94→94/J|+|level,attribute,alignment|PR|—|
|sup-6300|Forma Selvagem de Bestas Mágicas|07:94→94/J|+|level,attribute,skill|PR|—|
|sup-6301|Golpe Espectral|07:94→94/J|+|level,attribute|PR|—|
|sup-6302|Golpe Profano|07:94→94/J|+|level,alignment|PR|—|
|sup-6303|Golpe Sagrado|07:94→94/J|+|level,alignment|PR|—|
|sup-6304|Maestria dos Mortos-Vivos|07:94→94/J|+|level,attribute|PR|—|
|sup-6305|Zona da Criação de Mortos-Vivos|07:94→94/J|+|level,attribute,feat|PR|—|
|sup-6796|Apprentice|08:176→176/J|+|—|OK|—|
|sup-6797|Mentor|08:176→176/J|+|—|OK|—|
|sup-6816|Business Savvy|08:184→184/J|+|feat|PR|—|
|sup-6885|Favored in Guild|08:227→227/J|+|—|OK|—|
|sup-6886|Guildmaster|08:228→228/J|+|feat,feat|PR|—|
|sup-6891|Truebond|08:232→232/J|+|level|PR|—|
|sup-7800|Alienígena|10:38→32/F|–|race|PR|—|
|sup-7803|Arremessar Machado|10:38→37/J|+|race|OK|—|
|sup-7807|Bravo|10:39→37/J|+|race|OK|—|
|sup-7815|Coração da Forja|10:40→37/F|–|race|PR|—|
|sup-7821|Esfaquear|10:40→41/J|+|race|OK|—|
|sup-7822|Estabilidade|10:41→42/J|+|race|OK|—|
|sup-7829|Gêmeos do Trovão|10:42→3/F|–|race|PR|—|
|sup-7830|Herança Naval|10:42→37/F|–|race|OK|—|
|sup-7831|Incansável|10:42→32/F|–|race|OK|—|
|sup-7832|Inscrever Runa|10:43→36/F|–|attribute,caster|PR|—|
|sup-7833|Investida Furiosa|10:43→37/F|–|race|OK|—|
|sup-7834|Ira Aterrorizante|10:43→37/F|–|race|OK|—|
|sup-7836|Maestria dos Portais|10:43→36/F|–|feat|PR|—|
|sup-7839|Magia no Sangue|10:44→37/F|–|race|PR|—|
|sup-7846|Mateiro|10:45→37/F|–|race|OK|—|
|sup-7847|Mente Sobre a Matéria|10:45→37/F|–|race|OK|—|
|sup-7851|Pés Ligeiros|10:46→46/J|+|race|OK|—|
|sup-7853|Rápido e Silencioso|10:46→46/J|–|race|OK|—|
|sup-7855|Resistir a Venenos|10:47→32/F|–|race|OK|—|
|sup-7856|Resoluto|10:47→47/J|+|race|OK|—|
|sup-7882|Iniciado de Bane|10:80→102/F|–|initiate|PR|—|
|sup-7883|Iniciado de Cyric|10:80→80/J|+|initiate|PR|—|
|sup-7884|Iniciado de Gond|10:81→81/J|+|initiate|PR|—|
|sup-7885|Iniciado de Helm|10:81→101/F|–|initiate|PR|—|
|sup-7886|Iniciado de Ilmater|10:81→107/F|–|initiate|PR|—|
|sup-7887|Iniciado de Lathander|10:81→105/F|–|initiate|PR|—|
|sup-7888|Iniciado de Malar|10:81→101/F|–|initiate|PR|—|
|sup-7890|Iniciado de Mystra|10:81→105/F|–|initiate|PR|—|
|sup-7889|Iniciado da Natureza|10:82→82/J|–|initiate|PR|—|
|sup-7891|Iniciado de Selûne|10:82→118/F|–|initiate|PR|—|
|sup-7892|Iniciado de Tyr|10:82→106/F|–|initiate|PR|—|
|sup-8101|Acesso à Fonte de Magia Aprimorado|10:136→35/F|–|level,skill,skill|PR|—|
|sup-8102|Aprimorar Efeito|10:136→130/F|–|level,skill,skill,feat|PR|—|
|sup-8103|Armazenagem Épica do Fogo Primordial|10:136→135/J|–|level,skill,feat|PR|—|
|sup-8104|Contramágica Épica|10:136→132/F|–|level,skill,feat,feat,feat,feat|PR|—|
|sup-8106|Especialização na Arma Predileta|10:137→132/F|–|level,feat,feat|PR|—|
|sup-8107|Golpe Axiomático (épico)|10:137→131/A|–|level,alignment|PR|—|
|sup-8108|Inscrever Runa Épica|10:137→129/F|–|level,attribute,feat|PR|—|
|sup-8109|Magia Penetrante Divina|10:137→133/F|–|level,attribute,domain,descriptor|PR|—|
|sup-8110|Metamágica Cooperativa Aprimorada|10:137→130/F|–|level,skill,feat,feat,feat|PR|—|
|sup-8111|Roubo de Magia Aprimorado|10:137→137/V|–|level,skill,skill,feat|PR|—|
|sup-8170|Benção das Sete Irmãs|10:178→178/J|+|alignment|PR|—|
|sup-8171|Benção de Lliira|10:178→35/F|–|skill,alignment|PR|—|
|sup-8172|Dom do Discernimento|10:178→4/F|–|alignment|PR|—|
|sup-8173|Favorito dos Zulkires|10:178→178/J|+|alignment|PR|—|
|sup-8175|Mordida de Aranha|10:179→36/F|–|alignment|PR|—|
|sup-8176|Toque do Ódio|10:179→179/J|+|alignment|PR|—|
|ref-9140|Improved Toughness|13:208→208/J|+|ref|OK|13:208 14:206 15:203|
|ref-9142|Powerful Charge|13:208→208/J|+|ref|OK|—|
|sup-9333|Daunting Presence|14:81→81/J|+|attribute,bab|PR|—|
|sup-9337|Battle Magic Tactics|14:85→85/J|+|skill,caster|PR|—|
|sup-9353|Kuo-Toan Monasticism|14:98→98/J|+|—|OK|—|
|sup-9354|Mind-Shattering Strike|14:98→98/J|+|feat,feat|PR|—|
|sup-9362|Sense Quintessence|14:111→111/J|+|—|OK|—|
|sup-9731|Clinging Breath|15:202→202/J|+|attribute|PR|—|
|sup-9734|Githyanki Battlecaster|15:202→202/J|+|bab|PR|—|
|sup-9735|Githyanki Dragonrider|15:202→202/J|+|skill|PR|—|
|sup-9738|Lingering Breath|15:203→203/J|+|attribute,feat|PR|—|
|sup-9959|Acrobatic Strike|16:71→71/J|+|skill|PR|—|
|sup-9960|Active Shield Defense|16:71→71/J|+|feat|PR|—|
|sup-9961|Adaptable Flanker|16:71→71/J|+|feat,feat,bab|PR|—|
|sup-9963|Agile Shield Fighter|16:74→74/J|+|feat,feat|PR|—|
|sup-9964|Arcane Accompaniment|16:74→74/J|+|skill,feat,caster|PR|—|
|sup-9965|Arcane Consumption|16:74→74/J|+|feat,feat,caster|PR|—|
|sup-9966|Arcane Flourish|16:74→74/J|+|skill,caster|PR|—|
|sup-9967|Arcane Thesis|16:74→74/J|+|skill|PR|—|
|sup-9968|Arcane Toughness|16:75→75/J|+|feat,caster|PR|—|
|sup-9969|Armor Specialization|16:75→75/J|+|bab|PR|—|
|sup-9970|Battle Dancer|16:75→75/J|+|bab|PR|—|
|sup-9971|Bonded Familiar|16:75→75/J|+|—|OK|—|
|sup-9972|Bounding Assault|16:75→75/J|+|attribute,feat,feat,feat,bab|PR|—|
|sup-9973|Brutal Strike|16:76→76/J|+|attribute,feat,bab|PR|—|
|sup-9974|Combat Acrobat|16:76→76/J|+|skill,skill|PR|—|
|sup-9975|Combat Familiar|16:76→76/J|+|caster|PR|—|
|sup-9976|Combat Tactician|16:77→77/J|+|attribute,feat,bab|PR|—|
|sup-9977|Cometary Collision|16:77→77/J|+|attribute,feat,feat|PR|—|
|sup-9978|Companion Spellbond|16:77→77/J|+|—|OK|—|
|sup-9979|Crossbow Sniper|16:77→77/J|+|feat,bab|PR|—|
|sup-9980|Crushing Strike|16:78→78/J|+|feat,feat,feat,bab|PR|—|
|sup-9981|Cunning Evasion|16:78→78/J|+|skill|PR|—|
|sup-9982|Dampen Spell|16:78→78/J|+|feat|PR|—|
|sup-9983|Deadeye Shot|16:78→78/J|+|feat,feat,bab|PR|—|
|sup-9984|Defensive Sweep|16:78→78/J|+|bab|PR|—|
|sup-9985|Driving Attack|16:78→78/J|+|feat,feat,feat,bab|PR|—|
|sup-9986|Elven Spell Lore|16:78→78/J|+|skill|PR|—|
|sup-9987|Fade Into Violence|16:79→79/J|+|skill,skill|PR|—|
|sup-9988|Fiery Fist|16:79→79/J|+|attribute,attribute,feat,feat,bab|PR|—|
|sup-9989|Fiery Ki Defense|16:79→79/J|+|attribute,attribute,feat,feat,bab,feat|PR|—|
|sup-9990|Flay|16:79→79/J|+|attribute,feat|PR|—|
|sup-9991|Grenadier|16:79→79/J|+|—|OK|—|
|sup-9992|Hindering Opportunist|16:79→79/J|+|feat,bab|PR|—|
|sup-9993|Intimidating Strike|16:79→79/J|+|skill|PR|—|
|sup-10000|Mad Foam Rager|16:80→80/J|+|—|OK|—|
|sup-10001|Master Manipulator|16:80→80/J|+|attribute,skill|PR|—|
|sup-9994|Indomitable Soul|16:80→80/J|+|feat,feat|PR|—|
|sup-9995|Keen-Eared Scout|16:80→80/J|+|skill|PR|—|
|sup-9996|Ki Blast|16:80→80/J|+|attribute,attribute,feat,feat,bab,feat|PR|—|
|sup-9997|Leap Of The Heavens|16:80→80/J|+|skill|PR|—|
|sup-9998|Lunging Strike|16:80→80/J|+|bab|PR|—|
|sup-9999|Lurking Familiar|16:80→80/J|+|feat,caster|PR|—|
|sup-10002|Melee Evasion|16:81→81/J|+|attribute,attribute,feat,feat|PR|—|
|sup-10003|Melee Weapon Mastery|16:81→81/J|+|feat,feat,bab,sharedWeapon|PR|—|
|sup-10004|Overwhelming Assault|16:81→81/J|+|bab|PR|—|
|sup-10005|Penetrating Shot|16:81→81/J|+|attribute,feat,bab|PR|—|
|sup-10006|Ranged Weapon Mastery|16:82→82/J|+|feat,feat,bab,sharedWeapon|PR|—|
|sup-10007|Rapid Blitz|16:82→82/J|+|attribute,feat,feat,feat,feat,bab|PR|—|
|sup-10008|Robilar's Gambit|16:82→82/V|–|feat,bab|PR|—|
|sup-10009|Shield Sling|16:82→82/J|+|feat,feat,bab|PR|—|
|sup-10010|Shield Specialization|16:82→82/J|+|—|OK|—|
|sup-10011|Shield Ward|16:82→82/J|+|feat|PR|—|
|sup-10012|Short Haft|16:82→82/J|+|feat,bab|PR|—|
|sup-10013|Slashing Flurry|16:82→82/J|+|feat,feat,feat,bab|PR|—|
|sup-10014|Spectral Skirmisher|16:83→83/J|+|bab|PR|—|
|sup-10015|Spell-Linked Familiar|16:83→83/J|+|caster|PR|—|
|sup-10016|Stalwart Defense|16:83→83/J|+|feat,feat,bab|PR|—|
|sup-10017|Steadfast Determination|16:83→83/J|+|feat|PR|—|
|sup-10018|Telling Blow|16:83→83/J|+|—|OK|—|
|sup-10019|Trophy Collector|16:83→83/J|+|skill|PR|—|
|sup-10020|Tumbling Feint|16:84→84/J|+|skill,skill|PR|—|
|sup-10021|Two-Weapon Pounce|16:84→84/J|+|bab|PR|—|
|sup-10022|Two-Weapon Rend|16:84→84/J|+|bab|PR|—|
|sup-10023|Vatic Gaze|16:85→85/J|+|caster|PR|—|
|sup-10024|Versatile Unarmed Strike|16:85→85/J|+|feat|PR|—|
|sup-10025|Vexing Flanker|16:85→85/J|+|feat|PR|—|
|sup-10026|Wanderer's Diplomacy|16:85→85/V|–|—|OK|—|
|sup-10027|Water Splitting Stone|16:85→85/J|+|feat,bab|PR|—|
|sup-10028|Weapon Supremacy|16:85→85/J|+|feat,feat,feat,feat,class|PR|—|
|sup-10029|Combat Awareness|16:86→86/J|+|attribute,feat,feat,bab|PR|—|
|sup-10030|Ritual Blessing|16:86→86/J|+|skill|PR|—|
|sup-10031|Ritual Blood Bonds|16:86→86/J|+|skill|PR|—|
|sup-10034|Combat Defense|16:87→87/J|+|attribute,attribute,feat,feat,bab|PR|—|
|sup-10035|Combat Focus|16:87→87/J|+|attribute|OK|—|
|sup-10036|Combat Stability|16:87→87/J|+|attribute,feat,bab|PR|—|
|sup-10037|Combat Strike|16:87→87/J|+|attribute,feat,bab,featGroup|PR|—|
|sup-10038|Combat Vigor|16:88→88/J|+|attribute,feat,bab|PR|—|
|sup-10039|Divine Armor|16:88→88/J|+|turning,caster|PR|—|
|sup-10040|Divine Fortune|16:88→88/J|+|turning,caster|PR|—|
|sup-10041|Divine Justice|16:88→88/J|+|turning|PR|—|
|sup-10042|Divine Ward|16:88→88/J|+|turning|PR|—|
|sup-10044|Profane Aura|16:89→89/J|+|turning,caster|PR|—|
|sup-10045|Sacred Healing|16:89→89/J|+|turning|PR|—|
|sup-10046|Sacred Purification|16:89→89/J|+|feat,turning|PR|—|
|sup-10047|Sacred Radiance|16:89→89/J|+|turning,caster|PR|—|
|sup-10049|Celestial Sorcerer Aura|16:90→90/J|+|feat,class|PR|—|
|sup-10050|Celestial Sorcerer Heritage|16:90→90/J|+|class|PR|—|
|sup-10051|Celestial Sorcerer Lance|16:90→90/J|+|feat,class|PR|—|
|sup-10052|Celestial Sorcerer Lore|16:90→90/J|+|feat,class,featGroup|PR|—|
|sup-10053|Blistering Spell|16:91→91/J|+|—|OK|—|
|sup-10054|Celestial Sorcerer Wings|16:91→91/J|+|feat,class|PR|—|
|sup-10055|Earthbound Spell|16:91→91/J|+|—|OK|—|
|sup-10056|Flash Frost Spell|16:91→91/J|+|—|OK|—|
|sup-10057|Infernal Sorcerer Eyes|16:91→91/J|+|feat,class|PR|—|
|sup-10058|Infernal Sorcerer Heritage|16:91→91/J|+|class|PR|—|
|sup-10059|Infernal Sorcerer Howl|16:91→91/J|+|feat,class|PR|—|
|sup-10060|Infernal Sorcerer Resistance|16:91→91/J|+|feat,class|PR|—|
|sup-10063|Blood-Spiked Charger|16:92→92/J|+|attribute,feat,feat,bab|PR|—|
|sup-10064|Imbued Summoning|16:92→92/J|+|feat,feat|PR|—|
|sup-10065|Smiting Spell|16:92→92/J|+|bab,caster|PR|—|
|sup-10066|Combat Cloak Expert|16:93→93/J|+|attribute,attribute,feat,feat,bab|PR|—|
|sup-10067|Combat Panache|16:93→93/J|+|skill,skill,skill|PR|—|
|sup-10068|Einhander|16:94→94/J|+|skill,bab|PR|—|
|sup-10069|Mad Alchemist|16:94→94/J|+|skill,feat|PR|—|
|sup-10070|Shadow Striker|16:94→94/J|+|skill,skill|PR|—|
|sup-10331|Armamento Somático (Somatic Weaponry)|CM:47→—/D|–|skill,skill|PR|—|
|feat-name|Nome do Talento|SR:—→—/X|–|—|MOD|—|
|improved-familiar|Familiar Aprimorado|03:204→204/V|–|manual,manual,manual|OK|03:204 09:36|

## E1-03 · Conciliação diagnóstica 30/12/2026 (preserva índice nominal r99)

C00/C01: 579 identidades, 577 fontes localizadas, molde `feat-name` separado, D1 não localizado. 46 identidades textuais e nove cláusulas manuais revisadas sem somar as categorias; 939 predicados anteriores preservados. §§30 e 33.4: a aquisição ordinária e a concessão extraordinária têm resultados e políticas distintos. C07 E01 confirma negativa ordinária; E02 rejeitou indevidamente a concessão extraordinária com justificativa (esperava-se não rejeitar); E03 fixture excepcional ativa, E04 falta de aviso no consumidor específico. M012: AF1/3/9 mantiveram chance total 30%, esperadas 20/15/0. ST04 não aceita parâmetro de classe selecionada; NC04 Selûne, T04 Rapid Spell são fronteiras de aplicação e seleção. C02 cruza 27 referências diretas e 17 delegadas, cinco controles escalares anteriores reutilizados; C03 preserva especialização, regional/origem, raça e iniciados, sem prometer automatização de toda condição. `sup-10331` permanece LD: Complete Mage p. 47 ausente; os predicados observados com Concentração 4→5 e Identificar Magia fixo 5 e a indicação gestual permanecem evidência parcial, não reconstrução da regra. C07 NC04 efeito fonte-vinculado de Selûne, T04 seleção de Magia Rápida, D01–04 uso diário e E01–04 separados dos controles de habilitação. Não alterar os marcadores históricos da tabela original. As 30 identidades de metamagia suplementar foram classificadas em sete usos diários, um consumível, dezesseis ajustes fixos de espaço, um variável e cinco contextuais/zero, conforme C05; isto não é contagem de implementações faltantes. Ver recibos C01–C07 e §54 central; nenhuma alteração normativa ou implementação efetuada.
