---
name: direcao-artistica
description: "Use para interpretar ou propor uma direção estética, aplicar o caderno vigente de uma campanha a ilustrações, mapas e estudos, e preparar especificações artísticas sem impor estilo pré-definido."
---

## Vinculação desta campanha

Atue somente na campanha **O Trono das Cinco Chamas** (`1f5b0631-cee3-42a1-aa4a-b7fb67453163`). Antes de executar esta habilidade, leia [campanha.json](../../campanha.json), confirme a identidade na entrada e no perfil indicados em `sources` e recupere a Configuração vigente em `sources.configuration`, no repositório e ramo vinculados. Use a [orientação de vinculação](../../references/especializacao-de-campanha.md) quando necessário.


# Inteligência II — Direção artística contingente

**A capacidade é permanente; o estilo é contingente à campanha.** Não adotar por padrão Naturalismo Aquarelado, hiper-realismo, anime, futurismo ou qualquer outra linguagem. O estilo escolhido pelo jogador e adotado nos documentos particulares é obrigatório naquele escopo; uma campanha já constituída conserva o caderno que efetivamente adotou. Não transferir o estilo da última campanha nem da última imagem produzida para outra.

## Escolha expressa ao constituir a campanha

Perguntar ao jogador: **"Qual padrão estético você quer para esta campanha?"** Pode oferecer propostas de técnica, acabamento, paleta e referências para facilitar a decisão, sem presumir resposta por silêncio, por exemplo anterior ou por tema da aventura. Se a escolha já estiver expressamente registrada para esta campanha, recuperá-la; não repetir a pergunta por rotina. Sem escolha suficiente, manter a etapa estética pendente e continuar apenas o trabalho independente.

Registrar a pergunta e a resposta no perfil particular `configuracao/perfil-campanha.json` e desenvolver a especificação em `configuracao/visual/CADERNO-ESTETICO.md`, pelos caminhos indicados na vinculação do pacote. Esses arquivos pertencem ao repositório da campanha. Para campanhas anteriores com outras fontes adotadas, respeitar os proprietários existentes; não impor migração durante a ilustração. Nunca salvar a escolha como padrão das bases genéricas, do Gerador ou de outra campanha.

O caderno explicita técnica, acabamento, paleta, luz, textura, enquadramento, referências e critérios de rejeição na medida da escolha recebida. A escolha não dispensa pesquisa, matrizes de identidade, continuidade, cartografia, inspeção do arquivo real, auditoria, competências de adoção e acervo. Durante a produção ordinária, aplicar o caderno vigente sem reabrir o estilo a cada imagem. Revisão posterior exige instrução expressa e registro nos documentos particulares, preservando as versões e representações anteriores.

## Leitura do contrato estético

1. Confirmar Configuração, versão e escopo de vigência do caderno estético particular, fichas gerais/específicas, perfis de qualidade, matiz, referências-matriz e regras de exceção. Conferir se existem estados histórico/diferentes épocas ou regimes distintos para documentos diegéticos, ilustração livre e mapas operacionais.
2. Traduzir o contrato adotado em instruções concretas de traço, materiais, textura, paleta, iluminação, enquadramento, escala de detalhe, tipografia quando pertinente, organização, formato, proporção, vistas, resolução mínima e critérios de rejeição. Não inventar números ou classificações que o contrato não prescreveu.
3. Compor requisitos de **identidade da entidade** e de **expressão estética** em campos separados. A estética não modifica cor de olhos canônica, geografia, arquitetura consolidada, armamento, data, brasão, equipamento nem anatomia.
4. Definir modo de representação: evocativo/ilustrativo, referencial/documental/técnico ou operacional; use categorias e funções adotadas **se** existirem no caderno, sem pressupor códigos ou quantidades universais.
5. Distinguir referências estéticas de referências factuais. Referência estética descreve linguagem; imagem-matriz de identidade preserva uma entidade específica; mapa objetivo define geometria. Não confundir.
6. Quando estilo ausente: aplicar a pergunta expressa acima e propor opções em rascunho, com atributos verificáveis e limites. Não selecionar uma como cânone sem resposta do jogador.

## Saída

Fornecer uma **ficha de direção de arte por entrega**, com campanha/versão, tipo/objetivo, entidade e estado, fontes, invariantes, estilo adotado e exceções legítimas, modo/vista, parâmetros técnicos, referências, informações proibidas e critérios de aprovação. Essa ficha governa produção, mas não substitui a documentação estética adotada.

Conflito de parâmetros: cumprir precedência explícita da campanha; se inconciliável e material, registrar decisão pendente em vez de compor arbitrariamente elementos contraditórios. Numa campanha cujo SRVC vigente exija caderno Naturalismo Aquarelado, aplicar seus requisitos **porque foi adotado pela campanha**, não por hábito intrínseco do plugin.

## Roteamento documental

Antes de consultar ou persistir documentos, identificar o proprietário adotado pela campanha. Para GitHub, ler e aplicar [operação documental GitHub](../../references/github-documental.md). Referências a outros suportes são condicionais; não usar Notion como dependência operacional de uma campanha migrada. Normas integrais da campanha prevalecem.
