# 01 — Cartografia dirigida e segmentos de prova
IV-09-ROTAS-R01 · Mestre/central · 05/12/2026. Base semântica aceita 08e4c097ea376a9ba6e135af4c0ab9bff30788ce; pai de publicação ce55b199d2436a7725b42bd1db151a784a47020b. Produto de P4, não Atlas, fato jogado ou autorização de viagem.

## 1. Fontes e escalas
- 09-BASE/02 a4e8bad962bb0c711c1e40ac9ae9bd853d4701a7 e 03 8295c6bac6fe5d20ef035f3b234eec18d24750ba no corte aceito. Preserve-se sua medida original.
- Cenário de Campanha FR (CC, 3e, Devir 2002), p.174, folha física 175 do PDF do projeto: **nova inspeção visual efetiva**. Render 1,5× 893×1223, rotação 90° anti-horária para 1223×893, origem superior esquerda, norte acima; barra 0–120 km x≈1083..1193, y≈764, k=120/110=1,0909 km/px. Vértices manuais sobre o eixo da linha impressa; generalização e resolução limitam precisão. Texto CC pp.78,90,169–170,225–229 e 291–292 confrontado seletivamente (folha física +1). CC é fonte dominante para 1372; regra de movimento é 3.5, não tabela 3.0.
- Interactive Map (Drive 1_PecqlVha8LRIbEjCBh_CVrJLGrWmhN_, 16363426 bytes, SHA-256 5badc22a1a19fee6ac73d5c54729d395191d7ff3a31d74b5900007d42008ec85), Sword-Coast-Map_HighRes.jpg (1lv3K-GPOHgjfDWuhJkrM8UExjpzsz0x3, 27206941 bytes, b3c2522246efed96f5ae00a3f06183dd1d36909efe132ee095258767cf085518), mapa regional A (1zEGNhnSkfJvJ59a59XZSjxT7d-w3RlQo, 10856673 bytes, 1322b657519395f7dba0d658907fa1c503849d0496d569247d0895762e9ec080): metadados de tamanho e SHA-256 retornados pelo Drive coincidem com 09-BASE/02. Identidade conferida, não nova inspeção dos rasters. Interactive tem época/projeção indeterminadas, A/2014 e Sword/2015 são posteriores. Não transpor Elturgard ou outra configuração posterior.
- Auxiliar histórico: Lynn Abbey, The Nether Scroll (2000), recorte textual público https://www.zanotowane.pl/1086/3251/ (não paginado, cena inicial em Parnast, referência interna a 1368 CV). Confirma conexão de Parnast a Llorkh pela Dawn Pass Trail, então percorrida em seis dias, estreita para montaria de casco firme; deslizamentos, enxurradas e domínio Zhent com décima parte de mercadorias naquele momento. Não é velocidade 3.5 nem tarifa confirmada em 1372. Índice https://forgottenrealms.fandom.com/wiki/Dawn_Pass_Trail aponta The North (1996, mapa), CC174 e Cloak & Dagger (2000) p.28 (última página apenas localizada); https://forgottenrealms.fandom.com/wiki/Parnast recorte indexado, abertura integral indisponível. DDAL5-03 preview p.5 https://d1vzi28wh99zvq.cloudfront.net/pdf_previews/193202-sample.pdf, retrospecto posterior, não transportar estado 5e. A trilha do ocidente conecta-se à Estrada Negra no oriente, não chamar todo trecho de Black Road. Estado político preciso da aldeia e trânsito na janela exigem verificação, especialmente devido à instabilidade de Anauroch em 1372.
- Sul: CC225–226 sustenta ponte/corredor, e recortes indexados https://forgottenrealms.fandom.com/wiki/Trade_Way e https://forgottenrealms.fandom.com/wiki/Boareskyr_Bridge indicam tradição de passagem e guerras antigas; são auxiliares, não autoridade primária. Ghosts of Dragonspear Castle (2013), recorte textual p.115, menciona Way Inn a 60 mi e bifurcação a 180 mi de Daggerford; não mede castelo nem substitui mapa de 1372. Usar como controle de topologia, não de distância.

## 2. Reexecução algébrica da medida 03
Interactive xref4 7990×5635, barra 500 mi = 1050 px (x nativo ≈285..1335), k=500×1,609344/1050=0,766354 km/px. Recorte nativo (2150,1050)–(3950,2350), exibido 1462×1056; k'=0,94352785 km/px. Soma de hipotenusas consecutivas × k', não reta. Reexecução aritmética da base, não nova leitura independente do raster.

| Segmento | km | Autoridade/limite |
|---|---:|---|
| Parnast–Llorkh | 186,87 | Relato 1368 e CC169–174, A posterior; via reconhecida, acesso atual não certificado |
| Llorkh–Água Ruidosa | 194,96 | CC169 e 174, Trilha da Passagem da Aurora |
| Água Ruidosa–Secomber | 242,75 | CC174,228, comunicação regional |
| Secomber–Vau da Adaga | 221,25 | Traçado Interactive incerto, corrigido por CC §3 |
| Vau da Adaga–Dragonspear | 378,27 | Trade Way, ramo até ruína; sem eixo fino certificado |
| Dragonspear–Boareskyr | 246,53 | CC225–226, corredor e ponte; bifurcação pendente |
| Total | 1470,64 | Ordem de grandeza, não itinerário certificado |
| Reta | 616,70 | Controle geométrico apenas |

Vértices da base 03 preservados, em pixels relativos ao recorte exibido:
```
1074,185;1048,176;1025,173;1001,182;981,178;954,164;925,146;891,132
891,132;858,127;835,117;813,111;791,91;768,92;742,97;721,109;702,120
702,120;677,139;659,151;640,155;622,169;599,176;581,196;554,202;533,211;514,232;496,230;482,228
482,228;462,233;443,241;423,254;406,262;378,280;351,291;327,304;308,306;287,313;268,318
268,318;281,332;294,353;313,373;321,403;334,424;354,435;379,444;410,460;435,484;450,515;464,548;483,570;506,574;538,571
538,571;558,588;581,610;597,637;629,655;655,673;687,699;710,722;732,742
```

## 3. Nova medida independente na folha de época
CC174 mostra a **Rota Delimbiyr** seguindo a margem norte do rio de Secomber para oeste/sudoeste, até entroncamento com o Caminho do Comércio ao norte do Vau da Adaga. CC227 confirma que a comunidade mantém travessia para quem viaja a Secomber e Água Ruidosa. Não é necessário inventar passagem direta pelos Charcos Elevados ou parada obrigatória em Julkoun. Serviços, travessia efetiva e microtopologia continuam condicionados.

| Segmento em CC174 rotacionado | Vértices x,y | km |
|---|---|---:|
| Llorkh–Água Ruidosa | 726,613;688,624;657,630;614,631;588,625;574,625 | 168,91 |
| Água Ruidosa–Secomber | 574,625;557,639;537,655;504,664;471,669;444,676 | 156,12 |
| Secomber–junção Trade Way–Vau da Adaga | 444,676;420,692;386,718;353,738;320,745;276,750;246,753;211,756;235,770;255,782 | 332,33 |
| Subtotal | — | 657,36 |

Interactive subtotal dos três mesmos segmentos 658,97 km. A proximidade total esconde discrepâncias segmentares (−26, −87 e +111 km aproximadamente); não combinar os menores de cada folha. Substituir 2–4 por CC e manter 1,5,6 Interactive: **1469,03 km**, híbrido de escalas, não medida homogênea ou validação de exatidão. Sensibilidade 1324–1618 km (±10% do original, não intervalo de confiança); ambas medidas centrais excedem 80×18=1440 km. A janela total admite mais de 80 jornadas, sujeitas a cálculo separado.

## 4. Grafo de acesso, contraprovas e alcance
Parnast → passagem Picos Cinzentos → Llorkh (CC169, domínio Zhent, revalidar) → Água Ruidosa (parada de comércio CC169) → Secomber (base de exploradores CC228) → Rota Delimbiyr → junção Trade Way → Vau da Adaga (milícia/travessia, CC227) → corredor sul (Way Inn candidata, não vaga ou hospedagem garantida; Dragonspear só se ramal real e necessário) → junção para Scornubel/Boareskyr → ponte e tendas mercantis (CC226). Retorno pelo inverso somente enquanto passagem, custo e acesso existirem. Não beber água maculada do Rio Sinuoso abaixo da ponte. Se Dragonspear for ramal de ida e volta, somar o ramo duplicado quando a visita for necessária; se não, medir a junção antes de suprimir extensão. Sem subtrair quilômetros por conveniência.
Ações (i) posição regional e via de Parnast sustentadas em fonte anterior, não trânsito/autoridade no dia; (ii) corredor Llorkh–Secomber confirmado; (iii) ramal corrigido e recomputado; (iv) bifurcação meridional parcialmente sustentada mas eixo e escala de 1372 não revalidados; (v–vi) cálculo e alternativas em produtos seguintes. Sem acesso efetivo ou se janela/custo excedidos, recuar, buscar rota real alternativa, perder oportunidade ou seguir outros interesses; não alterar P2, prometer reencontro, conceder montaria/magia ou inventar XP. Nenhuma obra integral, mapa original ou arquivo fora do prefixo publicado.
