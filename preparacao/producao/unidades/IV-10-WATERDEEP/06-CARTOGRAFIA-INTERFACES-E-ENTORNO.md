# Cartografia, acessos e entorno — proposta para conciliação Atlas

Reserva IV-10-WATERDEEP-R01. Cotejo de PES-II-I/05–07, H/04 e GEOGRAFIA-CARTOGRAFIA-VISUAL.md, D/06 e D/18, E/02 e CC. Não produzir ID, coordenada, recorte privado ou imagem derivada de obra sem autorização. IV-09-BASE é gate de conciliação: proposta independente, não Atlas integrado.

## 1. Mapa de referência e validade

M-WD, imagem 6000 × 5200 px, 5.031.014 bytes, SHA-256 7e7773d7cbd0d8e7e2e98532ec1ac873ef14b09980f561b6876d58f6143ec45e: metadados, inspeção e hash já documentados em I/07 e H/04. O ID Drive já está documentado em H; não duplicá-lo aqui. Nesta execução foram relidos os registros existentes, não feita nova obtenção de bytes nem recalculado o hash. Mapa composto: escala da barra local 0/250/500/1000 pés; cerca de 189 px para 1000 pés, portanto aproximadamente 5,29 pés/px (1,61 m/px) **apenas naquele recorte, se mantida a resolução**. Não converter em escala universal do arquivo, escala de rua, largura de interior ou tempo de deslocamento. Confrontar original, cortes e resolução para qualquer medição nova. O recorte indexado de CW p.93 traz uma escala distinta, até 4000 pés; não transportar a barra entre mapas nem garantir que M-WD é a chapa original da obra. Edição/data e origem cartográfica integral ainda não autenticadas.

O mapa e o catálogo I/05 são fontes de identificação de lugar, não provas de que todos os lugares estavam ativos em 1372. CW p.91, excerto X: seis distritos municipais, Cidade dos Mortos como quase sétimo e porto como oitavo informal. O mapa mostra mais recortes do que divisões administrativas. Conservar ambas classificações em campos distintos.

## 2. Esquema original de orientação (não à escala)

O diagrama representa setores e relações funcionais, não posição medida, ruas contínuas, fronteiras precisas, rota tática ou acesso garantido. A distribuição oeste/leste e norte/sul deve ser confirmada no original pelos topônimos, não pela posição gráfica de caixas. Pontilhado = relação de serviço/entorno sem itinerário verificado. Seta = direção lógica de um acesso a testar, não passagem permanente. Nenhuma seta secreta ou setor subterrâneo é produzido.

```mermaid
flowchart TB
    OUTN["Entorno setentrional"]
    NORTH["Distrito Norte"]
    SEA["Distrito Marítimo"]
    CAST["Distrito do Castelo"]
    TRADE["Distrito Comercial"]
    DEAD["Cidade dos Mortos"]
    SOUTH["Distrito Sul"]
    DOCK["Distrito das Docas"]
    HAR["Grande Porto / setor comercial"]
    NAV["Porto Naval"]
    OUTS["Entorno terrestre meridional/oriental"]
    YP["Pousada / Portal Bocejante"]
    U["Submontanha — interface D"]
    OUTN --> NORTH
    NORTH --- SEA
    SEA --- CAST
    NORTH --- TRADE
    CAST --- TRADE
    TRADE --- DEAD
    TRADE --- SOUTH
    CAST --- DOCK
    SOUTH --- DOCK
    SOUTH --> OUTS
    DOCK --- HAR
    HAR -. "mesma baía; jurisdição distinta" .- NAV
    CAST --- YP
    YP -->|"poço/talha; condições a verificar"| U
```

Linhas sólidas entre distritos indicam vizinhança funcional/continuidade urbana para orientar busca, não atestação de via ou segmento exato. Não usar o desenho para calcular distâncias, ângulos ou trilhas. M-WD original prevalece para relações locais documentadas; nenhuma geometria foi retificada diretamente neste recorte.

## 3. Legenda e correspondências de endereçamento

| Recorte | Chave local I/05 e M-WD | Exemplos e regra de conciliação |
|---|---|---|
| Sea Ward / Marítimo | S, CW usa $ | S77/$77 arena; S52/$52 residência Belabranta; não confundir com S52 do Sul |
| North Ward / Norte | N | N78 portão norte; N47 estalagem, corrigir categoria anterior por X |
| Castle Ward / Castelo | C | C76 castelo, C75 palácio, C15 ordem, C67 aerie, C48 pousada; instituições distintas |
| Trades Ward / Comercial | T | T48 River Gate, T3 hospedagem, T31 corporação |
| South Ward / Sul | S | S52 portão sul, S4 estábulo, S39 cartografia; distrito é obrigatório na chave |
| Dock Ward / Docas | D | D19 construção naval, D28 transportadores, D1 taverna |
| Cidade dos Mortos | CD | CD3 estátua; monumento não equivale a acesso |
| Porto | H | H1–H4 defesa, H5 templo em construção no quadro X, H6 entreposto, H7 baliza; não transformar em oitavo distrito legal |

Chave de busca = fonte, recorte, código impresso, nome/variantes, classe, prova e validade temporal. Não é ID. Correspondência não equivale a identidade canônica nem implica abertura. C84 apresenta divergência de grafia Nurmeene/Nurneen entre I e X; conservar variantes, não resolver por aparência. Cliffwatch, na leitura de CW p.94, refere-se à escarpa do lado leste/sul e vista da terra, não simples sinônimo de toda a costa a oeste. Rótulo posterior, estabelecimento renomeado, ruína ou transferência requer evento ou atestação temporal; não só sobreposição cartográfica.

As ruas High Road, River Street/River Gate, Waterdeep Way, e nas docas Fish Street, Sail Street e Dock Street, são referências orientadoras de I/05/M. Para cada deslocamento concreto, recuperar segmento entre origem e destino no mapa, verificar portão, condição do pavimento, autoridade e obstáculo, identificar o que a personagem pode perceber. Nenhuma sequência de curvas ou distância de rua é inventada. Portão nomeado não prova entrada aberta nem taxa fixa.

## 4. Interface D/I — Submontanha

CC p.179 registra a pousada conhecida na tradução como Portal do Desgosto (Yawning Portal / Portal Bocejante). C48, I/05; D/06 descreve material de origem AD&D, Guia de Campanha de Undermountain, f.9 e f.19. Uma única identidade a conciliar, com variantes de tradução, sem duplicar a pousada e a entrada como dois estabelecimentos. Na proposta de Atlas, distinguir instalação urbana, mecanismo vertical e local de destino da interface D.

| Interface | Evidência | Ação de conciliação |
|---|---|---|
| C48, salão e poço | CC p.179 C; D/06 H, AD&D f.9/19 | Confirmar serviço, existência da boca e funcionamento na época; entrada normal da pousada não é descida automática |
| Poço/talha para N1 | D/06 documenta mecanismo, tarifa histórica de 1 PO por passageiro e por sentido, sinalização de retorno e necessidade de pagamento | Não certificar tarifa de 1372 apenas pela fonte antiga. Conferir CW pp.126–129, regra 3.5 e mediação efetiva; subida é nova operação com condições, não resultado assegurado |
| Outro poço | Referência D/06 distinta | Não fundir com poço da pousada; remeter ao proprietário D para validação física |
| Esgotos, portas, água, escadas, portais | D/18 separa conexões e orientações; M registra rótulos | Verificar tipo, sentido e barreira para cada ligação; água não é estrada, portal não prova retorno, saída não é entrada automática |
| Skullport | Identidade única de assentamento subterrâneo, não novo local para cada variante “Skullport/Porto da Caveira” | Conciliar D/H/I; separar jurisdição e acesso da superfície; não criar interior, rota, facção ou encontro aqui |

As quatro folhas e três níveis do conjunto D/18 não devem ser sobrepostos diretamente ao mapa urbano. Grade editorial de 3 m no material antigo não é a quadrícula 3.5 de 1,5 m. Para escala, porta, altitude, sentido e custo, recuperar folha e legenda original; não multiplicar o número de quadrículas por escala urbana. A central proprietária decide correspondências após IV-09-BASE. A unidade não produz setores de D, rotas de aventura, segredos de passagem ou resultado de descida.

## 5. Entorno, Ardeep e Bosque dos Freixos

CC p.293 (recorte anterior E/02) caracteriza Ardeep e fornece aproximação em dia de cavalgada a partir de Waterdeep; não transformar em quilômetros, caminho assegurado ou velocidade de voo. D128 pp.8–11, documento editorial diretamente reaberto: região, Zundbridge, defesa histórica e floresta, mapa p.9 com escala de 6 milhas por hexágono. O artigo é de 1987 e descreve quadro histórico, não levantamento de 1372. O web enhancement Environs of Waterdeep (2005), p.2, foi localizado por excerto em https://www.tsrarchive.com/3f/WATERDEEP2CX.PDF#page=2 ; acesso integral legítimo não confirmado. Não completar inventário de ocupantes, autoridades, estradas ou distâncias com material não visto.

Bosque dos Freixos: biografia aprovada em governanca/direcao/BIOGRAFIA-AELAR-VALETHOR.md situa o pequeno povoado nas proximidades da Floresta de Ardeep e a pouca distância de Waterdeep; visitas anteriores à cidade e observação dos grifos são antecedentes aprovados. Tratar povoado como particularidade da campanha, não afirmar verbete oficial, posição na mata, equivalência a outro topônimo ou domínio de autoridade urbana. Não inventar coordenação, família adicional, contato nominal ou direito de acesso. Conhecimento local geral da personagem não garante notícia atual, localização exata, relação pessoal ou permissão militar. A ponte entre povoado e cidade é geográfica/biográfica, não sequência obrigatória de ações. Nenhuma produção de circuito de IV-11-DELIMBIYR.

## 6. Conhecimento e percepção

P: para cada lugar, separar (a) referente documental e identificação física, (b) natureza pública/restrita do acesso, (c) situação factual na data, (d) informação conhecida legitimamente, (e) informação a obter e fonte de quem a possui. O viajante pode ver portão, torre, fachada, comércio, movimento e sinais de atividade; isso não revela planta interna, funcionários ausentes, identidade oculta ou caminho secreto. A dúvida de data não impede descrever outros locais comprovados, mas impede fazer afirmação categórica sobre o referente duvidoso. Descrever processo de busca de informação antes de gerar qualquer verificação em jogo.

Pendência: autenticar edição/data e correspondências precisas do mapa, incorporar correções de categoria e grafia na base por proprietário, revisar ligação D/I com CW 126–129 e base 09. Escopo independente entregue; não homologar a precisão geométrica nem a disponibilidade dos acessos.
