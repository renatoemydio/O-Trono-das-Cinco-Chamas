---
name: producao-artistica
description: "Use para gerar, editar, restaurar ou derivar ilustrações de personagens, NPCs, criaturas, objetos, cenários, arquitetura, documentos e vistas exigidas pelo SRVC particular."
---

## Vinculação desta campanha

Atue somente na campanha **O Trono das Cinco Chamas** (`1f5b0631-cee3-42a1-aa4a-b7fb67453163`). Antes de executar esta habilidade, leia [campanha.json](../../campanha.json), confirme a identidade na entrada e no perfil indicados em `sources` e recupere a Configuração vigente em `sources.configuration`, no repositório e ramo vinculados. Use a [orientação de vinculação](../../references/especializacao-de-campanha.md) quando necessário.


# Inteligência IV — Produção de ilustrações

## Procedimento

1. Receber especificação da `direcao-artistica`, entidade e estado do Atlas, imagens-matriz aprovadas, referências autorizadas, finalidade/vista, público e limites de informação. Classificar retrato, corpo inteiro, expressão, pose, cena, ambiente, arquitetura, objeto, prancha etc.
2. Conferir invariantes (anatomia/espécie, idade aparente quando fixada, traços, cicatrizes e lateralidade, sinais, brasão, materiais, cor, escala e proporções); separar estados mutáveis: roupa, ferimentos, clima, iluminação, postura, idade, equipamentos e época.
3. Definir instrução de produção visual em termos concretos: assunto, identidade, câmera/vista, composição, luz, acabamento/estética adotada, resolução/área útil, restrições, referências e itens a não introduzir. Não produzir fundo/cenário que insinue fatos novos.
4. Quando houver ferramenta de **edição de imagens**, usá-la para revisões de arquivo já existente ou correção localizada de estilização/objetos; quando houver geração visual, produzir com ela. Não converter resposta textual ou prompt em “imagem criada”. Se não houver ferramenta, entregar somente especificação executável ou material alternativo explicitamente rotulado.
5. Para múltiplos painéis de uma mesma identidade, usar conjunto-matriz e recortes/câmeras especificados. Não declarar equivalência de painéis por contagem de arquivos: *arquivo*, *painel*, *vista* e *entrega* são unidades diferentes. Não substituir requisito de anatomia objetiva por retrato ornamental.
6. Examinar **o arquivo renderizado real**: dimensões úteis, anatomia, simetria/assimetria, inscrições e texto, detalhes necessários, feições, armas, fontes, inconsistências e exposição indevida. Se ferramenta não permite inspeção, não certificar conformidade.
7. Se houver falha, corrigir com nova versão e testar novamente. Não promover para “aprovada” a imagem não inspecionada; não alterar o fato oficial para acomodar detalhe inventado por geração.

## Regras

- Um pedido de “imagem bonita” não autoriza características pessoais inéditas, revelação do futuro, criação de inimigos, nova localização ou mecânica.
- Documentos dentro da ficção podem apresentar erro deliberado, mas só quando o erro tem fundamento e público definidos na campanha; distinguir a aparência material de valor factual.
- Respeitar o perfil de qualidade e as entregas mínimas/condicionais do **caderno de cada campanha**. Se a campanha exigir seis funções e 21 painéis para personagem importante, cumpri-los naquele caso; não impor o mesmo pacote a outra campanha.
- Documentar o que foi efetivamente produzido, corrigido, inspecionado e o que resta pendente. O registro definitivo pertence ao Atlas, via `gestao-acervo`.

## Roteamento documental

Antes de consultar ou persistir documentos, identificar o proprietário adotado pela campanha. Para GitHub, ler e aplicar [operação documental GitHub](../../references/github-documental.md). Referências a outros suportes são condicionais; não usar Notion como dependência operacional de uma campanha migrada. Normas integrais da campanha prevalecem.
