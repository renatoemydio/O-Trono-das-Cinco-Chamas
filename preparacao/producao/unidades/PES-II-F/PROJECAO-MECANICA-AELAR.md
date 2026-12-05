# Projeção mecânica de Aelar Valethor — PES-II-F-R02

## 1. Identidade e prova de leitura

Aelar Valethor, elfo do sol, ranger 1, ficha de jogador com `character_id` e `technical_id` `3ad564a8-ebff-41eb-8cb2-a8e7c1d6f70a`. O vínculo documental resolve esse par no escopo `1f5b0631-cee3-42a1-aa4a-b7fb67453163`. [Publicação do vínculo](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/dd3d3e3860c9e0d807c62bd3bffdfa5bbb0dcc7c).

- **Revisão 2 da ficha.** A exportação entregue pelo proprietário contém 53.298 bytes de estado comprimido. O SHA-256 calculado, `87b9bd39e979ce731303c178f6f9dc9b1595fbcfdb14f71d2fc7d8b050f9a7dd`, coincide com a exportação, com a leitura autenticada de R01 e com a prova de preservação do recibo `5c656d4c-079b-4c8c-81c3-d976d5d69582`. [Conferência de R01](VINCULOS-E-CONFERENCIA-OPERACIONAL.md) · [Recibo de conciliação da identidade](../../../../governanca/direcao/REGISTRO-CONCILIACAO-IDENTIDADE-FICHA.md).
- **Motor da instalação vigente.** A instalação `appgprj_6b12f3b1c5b081919b2becf8804d763f` informou revisão 59 e contrato 1. O manifesto e a publicação 5 apontam para a fonte `5a5ed4bc4921eabd1fc96bd4daf2874fce9b2e34`. O programa oficial `scripts/operar-campanha.py` validou o estado e calculou a projeção no modo `inspect`, com `payload=null` e SHA-256 de entrada confirmado na saída. O identificador do motor foi `ficha-2/sha256:b675002c0f9591740a7d052226ab56554e111e7f4662f1863e986d12fe3e7b05`. [Manifesto da coleção](https://github.com/renatoemydio/Gerador-de-Campanha/blob/main/integracoes/ficha-2.0/BASE-COLECAO.json).
- A verificação de prontidão do programa reportou `nivel` e `equipamento` porque a consulta de uma ficha existente não envia alvo ou escolhas de um rascunho de criação. A projeção registrou o nível atual e o equipamento existente. A ficha segue como fonte do estado e dos saldos.

## 2. Estado projetado na revisão 2

| Aspecto | Resultado |
| --- | --- |
| Atributos atuais | Força 16 (+3), Destreza 17 (+3), Constituição 14 (+2), Inteligência 20 (+5), Sabedoria 15 (+2), Carisma 13 (+1). |
| Vida e condições | 10/10 pontos de vida (PV), 0 de dano não letal, sem PV temporários ou condições ativas na projeção. |
| Defesas | Classe de Armadura (CA) sem Destreza 13. CA normal e de toque indeterminadas pelo limite de Destreza dependente da carga. Fortitude +4, Reflexos +5, Vontade +2. A projeção não atribui resistência à magia. |
| Iniciativa e progressão | Iniciativa +7, bônus base de ataque (BBA) +1, 0 pontos de experiência (XP). O próximo limiar projetado é 1.000 XP. |
| Equipamento e carga | Armadura leve de couro batido em uso (+3 de armadura), espadas longa e curta empunhadas, arco longo composto transportado e duas reservas de 20 flechas. O arpéu também está no inventário. |
| Movimento e carga | Deslocamento terrestre base 9 m. Subtotal conhecido de 24,9 kg. Falta o peso unitário da aljava comum, deixando pendentes o peso total, a faixa de carga e o deslocamento efetivo. Limites projetados de carga leve, média e pesada de 38 kg, 76,5 kg e 115 kg, respectivamente. |
| Recursos e moedas | 285 peças de ouro e 5 de prata nos itens de moeda. Cura +4 (2 graduações). As duas reservas de flechas são consumíveis e somam 40 na revisão lida. |
| Talento e classe | Iniciativa Aprimorada, Rastrear, Empatia com a natureza e Inimigo predileto selecionado como humanoide humano. A projeção da classe indica proficiência com armas simples e comuns, armadura leve e escudos exceto escudo de corpo. |
| Magia e companheiros | Nível de conjurador 0, sem espaços ou magias preparadas. A projeção de companheiros está vazia. |
| Idiomas | A lista individual de idiomas da projeção está vazia. Comum e Élfico constam da regra racial carregada. Idiomas adicionais dependem de confirmação individual. |

A aljava sem peso deixa pendente a penalidade dependente da carga. Esconder-se, Furtividade e Saltar registram 4 graduações cada, com total indeterminado. Nas defesas, a mesma lacuna aparece como `carga_para_limite_destreza`. Adestrar Animais, Conhecimento (arcano), Conhecimento (masmorras), Conhecimento (planos), Decifrar Escrita e Identificar Magia aparecem sem graduação e sem total calculado.

| Perícia relevante | Graduações | Total |
| --- | ---: | ---: |
| Conhecimento (geografia) | 4 | +9 |
| Observar e Ouvir | 4 em cada | +8 em cada |
| Procurar | 0 | +7 |
| Sobrevivência | 4 | +6 |
| Conhecimento (natureza) | 2 | +7 |
| Conhecimento (história) | 1 | +6 |
| Cavalgar | 4 | +7 |
| Usar Cordas | 2 | +5 |
| Blefar | 2 | +3 |
| Diplomacia e Obter Informação | 0 em cada | +1 em cada |

## 3. Ataques consultados no próprio motor

O modo de consulta calculou a configuração salva com as duas espadas. A consulta ao perfil salvo Arco recuperou o valor de referência do arco com os seletores de distância e munição ainda vazios. As consultas devolveram o mesmo hash do estado e nenhum pedido de gravação.

| Situação consultada | Arma | Ataque | Dano | Crítico |
| --- | --- | ---: | --- | --- |
| Ataque total, mão principal | Espada longa | +0 | 1d8+3 | 19–20 ×2 |
| Ataque total, mão secundária | Espada curta | −4 | 1d6+1 | 19–20 ×2 |
| Perfil salvo Arco, incremento de 33 m | Arco longo composto | +4 de referência | 1d8 | 20 ×3 |

O arco é opção de troca de armamento. A referência do perfil é anterior aos ajustes de distância e munição de um disparo concreto. Os valores das espadas descrevem o ataque total com as duas armas. O estilo de combate concedido pela classe é regra de 2º nível. Companheiro animal e progressão de magia pertencem às regras do 4º nível, com os requisitos próprios. [Protocolo T09/T10](../../../concepcao/06A/03-DEPENDENCIAS-E-VALIDACAO.md).

## 4. Implicações para T09 e T10

- **T09.** Observar, Ouvir, Procurar, Sobrevivência e os conhecimentos calculados dão base a testes de reconhecimento, investigação e retirada. Os testes que dependem de CA normal ou de toque, deslocamento efetivo ou dos totais de furtividade e salto precisam de dados completos de carga. Cavalgar +7 é uma capacidade individual. Disponibilidade de montaria, aliado, intérprete ou serviço depende da situação verificada. O bônus de inimigo predileto requer o tipo de alvo selecionado.
- **T10.** O ponto de partida comprovado é um ranger de nível 1 com 0 XP, equipamento e recursos próprios. A projeção fornece a base inicial ao teste de percursos, custos, riscos e oportunidades reais. A equipe de direção conserva a decisão sobre a composição e a demonstração de oportunidades de progressão.
