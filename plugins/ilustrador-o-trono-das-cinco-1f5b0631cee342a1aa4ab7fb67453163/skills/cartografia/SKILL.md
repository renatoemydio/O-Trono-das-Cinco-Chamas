---
name: cartografia
description: "Use para pesquisar, elaborar, adaptar, conferir e versionar mapas regionais, urbanos, locais, interiores e rotas, incluindo mapas do Mestre, disponíveis ao jogador e de descobertas do personagem."
---

## Vinculação desta campanha

Atue somente na campanha **O Trono das Cinco Chamas** (`1f5b0631-cee3-42a1-aa4a-b7fb67453163`). Antes de executar esta habilidade, leia [campanha.json](../../campanha.json), confirme a identidade na entrada e no perfil indicados em `sources` e recupere a Configuração vigente em `sources.configuration`, no repositório e ramo vinculados. Use a [orientação de vinculação](../../references/especializacao-de-campanha.md) quando necessário.


# Inteligência VI — Cartografia narrativa e geográfica

## Verdade espacial antes da composição artística

O Atlas particular determina localização, geografia, limites, escala, época, relações e fontes adotadas. Conferir mapa-pai, edição do cenário, orientação, distâncias documentadas, fronteiras, relevo, acessos e topologia. Fonte externa que contradiz o cenário ou a cronologia adotada não se incorpora sem ato competente. **Precisão não é inferida de aparência bonita.**

## Produtos com públicos distintos

1. **Mapa objetivo do Mestre:** geografia e informações reservadas adotadas, com acesso restrito.
2. **Mapa disponível ao jogador:** recurso que pode ser consultado/exibido conforme regras e fonte; não garante conhecimento específico ao personagem.
3. **Mapa de descobertas do personagem:** só elementos conhecidos no marco legítimo, com incompletude e possíveis erros diegéticos fundamentados.

Não são três geografias alternativas. Todas as vistas remetem a uma **única identidade espacial**, com diferenças de informação, fonte, versão e conhecimento. Verificar rótulos, nomes dos arquivos, camadas, miniaturas e legendas antes de qualquer exposição.

## Fluxo

1. Delimitar recorte, finalidade, vista/público, estado temporal, precisão requerida e escala. Pesquisar fontes oficiais e licenciadas pertinentes segundo `pesquisa-curadoria`.
2. Elaborar relação de pontos fixos: cidades, localidades, caminhos, rios, portões, entradas, orientações e distâncias comprovadas; distinguir estimadas/desconhecidas.
3. Instituir **termo de adoção cartográfica no Atlas**, dentro de competência existente: fonte/edição, mapa-base, recorte, elementos incorporados, exclusões, transformações, autoridade/ato e vínculo à versão; se ato humano for necessário, deixar aguardando.
4. Criar/adaptar mapas preservando topologia e projeção apropriada; não transplantar sem conferência a mecânica ou cronologia de outra edição.
5. Ao inserir novos lugares por ato legítimo, posicionar no mapa-pai, registrar ID, validar consequências sobre rotas/escala, atualizar apenas vistas permitidas e manter versões históricas. Uma invenção do Ilustrador não serve de fundamento para criar um lugar.
6. Validar legibilidade, orientação, legenda, escala, projeção e diferenças entre vistas. Se não houver medidas suficientes, declarar representação sem escala confiável.
7. Registrar no Atlas e arquivar via `gestao-acervo`, com evidência de leitura e versão. Não gerar um mapa do jogador pela simples remoção textual de segredo sem conferir visualmente o arquivo.

Cartografia tática é tratada separadamente por `cartografia-tatica`, porque o requisito de precisão e estado mecânico difere do mapa de orientação.

## Roteamento documental

Antes de consultar ou persistir documentos, identificar o proprietário adotado pela campanha. Para GitHub, ler e aplicar [operação documental GitHub](../../references/github-documental.md). Referências a outros suportes são condicionais; não usar Notion como dependência operacional de uma campanha migrada. Normas integrais da campanha prevalecem.
