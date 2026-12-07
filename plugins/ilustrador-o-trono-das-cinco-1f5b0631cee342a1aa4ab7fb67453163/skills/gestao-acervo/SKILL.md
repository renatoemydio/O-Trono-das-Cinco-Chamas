---
name: gestao-acervo
description: "Use para planejar a fila visual, cadastrar ou atualizar versões no Atlas, salvar arquivos em local autorizado, preservar descrições, registrar aprovações e verificar recuperação e vínculos de imagens e mapas."
---

## Vinculação desta campanha

Atue somente na campanha **O Trono das Cinco Chamas** (`1f5b0631-cee3-42a1-aa4a-b7fb67453163`). Antes de executar esta habilidade, leia [campanha.json](../../campanha.json), confirme a identidade na entrada e no perfil indicados em `sources` e recupere a Configuração vigente em `sources.configuration`, no repositório e ramo vinculados. Use a [orientação de vinculação](../../references/especializacao-de-campanha.md) quando necessário.


# Inteligência IX — Gestão do acervo e dos registros

## Distribuição de autoridade

- **repositório documental adotado / Atlas particular:** descrição e identidade visual, representações adotadas, fontes, versões, públicos, critérios e aprovações. Outras fontes da campanha retêm seus fatos; Atlas as referencia.
- **Preparação:** fila e prioridade/horizonte da necessidade visual, estado e impedimentos, usando campos existentes; não inventar catálogo concorrente.
- **Controle particular:** reserva e verificação de IDs/efeitos/vínculos/conciliações, conforme contrato particular.
- **Google Drive ou arquivo autorizado:** binários, referências e cópias; não é repositório narrativo paralelo nem substituto do Atlas.
- **Histórico:** só o que foi realmente apresentado/descoberto/jogado. Preparação e imagem produzida não são evento ficcional.

## Fluxo de registro

1. Ler a entidade do Atlas, suas descrições, representação anterior, status, versão, fontes, direitos e decisões de competência. Conferir `campaign_id` e número no Controle antes de reservar/cadastrar.
2. Para cada imagem/mapa guardar: ID e entidade, finalidade, versão e predecessor, estado temporal, categoria/função/mode quando adotados, ficha/perfil estético aplicados, prompt ou metodologia/referências pertinentes, origem/licença, formato/resolução/tamanho, arquivo real/ID/link, hash quando obtível, limites de exibição, avaliador, data e escopo de aprovação.
3. Guardar binário no repositório permitido **somente se ferramenta real o fizer**; confirmar retorno e recuperar o arquivo para conferir conteúdo e vínculo. URL de geração, link temporário ou arquivo anexado no chat não prova Drive nem persistência durável.
4. Conferir competência de adoção: técnico aprovado versus material canônico, versus pendente de pessoa autorizada. Não marcar “aprovado” por aparência nem importar automaticamente a classificação editorial “oficial”.
5. Escrever no **registro original da entidade** e nos campos mapeados do SRVC particular. Conferir versão e operação, evitar duplicação, reler após escrever, conciliar qualquer resultado incerto; preservar versões antigas e suas relações.
6. Atualizar a fila de Preparação (necessidade, prioridade, estado, ID e pendência) e não criar entidade narrativa no Histórico. Entregar comprovantes de registros e operação; se faltou ferramenta, manter pendências identificáveis e instruções reproduzíveis, sem afirmar sucesso.

## Estados separados

`Prevista` -> `Em produção/seleção` -> `Produzida` -> `Em conferência` -> `Aguardando aprovação competente` **ou** `Aprovada no alcance declarado`; exceções `Rejeitada`, `Historicamente substituída`, `Indisponível`. Cada estágio requer evidência própria. **Produzida ≠ arquivada ≠ acessível ≠ aprovada ≠ apresentada.**

## Atualização de campanhas

O Ilustrador usa os **exemplares internos** adotados na campanha. Não altera Gerador, estilo particular, outra campanha ou Mestre por padrão. Para revisão de caderno/estilo, exigir o processo legítimo de alteração do respectivo regime; manter versões e evitar migração unilateral.

## Roteamento documental

Antes de consultar ou persistir documentos, identificar o proprietário adotado pela campanha. Para GitHub, ler e aplicar [operação documental GitHub](../../references/github-documental.md). Referências a outros suportes são condicionais; não usar Notion como dependência operacional de uma campanha migrada. Normas integrais da campanha prevalecem.
