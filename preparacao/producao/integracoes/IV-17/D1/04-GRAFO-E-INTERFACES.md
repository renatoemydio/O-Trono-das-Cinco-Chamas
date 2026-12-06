# IV-17-D1-R01 — Grafo de integração proposto

Não publicar diretamente nos proprietários. Corte 1372 CV, 1 Eleasis como parâmetro de preparação, não acontecimento. Base autorizada 2af3e8fd952a10dc5ccee77f82a3a9b312c83a52; revisão de leitura 46cb3bbaad7a7fbb266f3ebe9e3cacfbf1f089cc. Reaproveitamento controlado da pesquisa de campanha: [PES-II-D/16-GRAFO-E-CONCILIACAO-CARTOGRAFICA.md](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/blob/46cb3bbaad7a7fbb266f3ebe9e3cacfbf1f089cc/preparacao/producao/unidades/PES-II-D/16-GRAFO-E-CONCILIACAO-CARTOGRAFICA.md) (blob `1198ea979a5e0fa547b0bb09fecfa82a19bd06d3`); retificações de [PES-II-D/18-AUDITORIA-COMPLEMENTAR-R02.md](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/blob/46cb3bbaad7a7fbb266f3ebe9e3cacfbf1f089cc/preparacao/producao/unidades/PES-II-D/18-AUDITORIA-COMPLEMENTAR-R02.md) (blob `73e44246e7df72b6f449068eadad490cc4e8bf13`) prevalecem. A inspeção visual citada no corpo é a da pesquisa anterior, não uma nova inspeção pelo conciliador.

## Precedência obrigatória para a condução

- Quatro folhas representam três níveis. Grade da fonte de 3 m equivale a duas casas de 1,5 m na tática. Encaixe M3N/M3S pelas bordas, nunca igualar pixels. Não reconstruir mapas ausentes ou adicionar marca N.
- 34F origem → 69 destino; não há retorno automático. 34G/I porta de mão única de sul para norte, observação que prevalece sobre seta pouco legível. 27A poço local. 30: duas referências a leste contra uma a oeste; conservar a divergência, sem fixar implantação nova.
- 60A ↔ 60B: a comprovação gráfica D/18 distingue o aposento estreito a oeste e suas portas (sul e sudeste); não fundir ambos. 64: corredor oeste e passagem secreta a leste para o Sargauth por texto, não por junção visual da água; 51 ↔ 64 é portal distinto, acionado pelos degraus inferiores/disco, não piscina.
- N1/25: cinco ocorrências físicas, duas 24/26, uma oeste de 24, uma abaixo/sudoeste e uma sul junto Y; conservar cinco estoques/estados. STX são escadas terminais distintas, em 14 e ao sul de 12; bloqueadas. P: múltiplas entradas não multiplicam toca/ocupante; XZ é saída. Não inserir arco de retorno não provado.
- A/B N1↔N2 bloqueadas; C/D N2↔N3 geometricamente indicadas, operabilidade futura não certificada. Escada secreta 20↔46 distinta de B; 15C→44, 8B→50, 52→Xoblob, 65→Colinas dos Ratos e 31→porão Portal Bocejante não tornam portais recíprocos. 36A↔superfície somente se acessível. 2T A/B/C/D/G recíprocos; E/F unilaterais.
- Cada aresta precisa de estado físico, lado, condição/gatilho, informação adquirida e saída. Descobrir uma passagem não autoriza atravessá-la; passagem na água não equivale a natação possível. Não converter trilha de processo em aresta.

## Grafo-base recuperado com substituições locais

Texto de trabalho preexistente D/16 mantido para não perder arestas; quando houver leitura conflitante, as retificações acima governam. As ocorrências não individualizadas em D/16 não recebem novos IDs nem coordenadas fictícias. Não certifica exaustão de quadrículas ou reconstituição visual.

# PES-II-D-R02 — Conciliação cartográfica e grafo de relações

Pesquisa P1, complemento a 01–15. Inspeção visual das quatro folhas: M1/M2, 4179 × 6385/6384 px, seis recortes sobrepostos por folha; M3N 1869 × 2844, M3S 1881 × 2871, duas metades sobrepostas por folha e detalhe ampliado de 64. Conferidos GUA f19 e AV f2,34,35. Não reconstruir mapa original, nem emitir identificadores canônicos. Este grafo opera na escala dos setores, chaves, acessos nomeados e interfaces de circulação. Não é uma matriz digital de cada quadrícula ou de todos os cruzamentos anônimos.

## Convenção de leitura

Quadrícula original: 3 metros, legenda M1, usada nas quatro folhas e nas plantas internas onde expressa. Escalas em metro e não tamanho de imagem. Norte pela rosa dos ventos; nas folhas de N3 a indicação de encaixe na borda é que governa, não o alinhamento arbitrário de coordenadas de arquivos com resoluções diferentes.

| Símbolo | Relação a registrar | Implicação para acesso |
|---|---|---|
| Porta; porta de mão única; S; S com seta | Aresta física; sentido permitido; segredo; combinação segredo/sentido | Porta não garante aberta; posição, lado, fechadura e informação são campos distintos. |
| Poço/armadilha aberto ou coberto; poço circular | Queda, obstrução ou descida vertical local | Não é conexão inter-níveis sem texto ou remissão. Coberto não significa visível ao explorador. |
| Lagoa/fonte; água; corrente | Área aquática e direção de fluxo | Navegação, natação, mergulho e circulação de água não equivalem. |
| Pilar, estátua, balista | Elemento espacial/ameaça potencial | Não inferir criatura, dispositivo ou ação sem a chave. |
| Pedregulhos; barreira XXX; parede em queda | Obstrução, estado dinâmico | Atravessar, escavar, desarmar e contornar são operações distintas. |
| Cortina; cortina da escuridão | Divisória material ou efeito mágico | Escuridão não é rocha; visibilidade, magia e trânsito têm condições próprias. |
| Escada e rampa com seta vermelha | Descida na direção da seta; diferença de cota | Seta de desnível não é porta unidirecional. A escada que atravessa limite de folha só liga níveis se houver referência de destino. |
| Passagem inferior tracejada | Sobreposição horizontal em cotas diferentes | Cruzamento em planta NÃO é vértice de junção. |
| Laranja, amarelo, verde | Aposento principal; área de interesse; área de teleportador | Cor é índice editorial, não condição de visibilidade dos jogadores. Os teleportadores não estão demarcados no chão do cenário. |
| Áreas claras sem chave, rocha escura | Espaço cartografado sem descrição; maciço | Preservar topologia desenhada sem inventar ocupante/uso; não conectar através do maciço. |

Convenções nas tabelas: **F** = conexão física desenhada ou descrita; **V** = desnível/vertical; **P** = portal; **H** = circulação hidráulica; **I** = relação informativa ou causal, não caminho. Seta dupla = geometria de ida e volta sem garantia de disponibilidade; seta simples = direção expressa; “?” = disponibilidade ou destino indeterminado. Todas as arestas são conhecimento de pesquisa/mestre, não mapa mental do personagem. Para adquirir informação: observação após acesso (O), descoberta/exame (D), testemunho/mapa (T), revelação de mestre não adquirida (R). A fonte pode exigir mais de um. A passagem por um corredor anônimo entre pontos não é adjacência de porta com porta.

## 1. Nível 1 — mapa M1, conexão dos setores descritos

As 42 chaves e as subchaves abaixo foram confrontadas com a folha e com 07–08. As áreas sem chave formam extensas redes ao norte/oeste, leste e sul, com cavernas naturais no sudeste. Não tratar a distribuição dos aposentos laranja como caminho linear obrigatório. Recortes noroeste/nordeste: 33–42, saída A e malha sem chave; centro oeste/centro leste: 1–15, 23–32, 38–42 e letras; sul oeste/sul leste: 16–22, K/U/V, escada B, cavernas. Chaves de múltipla incidência são tipos/ocorrências, não uma sala teleportada entre todas as marcas.

| Nós e conexões (M1) | Natureza e disponibilidade | Informação / referência |
|---|---|---|
| Entrada ↔ corredor em L ↔ 1; entrada ↔ corredor norte; corredor ↔ D/E | F/V: poço seco; porta secreta de mão única junto à entrada, abertura apenas pelo norte; D e E atrás de S; 1 em cruzamento com degraus. Não ligar o poço de água da taverna a este por mera proximidade. | O/D/R; GUA f9,19; d06. |
| 1 ↔ 2 (a oeste); 2 ↔ circulação oeste; 3 ↔ 4; corredores adjacentes ↔ 5 | F/V: 2 é faixa alongada de pilares, 1 tem rampas/escadas; 3–4 recintos contíguos com abertura indicada; 5 em ramal ao sul. Zona de magia morta da 1 não é pedra. | O/D; d07. |
| corredor de 5/6A → 6B; 6B ↔ rede 6C/6D/6E/6F | P seguido de F: 6A é ativação, não passagem física direta entre blocos laranja; 6D termina em beco. 6F é barreira dinâmica. A abertura depende da chave. | R/D; GUA f22–24; d07. |
| 7 ↔ corredores que levam a 9 e G; corredor do 7 ↔ H/M e 6F; 9 ↔ passagem 8A/8B; 8B → N2/50 | F/V e P: a passagem inferior tracejada de 8A cruza sem junção direta; ramo leste 8B é portal, desnível e perigo próprio. | O/R; d06–07. |
| corredor sob/cruzando 8A ↔ 10A ↔ 10B ↔ 10C | F, segmento em L, não conexão ao portal acima; 10C terminal. | O/D; d07. |
| 11 ↔ 12 | F: corredor amplo laranja desemboca diretamente no recinto; caminhos laterais têm portas próprias. XX na circulação paralela é ponto de chegada separado, não saída de 11. | O/R; d07–08. |
| corredor leste de 11/12 ↔ 13A; 13A ↔ 13B; circulação 13 ↔ 14/STX | F/S: 13A e B delimitadas pelo segredo, caminho separado da galeria de 14. STX é escada bloqueada por desabamento, não saída assegurada. | D/R; d07–08. |
| corredor sul de 13 ↔ 15A ↔ 15B ↔ 15C → N2/44 | F/P: portas da sequência, última parede oeste é portal unilateral; não conectar a N1/42. | D/R; GUA f11–12, d07,09. |
| circulação sul de 12 ↔ 16 ↔ 16A ↔ 16B ↔ 16C | F/V: fonte e escada/rampa de descida; sequência laranja em cotas locais. Não usar cavernas do sudeste como atalho através da rocha. | O/D; d07. |
| corredor de K1/K2 ↔ TA/U ↔ 17/18 | F: U, 17 e 18 são recintos empilhados na planta, acessos pelas laterais, não atravessar paredes pelo alinhamento dos números; 18 poço circular. TA separado, destino outro TA. | O/D/R; d07–08. |
| corredor O/TA ↔ 19; TE1 adjacente à borda norte de 19 | F/P: posição da zona verde é relação espacial, não portal do recinto inteiro. | O/R; d07–08. |
| 20 ↔ 20A; 20 ↔ N2/46; circulação abaixo de 20 ↔ escada B | F/S/V: segredo entre 20/20A; escada secreta no interior da estátua liga 46 e não coincide com escada B desenhada a sudeste de 20A. B está bloqueada conforme f13. | D/R; d07,09. |
| corredor ao sul/leste de 20 ↔ 21A ↔ 21B; 21A ↔ 21C; trono → alternativa | F/V/P: duas derivações do complexo, 21B abaixo na planta com degraus, 21C a leste. Trono tem destinos variáveis, não os ativa todos. | O/D/R; d08. |
| circulação oeste de 20 ↔ 22 | F: câmara terminal, acesso norte. XZ e segredos próximos são outros pontos, não conexão direta por parede. | O/R; d08. |
| 23 ↔ 23A ↔ 23B ↔ 24A ↔ 24; 24 ↔ 24B/24C/24D | F/V/P: Escada Quebrada, circulação da rota do Forte Garfo-Sul e poço circular. 24B/C/D por portas/ramos separados; 23B portal direcional só pela sequência descrita/AV f34. 23 rumo Cidadela condicionada a Guarda. | O/D/T/R; d06,08. |
| 24 ↔ 25 (ocorrências) ↔ circulação 26/27/29 | F: cinco marcas laranja 25 no núcleo oeste/centro (duas junto de 24/26 e três mais ao sul/oeste); portas e segredos distinguem os depósitos, não fundir cinco posições. 26 parede em queda separa trechos. 29 ramal a oeste de 23B. | O/D/R; d08, M1-centro oeste. |
| 27A ↔ 27B ↔ 27C; 27A ↔ 27D ↔ 27E | F/V: degraus e poço coberto em 27A, 27D degraus internos; S para 27E. A planta não autoriza ignorar sequência de provas/segredos. | O/D; d08. |
| circulação norte/oeste de 30 ↔ 28 por S; circulação 23B ↔ 29; corredores de 27B ↔ 30 → Cormyr | F/P: 28 sala pequena com acesso secreto; 30 forma irregular com área verde; inscrição/gatilho distingue portal de caminho físico. | D/R; d08 e AV4. |
| corredor transversal norte de 30 ↔ 31 → porão Portal Bocejante | F/V/H: rampa/escadas/água, ida comprovada, não retorno livre. | O/D; d06,08. |
| 32A ↔ 32B por porta oeste; 32A ↔ 32C a norte; 32C ↔ circulação de 33/34 | F: xadrez 32A é zona de mecanismo, não tipo de piso de todas as salas; 32C tem vários acessos. | O/D/R; d08. |
| 33 ↔ 34A ↔ 34B ↔ 34C/D/E/F/G/H/I; 34F → N3/69 | F/P: 34A parede em queda; sete celas norte de B, portas e efeitos individuais, passagem norte de G marcada com sentido. Poço em 33 não é escada. 34F é **origem** unilateral do Portal do Templo (D/18): 34F → N3/69. | D/R; d08,11. |
| corredor leste de 34B ↔ 35; corredor de 36A/B ↔ 37 ↔ 38A; 36A ↔ superfície | F/V: 35 em ramal, escada longa em 36A, 36B atrás de S, 37 em passagem em curva para 38A. Saída 36 à Rua Rainrun condicionada a ameaça/descoberta. | O/D/R; d06,08. |
| 38A ↔ 38B (porta/cortina B); 38A ↔ 39 | F: 38B circular em ramal leste; 39 corredor leste por outra porta. Não unificar com o local B genérico. | O/D; d08. |
| 38A ↔ corredor sul ↔ circulação de 40; 40 ↔ 41 | F: 40 galeria de estátuas e portas em extremidades/ramais; 41 a sul com acessos próprios. | O/D/R; d08. |
| circulação sul de 41 ↔ 42A ↔ 42B; 42A ↔ circulação junto à entrada | F/S: 42A três estátuas e porta sul; 42B ramal leste, segredo indicado. Não confundir 42A/B com 44 de M2. | O/D; d08. |

Áreas de interesse M1: A no corredor de 1 a sul; B cortinas repetidas; C poços/barreiras em corredores; D/E junto à entrada; F perto de 7; G ramal de 7; H junto a estátua e corredores de 7/10; I perto de 2; J ramal leste de 11; K1/K2 junto à fileira U/17/18, K3 e K4 junto da circulação de 20; L perto de XY; M numerosas ocorrências; O conforme chaves de detalhes/obstáculos; N descrito em texto, mas sem localização inequívoca na folha (D/18), portanto sem nó localizado; P em ramais (incluindo região de 24/25 e 39/41); Q ao sul de 12; R na circulação de 12; S sala e segredos (não confundir S de área de interesse com S minúsculo/símbolo de porta); STX em mais de uma escada terminal; T verde; U/V no sul/leste; W no trecho azul entre 27 e circulação de 2; XX ao lado oeste de 11; XY/XY2 conjunto a sudoeste de 11/12; XZ a oeste de 22; Y/Z junto da rede 25. D08 contém a análise de todas as letras e dos subtipos; as marcas repetidas não implicam identidade de estado. Em especial, P → toca local não mapeada → XZ; XY ↔ XY2 por segredo com duas velas, 27D fornece velas mas não caminho mágico até XY2; XX é chegada de espelhos de Myth Drannor.

Teletransportadores verdes M1: TA (ramal O/19 e ao lado de U); TB (oeste de 12 e corredor sul); TC (dois no labirinto a sudoeste de 12); TD (corredor de 25/Z e XY); TE1 (junto a 19) → TE2 (ramal M ao sul de 12). Os pares sem números são bidirecionais por GUA f57; TE é mão única. Ativação por presença em ponto sem marca, com pertences e seres ligados; sem limite conhecido de volume/peso, perda de iniciativa na chegada segundo a edição, possível desativação pelo mestre. Não traçar corredor direto entre os pontos verdes.

## 2. Nível 2 — mapa M2, conexão dos setores descritos

A grande sala 2M com estrutura escalonada no noroeste, o recinto escalonado não numerado centro-oeste e as demais áreas claras não são novas chaves principais. Doze grupos de mecanismos locais e os aposentos 43–59 não esgotam as passagens anônimas. Conferência em recortes sobrepostos, 09–10.

| Nós e conexões (M2) | Natureza e disponibilidade | Informação / referência |
|---|---|---|
| circulação oeste ↔ 43; circulação oeste ↔ 44 | F: dois recintos em alturas distintas da folha, 43 acessível por corredor, 44 porta a leste. Portal 15C → 44 não é a porta física. | O/R, d09. |
| 2A/corredor axial norte ↔ 45 ↔ corredor sul | F/V: portas norte duplas, pilares e porta sul simples; ponto de chegada do Portal Fantasma no centro de 45. Ameaças internas não geram novas arestas. | O/D/R, d09, AV f2,4–6. |
| N1/20 ↔ 46; circulação junto de 2M/45 ↔ setor de 46 | V/F: 46 é recinto laranja pequeno à direita de 45, sem porta comum claramente assinalada no contorno da sala no recorte. Não criar porta direta 45–46; escada secreta do texto prevalece. | D/R, d07,09. |
| 47 ↔ galeria de pilares ao sul ↔ 2P; passagem sob/ao norte de 47 ↔ circulação lateral | F/V: tracejado inferior separa cotas; escada própria, portas duplas ao sul; não usar cruzamento tracejado como abertura. | O/D, d09. |
| corredor leste ↔ 48A ↔ 48B ↔ 48C; 48D–G acima | F/V: duas portas assinaladas antes da caverna; anotação explícita “Acima: 48 D-G” impede reduzir subchaves D–G à área plana de C. Rotas e escadas internas pela descrição. Cavernas de C sem abertura oriental para fora. | O/D/R, d09, AV5. |
| corredor leste ↔ 49A ↔ 49B ↔ 49C ↔ 49D ↔ 49E/49F | F: cadeia de duas portas entre A e C, outra dupla a oeste; corredor D com três poços indicados, duas portas S nas derivações finais E/F. Nem todos os segmentos desimpedidos. | O/D/R, d09. |
| N1/8B → 50; corredor principal sul ↔ 50 | P/F: quatro pilares em recinto de 50, porta norte; sequência de nichos próxima ao leste, não inferir rota de retorno pelo portal. | R/O, d09. |
| corredor axial norte ↔ 51 ↔ corredor a leste; 51 ↔ N3/64 | F/V/P: ponte sobre queda/área inferior, desnível, campo mágico e disco; a travessia física não é o portal bidirecional. | O/D/R, d09,11. |
| circulação nordeste ↔ 52 → sótão Xoblob | F/P: cortinas do recinto, gatilho/alarme da chegada urbana; nenhuma aresta inversa confirmada. | O/R, d09. |
| corredor leste/oeste ↔ 53 ↔ 54 | F: corredor de pilares, cortina 2B em junção oeste e portas duplas antes de 54; três cortinas da escuridão dentro de 54, não paredes sólidas. | O/D/R, d09. |
| corredor nordeste ↔ 55; corredor leste ↔ 56; corredores oeste de 56 ↔ 57 | F: 55 porta norte; 56 abre para corredor leste e junção de escada/2B; 57 é recinto separado, acessos próprios. 2TF1 no ramal estreito oeste de 56 não é porta do aposento. | O/D/R, d10. |
| corredor sul ↔ 58A; 58A ↔ 58B; 58C/58D e descarga | F/V/H: planta confirma A dentro do envoltório azul B, quatro grupos de segredos nos cantos (oito S), entrada sul e 58D diagonal. O texto situa 58C abaixo, não exigir projeção plana independente. Mecanismo hidráulico, tempo/abertura e pressão condicionam passagem; não presumir caminho seco por B. | O/D/R, d10. |
| corredor transversal ao sul ↔ 59 | F: sala a oeste da junção 2M, norte do grande conjunto de escadas sem chave; abertura sul. 2Y e escadas próximas não são passagens internas de 59. | O/D/R, d10. |

Áreas 2A–2Z: 2A no eixo de descida da grande sala 2M a 45; 2B cortinas vermelhas repetidas; 2C poços/áreas locais; 2D pequeno recinto de caverna abaixo de 48; 2E ramal centro-leste com S; 2F no corredor norte-oeste (rótulo inequivocamente 2F); 2G pequena câmara noroeste; 2H junto do poço coberto no corredor oeste; 2I trecho vertical do centro-nordeste, distinguido do número 21; 2J repetido; 2K depósitos em distintos recintos; 2L escada longa e símbolo de poço/armadilha na borda sudeste; 2M repetido inclusive a grande praça; 2N recinto a norte de 59/2Y; 2O rótulo aparece como 2/O no corredor leste de 47 (GUA OCR 20), não confundir com chave 20; 2P na circulação de 47; 2Q ramal centro-leste; 2R recinto nordeste; 2S corredor leste de 56; 2T verde; 2U corredor acima de 48; 2V canto leste; 2W ao lado de 47; 2X setor da diagonal sul; 2Y junto a desníveis ao norte de 59; 2Z escavação no extremo norte. D10 contém funções, não adotar opções de instalação.

Pares M2, conforme f89 e marcas visuais: 2TA (entrada leste da grande praça 2M ↔ ramal a oeste de 2N); 2TB (corredor norte ↔ corredor sul ao lado da entrada de 58); 2TC (noroeste ↔ corredor perto de 47/2C); 2TD (diagonal sul ↔ ramal do conjunto com pilares a oeste de 59); 2TG (perto de 2F ↔ ramal sul da grande praça); 2TE1 (a leste da escada A) → 2TE2 (ramal ao sul/leste de 46); 2TF1 (oeste de 56) → 2TF2 (recinto no labirinto norte). F e G são marcas adicionais confirmadas na folha, a regra f89 de letras e números governa. Não confundir 2TA com TA do N1. As mesmas condições dos teleportadores curtos do primeiro nível, não criar ciclos adicionais.

## 3. Conexões físicas entre níveis e sua disponibilidade

| Origem | Destino | Tipo | Estado editorial / conhecimento | Evidência |
|---|---|---|---|---|
| N1 escada A, norte da folha, a leste da sala octogonal | N2 A, norte/centro | V ↔ | Bloqueada no retrato GUA f13, apesar de traçada. Desbloqueio é opção editorial, não decisão tomada. R/D | M1 NO; M2 NO/NE; remissões recíprocas. |
| N1 escada B, a sudeste de 20A | N2 B, eixo sudoeste | V ↔ | Bloqueada pela mesma regra. Não confundir 20–46. R/D | M1 SO; M2 SO. |
| N1/20 estátua | N2/46 | V/F ↔ | Aberta conforme texto, secreta; única escada N1–N2 diretamente utilizável na fonte. D/R | GUA f12–13 e 20/46. |
| N2 C, faixa sudoeste | N3N C, sudoeste da malha construída | V ↔ | Aresta geométrica confirmada; GUA f13 não descreve outra rota conhecida para N3, não garante abertura, não aplicar automaticamente bloqueio N1–N2. R/D | M2 SO, M3N metade inferior. |
| N2 D, faixa noroeste | N3N D, borda norte da malha | V ↔ | Mesmo estatuto de C. R/D | M2 NO, M3N metade superior. |
| N1 STX (ocorrências em ramais) | ? | V | Bloqueada por pedregulhos; escavação de 15 h é estimativa e pode criar saída a subnível indeterminado; não atribuir a A/B/C/D. R/D | GUA f56–57, M1. |
| N1 poços/cavidades locais; N2 poços; N3 cavidades | cotas locais, destinos definidos apenas nas chaves | V | Não contam como escada inter-níveis. ENC fornece modelos não instalados. O/R | GUA chaves, ENC. |

## 4. Nível 3 — M3N/M3S, conexão dos setores descritos

M3N: malha construída no oeste e nordeste; 60–64 no oeste/norte e interface fluvial, 65–66 a leste, 67 em caverna oriental. M3S: 68 e sua ilha na faixa noroeste; Porto dos Crânios a sudoeste, ruínas ao centro/leste, 68K na garganta fluvial, 69 ilha oriental, 70 cavidade sul-central. Não há quarto nível nessas duas folhas. O rótulo de encaixe M3N/M3S e continuidade do canal e filetes junto da borda confirmam união de folhas; não contar cursos finos como rotas de barco.

| Nós e conexões | Natureza e disponibilidade | Informação / referência |
|---|---|---|
| circulação oeste ↔ 60A ↔ 60B | F: 60A no núcleo sudoeste da metade superior de M3N; A contém entrada/cortina/obstáculos. B existe pela descrição e acessos internos; sem contorno adicional inequivocamente identificado na resolução original, não inventar forma. Rota ao bote noroeste é textual, não novo atalho. | O/D/R, GUA f90–92, d11. |
| corredor oeste ↔ 61 | F: porta no lado oeste do retângulo, divisões internas, não acesso direto a 60. | O/D, d11. |
| corredor leste ↔ 62 | F: recinto de pilares e poços cobertos, porta dupla no leste; guardiões e campo mágico não mudam a topologia. | O/D/R, d11. |
| circulação norte ↔ 63 | F/V: plataforma/desnível desenhados, acesso pelos corredores adjacentes; não inferir passagem direta por rocha a 64. | O/D, d11. |
| N2/51 ↔ 64; circulação oeste ↔ caverna 64 | P/F: rótulo 64 confirmado ampliando a caverna pequena laranja junto da água. O disco Perdição é o gatilho. Rocha entre caverna e canal na planta, não equiparar proximidade visual a abertura navegável. | D/R, GUA f97, d09,11. |
| corredor leste ↔ 65 → Colinas dos Ratos | F/P: recinto irregular em ramal terminal, portal raramente funciona e unilateral. | O/D/R, d11. |
| corredor leste ↔ 66; rede de cavernas leste ↔ 67 | F: 66 sala retangular, 67 caverna com ramal estreito que comunica com circulação natural; não ligação direta 66–67 só por vizinhança. | O/D, d11. |
| portal móvel → 68A; 68A ↔ 68B/68C; 68A ↔ 68D ↔ 68E | P/F: B/C em ramais à esquerda da caverna; D barreira e portão diagonal; E edificações gêmeas com acessos. Relações internas e controle pelo Olho em d11. | O/D/R, GUA f99–104, AV2. |
| 68E ↔ circulação externa, casa de hóspedes e salão do leilão; circulação ↔ 68F/68G/68H/68I | F: edificações distintas e portões; F complexo escalonado, G caverna/ramal sul, H complexo leste, I grande edifício central. A planta só mostra arranjo geral, não divisões internas completas; d11 conserva funções e dependências textuais. | O/D/R, d11. |
| circulação norte de 68 ↔ 68J (docas) ↔ ilha 68J | F/H: ponte/passador e água; J tem dois pontos identificados, docas de costa e ilha construída. Disponibilidade e acesso guardados conforme 68J. | O/D/R, d11. |
| rio a leste de Porto ↔ 68K e ruínas da margem oposta | H/F: gargalo de três pilares, estruturas separadas pelas águas; lado leste scaladar; ruínas sem identidade confirmada no texto. Não assumir transposição a pé. | O/D/R, d11. |
| N1/34F → 69 | P: plataforma e santuário em ilha oriental de lago; cruzar água é percurso separado. Não estender o portal ao lago inteiro. | R/D, GUA f104, d11. |
| cavernas sul-centrais ↔ 70 | F: caverna irregular com vários braços e construção escalonada interna; não adicionar portal de saída só por existir trono. | O/D/R, d11. |

## 5. Rede fluvial, portais e acessos externos

Consolidação do grafo dirigido detalhado em 06–13, com campos de estado e aquisição. Não duplicar fisicamente N3 norte/sul; são folhas. Os cursos de água interrompidos da folha e a hidrologia descrita por GUA f105 exigem manter trechos diferentes; os portais/barcaças de Halaster conectam bacias, canos apenas transferem água. 
- Caverna Marinha do Sul ↔ Porto dos Crânios/Sargauth ↔ 68J ↔ outros trechos do Sargauth: H/V/P, embarcações mediante elevadores e portais, risco e controle comercial. Corrente principal em direção ao Porto; ramal norte de fluxo inverso/portal separado, não equiparar o traço visual de cada lago à mesma corrente contínua. M3S ilha do Porto ligada à costa por passagem desenhada; a legenda lateral identifica conexão às Cavernas Marinhas do Sul. Fazenda de fungos N4 e pelo menos outro nível inferior por meios próprios, sem mapa ou destino completo; N1/N2 sem acesso fluvial direto conforme f13. O/T/R.
- Poço do Portal Bocejante ↔ N1 (talha); poço de água traseiro ↔ esgotos; braço das Docas → Escorregador → N1/20; 31 → porão Portal Bocejante; 36 ↔ depósito de lixo Rua Rainrun; D ↔ porões por dutos de 3 cm; N1/23 ↔ Cidadela Mão Sangrenta ↔ rede Castelo/Palácio/depósitos/portos secretos. F/V/H, condições de 06 e 08. MON f6 confirma Castelo–Palácio por passagens subterrâneas, não planta nem junção exata. Esgotos ↔ domínios de Xanathar e ↔ Cripta são relações textuais, sem geometria. O/D/T/R.
- Myth Drannor espelhos → XX/outros destinos; N1/21 → alternativa; N1/23B → colina Forte Garfo-Sul; N1/30 → clareira Cormyr; N1/8B → N2/50; N1/15C → N2/44; câmara sob beco → N2/45; N2/52 → Loja do Velho Xoblob; N2/51 ↔ N3/64; beco móvel → N3/68A; N1/34F → N3/69; N3/65 → Colinas dos Ratos. P, preservar condições, unilateralidades e destinos alternativos como em 06–13. R/D/T. Nem toda passagem física na chegada é acesso inverso.
- AV6 Gathgaer → cela não localizada, retorno condicionado à palavra; AV7 templo do Distrito do Comércio ↔ Templo das Profundezas (não localizado); AV3 saídas opcionais de pântano → destino a escolher; AV5 perseguição possível até 48F sem traçado fixo. P/F, possibilidades editoriais, não escolhas. R.
- Portal antigo distorcido por Ahghairon → ?; níveis inferiores, subníveis e ligações aos planos mencionados mas não determinados. Não fixar saída. R/T.

## 6. Plantas internas e confrontos específicos

| Fonte | Verificação visual e consequência |
|---|---|
| GUA f19 | Entrada em quadrícula de 3 m, poço circular dentro de recinto de 4 × 4 quadrículas aproximadas; norte S com seta, corredor sudoeste, D/E por segredos. Comparar f9 15 m/45 m com f19 12 m/40 m, expressão 12 metros quadrados não coincide com área literal. Não arbitrar dimensão. |
| AV f2, Cavaleiro Fantasma | Elevação oeste–leste: poço de 1 m, mímico, ventilação dos esgotos, declive inferior, alçapão de 1 m no teto acima de fossa e grade de 1,5 m, armadilha de bestas e escoamento. Planta circular mostra fronteira curva do campo estático e coluna à direita; chegada do portal em N2/45 pela coluna é mágica, não dreno físico. Confirma d13. |
| AV f2, Árvore Assassina | Elevação: câmara superior e porta oval, poço atravessando solo, lanças intermediárias, câmara inferior alagada; vista de cima separa entrada do poço e corpo dos Tentáculos Negros. Sem nova passagem pela raiz; esfera de energia é barreira. |
| AV f34, Nimraith / Gathgaer / 23B | Mapa de Nimraith fragmentário e orientado pelo relato, não mapa completo. Planta da casa separa canil/sala/fundos/escada, não localização da cela em N1–3. Trajeto 23B inclui aproximação em direção e circuito: contato com uma marca verde isolada não basta. |
| AV f35, Serpentes | Vista lateral, planta superior e seção subterrânea distinguem ponte, lago, duas quedas, grade, vigias, desníveis e cascata. Não transformar queda ou linha de visão em acesso recíproco. |

## 7. Divergências e correções à leitura R01

- Portal do Elmo: f11 número 42; f12 e chaves 15C/44 corroboram 44; M1 42A/B e M2 44 são diferentes salas. Destino funcional confirmado em N2/44, preservar a referência errada como variante.
- A/B desenhadas e bloqueadas pelo Guia, C/D desenhadas mas disponibilidade indeterminada; 20–46 é separada. Escada STX sem destino. Reconciliação de arestas físicas vs livres concluída nesse recorte.
- M1 25 ocorre repetidamente, M1 30 e 42A/B confirmados visualmente; M2 2F, 2I e 2/O conferidos. M2 2TF e 2TG confirmados no verde; não generalizar sufixos como níveis.
- 48D–G acima de 48C; 58C abaixo de 58B e 58D diagonal; 60B não individualizada com certeza na folha; a descrição textual preserva sua existência. 68 edifícios sem interiores pormenorizados; não preencher. 64 disco, não piscina. M3N/M3S mesma malha. 
- M1, M2, M3N/S trazem tabelas d20 de errantes e atraídos (N3 em ambas folhas, não duas tabelas independentes; M3N acrescenta Sargauth). Atraídos por ruído/combate e errantes por exploração são mecanismos diferentes; água tem repertório próprio. GUA f18 frequência/testes; nenhuma rolagem ou encontro fixado.
- A nomenclatura Porto dos Crânios (texto e mapa M3S), Porto da Caveira/Skullport (outros produtos) é correspondência provável, não duas cidades criadas; confronto temporal e terminológico com E/I é requisito de integração. 

**Alcance efetivo e limite:** quatro mapas externos inspecionados por setores em resolução nativa, legenda, remissões A–D, pares verdes, chaves numeradas, subchaves e tipos de interesse confrontados com d06–15. Grafo textual setorial e dos acessos comprovados, com modalidades, sentido, condição, referência e aquisição. Não foi produzida vetorização quadrícula por quadrícula, enumeração de todos os corredores anônimos nem contagem individual de cada ocorrência repetida de letra. Onde a fonte não individualiza o interior, a conexão é mantida textual. Essas limitações não autorizam inferência ou navegação automática por trecho não explicitado; se a direção exigir Atlas digital de cada segmento, deverá solicitar produto cartográfico próprio, preservando esta pesquisa. Todas as descrições substantivas oficiais foram analisadas; não criar ocupações, selecionar aventura ou converter.

## Delta cronológico de interface 65
[09](09-COMPLEMENTO-DE-CONCILIACAO.md): incêndio de 1367 CV e deslocamento histórico do grupo não alteram aresta 65→Colinas; sem inversa, conexão com Porto ou presença automática. Nenhuma geometria nova.
