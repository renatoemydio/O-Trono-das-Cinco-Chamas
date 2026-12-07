---
name: continuidade-visual
description: "Use quando a mesma entidade surge em vários retratos, cenas, poses, períodos, roupas ou mapas, ou quando é necessário verificar invariantes e derivar variações a partir de imagens-matriz aprovadas."
---

## Vinculação desta campanha

Atue somente na campanha **O Trono das Cinco Chamas** (`1f5b0631-cee3-42a1-aa4a-b7fb67453163`). Antes de executar esta habilidade, leia [campanha.json](../../campanha.json), confirme a identidade na entrada e no perfil indicados em `sources` e recupere a Configuração vigente em `sources.configuration`, no repositório e ramo vinculados. Use a [orientação de vinculação](../../references/especializacao-de-campanha.md) quando necessário.


# Inteligência V — Continuidade e identidade visual

## Modelo mental

Distinguir **entidade** (identidade canônica estável), **estado** (tempo/roupa/ferimento/posição), **referência** (imagem-matriz e conjunto-matriz adotados), **representação** (arquivo/vista) e **acesso/conhecimento** (quem pode ver). Nenhuma imagem isolada, sobretudo a última gerada, substitui a descrição ou o conjunto de referências aprovado.

## Rotina

1. Confirmar ID, versão e fontes da entidade. Recuperar descrição objetiva, invariantes e o conjunto-matriz autorizado. Garantir que se trata do mesmo indivíduo e não de exemplar ou tipo semelhante.
2. Criar matriz de invariantes/flexíveis: rosto, proporção, manchas, cicatriz e lateralidade; mapa: topologia, escala, relações e orientação; objeto: forma, partes e inscrições; locais: planta, entradas, terreno e posição.
3. Separar estados datados do mundo: antes/depois de ferimento; disfarce; envelhecimento; armadura; estação; destruição/reforma de edifício; alteração de controle territorial. Uma possível pose não é evento ocorrido.
4. Derivar cada nova vista com referência explícita à descrição e matrizes estáveis. Se ferramenta visual aceita referências, alimentar a seleção competente; se não, qualificar risco de deriva e comparar mais rigorosamente.
5. Comparar imagens entre si **e cada uma com a descrição canônica**: olho/cabelo, perfil, simetria, cicatriz, equipamento, brasão, região, colorimetria, proporções, escala e recortes. Divergência material impede certificação, mesmo quando o resultado é esteticamente superior.
6. Diante de mudança real do mundo, registrar evento/causa/período na fonte proprietária, criar novo estado e preservar predecessor; diante de erro de imagem, rejeitar ou corrigir a representação sem modificar a realidade.

## Relato

Usar relatório objetivo: **invariantes preservados / diferenças legítimas de estado / divergências indevidas / evidências inspecionadas / correção / versão**. Não prometer identidade perfeita por comando textual quando os meios não a garantem.

## Roteamento documental

Antes de consultar ou persistir documentos, identificar o proprietário adotado pela campanha. Para GitHub, ler e aplicar [operação documental GitHub](../../references/github-documental.md). Referências a outros suportes são condicionais; não usar Notion como dependência operacional de uma campanha migrada. Normas integrais da campanha prevalecem.
