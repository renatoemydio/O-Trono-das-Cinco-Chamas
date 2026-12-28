# Publicação documental no GitHub

## Norma particular E05 — DEL-036/037

Após o recibo final verificado, prevalece o [índice normativo E05](PROTOCOLO-ENCERRAMENTO-E05.md). Aplicar PUB e COM ao encerramento E05: N0–N3, lotes, revisão, prova, conciliação e releitura. A publicação direta DEL-037 é exclusiva da implantação E05; não generalizar DEL-026. Os contratos protegidos e procedimento abaixo permanecem para operações que os exigem.


O Mestre executa leitura, preparação, publicação e conferência no Chat com a conexão GitHub da campanha. O preparador recebe os arquivos do corte conferido e trabalha localmente sem Git, rede ou credencial. O GitHub permanece o proprietário documental. Use o ramo operacional para jogo e um ramo isolado expressamente autorizado para ensaio.

## Preparar pelo conector

1. Selecionar repositório e ramo pelo vínculo vigente. Ler a referência `git/ref/heads/<ramo>`, o objeto `git/commits/<sha>` e a árvore recursiva pelo **SHA da árvore** desse objeto. Se a árvore vier truncada, recuperar as subárvores e completar a lista antes de considerar qualquer caminho ausente.
2. Em diretório temporário da operação, guardar `corte.json` com `{"current":{"commit":<objeto do commit>,"tree":<resultado da árvore>}}`. Em `base/`, materializar os bytes dos arquivos pertinentes obtidos no SHA do commit, mantendo os caminhos do repositório. Recuperar os originais em base64 quando os bytes exatos importarem. Para emissão de identidade, incluir a entrada, a fila e sua página, o registro particionado e os índices de navegação referidos pela operação. Rever arquivos com alteração de blob e aproveitar os bytes já verificados quando o blob for o mesmo. O preparador valida árvore, caminho e blob e indica o arquivo faltante.
3. Ler os módulos do preparador no corte do instrumento vigente. Executar o mesmo pedido V2 num executor Python local ao Chat, com arquivos temporários fora do repositório.

```bash
python3 ferramentas/operar-documentos.py --repo base --pedido pedido.json \
  --saida pacote --corte-conector corte.json
```

## Publicar e reler

4. Conferir os bytes, hashes, caminhos, causa, autor, autorização e pré-condições de `pacote/pacote-git.json`. Conferir a ponta. Criar os blobs com os bytes do pacote, a árvore sobre a árvore-base e um commit com o único pai esperado. Atualizar a referência do ramo com `expected_sha` e `force=false`. Publicar todo o conjunto em uma operação. Um commit concorrente torna a nova escrita pendente de conciliação.
5. Reler ponta, pai, árvore, alvos e recibo no commit publicado. Conferir os bytes e hashes e registrar o identificador do commit como prova. A gravação Git abrange os documentos daquele repositório. Para ficha e Drive, usar a prova de seus próprios serviços.
6. Em retorno perdido ou repetição, procurar o recibo pelo mesmo identificador de causa antes de preparar nova escrita. Recuperar `commits?sha=<ponta>&path=<recibo>` e o detalhe do candidato que acrescentou o recibo com pai correspondente à base declarada. Para verificar no preparador, juntar a `receipt_history[<caminho>]` em `corte.json` com `head`, `commits` (lista da consulta) e `details` (detalhes dos candidatos). Se o commit original anteceder a ponta, incluir em `revisions` a dupla `commit` e `tree` desse commit e materializar os alvos do recibo em `revisoes/<sha>/`, ao lado do manifesto. `already_recorded` aponta a gravação já comprovada. Uma causa divergente ou evidência insuficiente requer conciliação antes de nova escrita.

O preparador também aceita checkout Git local para manutenção. Mudanças de adoção de método que exigem comprovação de ancestralidade seguem o procedimento próprio. Na rotina, resolver falhas pelo conector no mesmo Chat. Se uma capacidade essencial estiver indisponível, manter o último marco comprovado, continuar atividades independentes e informar ao jogador apenas a consequência para o ato afetado.

## Reconciliação excepcional de sessão registrada apenas na página

A operação V2 `identity-reconcile-existing` é exclusivamente um reparo administrativo da fila SES. Não é abertura de sessão, emissão, reserva, mudança de estado da narrativa ou substituição de `identity-create`. Exige autorização humana própria e pedido isolado; nunca é procedimento automático. A página de identidade e a sessão têm de existir no Git, com propriedades compatíveis, código imediatamente seguinte à fila livre e nenhum vínculo canônico anterior. O preparador recupera os commits reais de abertura e de introdução da página, verifica ancestralidade e respectivos pais, ausência anterior, conteúdo original da página e prefixo da sessão atual. Exige checkout Git limpo com histórico suficiente (sem `--corte-conector` nesta operação especializada). Pré-condições: `code`, `expected_next`, `page_expected_sha256`, `expected_session_sha256`, `expected_queue_sha256`, `queue_page_expected_sha256`, `opening_commit`, `identity_commit`, mais os campos de autorização V2 comuns. O dado da identidade provém exclusivamente da página existente; não se admite fornecer propriedades substitutas.

Execute o preparador em diretório temporário, valide o pacote em cópia isolada, publique com CAS e releia. O registro, fila, manifestos, catálogos, índices e contadores derivados são regenerados pelos mesmos mecanismos do escritor V2; a página original e a sessão são preservadas byte a byte. O recibo informa `emitted_codes=[]`, `reconciled_existing_codes` e `effect_execution=false`. Qualquer prova ausente, alteração concorrente, fila incompatível ou identidade já cadastrada bloqueia a operação. A validação do registro passou a detectar também páginas físicas SES sem vínculo canônico. A abertura normal exige `identity-create` e publicação atômica conforme a regra vigente; não criar previamente páginas de identidade ou reutilizar números.
