# Contratos operacionais do modelo de campanha V2

Este documento descreve os programas locais incluídos no modelo e suas condições. Ele não instala um plugin, serviço de ficha ou integração remota. Quando houver dúvida entre o que o texto promete e o que foi testado, use apenas o comportamento efetivamente verificado. Os contratos da campanha e da autoridade competente prevalecem em seu âmbito.

## 1. Constituição do rascunho

O criador de esqueleto fornece uma campanha documental vazia, UUID provisório exclusivo, seis componentes, cinco bancos e cópia seletiva de instrumentos. Não publica nem emite identidades. Cada campanha deve registrar seus instrumentos e atos, fontes de regras e cenário, ficha e identidade dos serviços antes do trabalho dependente. Cópia não é adoção.

O registro de identidades usa `controle/identidades/registro.json`, diretórios/faixas/fragmentos e um descritor de compatibilidade em `controle/identidades/registros.json`. Fila, índices e catálogos são fontes distintas e identificadas. Não escrever manualmente no descritor para reservar código. O namespace `rpg.*` identifica este modelo; a adoção por uma campanha com outro formato exige migração própria, não troca de rótulos.

## 2. Preparar uma operação documental

`ferramentas/operar-documentos.py` prepara arquivos fora do repositório, sem publicação nem efeitos mecânicos. Aceita JSON UTF-8 com `campaign_id`, `cause`, `author`, `authorization`, `expected_commit` e `actions`; a revisão deve ser SHA-1 de 40 dígitos do HEAD de um repositório Git limpo. A autorização precisa ter sido obtida para a ação; a simples existência de uma string não a comprova. A saída deve ser diretório novo fora da campanha. Campos de hash são SHA-256 dos bytes atuais, ou `null` quando o arquivo ainda não existe; eles são pré-condições, não assinaturas de autoridade.

Operações suportadas:

| `kind` | Campos específicos e efeito do pacote |
| --- | --- |
| `config-update` | Pedido isolado com `expected_sha256` da entrada e `updates` dos campos admitidos para nome, estado da identidade, repositório, [vínculos de ficha](#2a-vínculos-de-ficha-por-personagem) e mídia. A troca de nome atualiza também o campo Nome da Configuração e o nome no perfil particular, quando presentes no commit-base, no mesmo pacote; conserva a identidade e a escolha estética. Instância legada sem perfil não recebe um por essa operação. A identidade UUID, os bancos e os caminhos estruturais são protegidos. Afirmações de verificação dependem de prova e autoridade reais. |
| `method-adopt` | Pedido isolado com `expected_sha256` da entrada, `expected_manifest_sha256` do manifesto de adoção e `act` com caminho e commit do ato. Produz entrada, manifesto e recibo no mesmo pacote. |
| `identity-create` | `prefix`, `expected_next`, `expected_queue_sha256`, `queue_page_expected_sha256`, `records` com `properties` e `page_content`; o escritor atribui código/número e atualiza fila, registro e derivados. A emissão só representa o estado informado e comprovado. |
| `identity-update` | `source_key`, `expected_record_sha256` calculado por `registro_ids.semantic`, `properties` completas, `page_expected_sha256`, `page_content`; código e número não mudam. |
| `document` | `path`, `expected_sha256`, `content`; escreve documento textual no âmbito permitido, sem sobrescrever original imutável ou burlar banco. |
| `bank` | `bank`, `expected_sha256`, `ordinal`, `properties` completas, `page_expected_sha256`, `page_content`; atualiza linha e página existentes. O prefixo identifica a linha de numeração e fica protegido contra edição. A emissão é privativa de `identity-create`. |
| `bank-create` | Banco `operacoes`, `vinculos` ou `pendencias`, `expected_sha256`, `identity_code` já comprovado como Confirmado, `properties` completas e `page_content`. Atualiza banco, página, catálogo e entrada. |
| `markdown` | `session`, `session_path`, `import_id`, `original_base64`, `original_name`, `origin`; exige identidade confirmada e página de sessão no repositório. Grava os bytes UTF-8 recebidos e metadados em caminho inédito. |

Um pedido pode incluir ações `bank` e `bank-create` sobre linhas distintas do mesmo cadastro. Todas as ações daquele cadastro informam o SHA-256 do mesmo `registros.json` no commit-base. Cada atualização informa também o hash da página existente nesse corte. As inclusões recebem ordinais distintos na ordem do pedido. O preparador reúne as linhas e gera o cadastro, as páginas, o catálogo, as contagens e o recibo a partir do resultado conjunto. Linha repetida, identidade conflitante ou qualquer ação inválida rejeita o pedido inteiro antes de criar o diretório de saída.

A emissão de uma identidade e a criação de um registro `bank-create` que a utilize são duas operações documentais sucessivas. Confirme a publicação da primeira, releia a identidade como `Confirmado` e então prepare a segunda. Uma operação de identidade pode incluir documentos compatíveis; outros tipos não são misturados no mesmo pedido de identidade. Não se assegura transação com qualquer serviço externo. O preparador não abre sessão, manda mensagens, atualiza ficha, valida causalidade nem atesta autorização pelo conteúdo da solicitação.

Exemplo de estrutura, somente para uma campanha fictícia já inicializada; trocar os valores e hashes pelos verificados no corte, não executar como se fossem prova:

```json
{
  "campaign_id": "00000000-0000-4000-8000-000000000001",
  "cause": "ensaio-documento-1",
  "author": "responsável pelo ensaio",
  "authorization": "ato previamente confirmado",
  "expected_commit": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "actions": [{"kind": "document", "path": "livro/rascunho.md", "expected_sha256": null, "content": "# Rascunho\n"}]
}
```

Invocação, em um clone íntegro da campanha e com o pedido fora dele:

```bash
python3 ferramentas/operar-documentos.py --repo /caminho/campanha \
  --pedido /caminho/pedido.json --saida /caminho/pacote-novo
```

O pacote contém os bytes e `pacote-git.json`, com hashes e commit-base, e um recibo documental. O operador ainda precisa conferir os objetos, verificar que a ponta não avançou, publicar por meio autorizado sem sobrescrever concorrência e reler todos os alvos. Se a ponta avançou, recuperar o novo corte antes de retomar. Git não é transação distribuída com ficha, Drive, chat ou outra campanha.

Na retomada, mesma causa com conteúdo semântico diferente é conflito. Com pedido equivalente, `already_recorded` exige que o histórico alcançável pela ponta contenha o commit que introduziu o recibo sobre a base declarada. Todos os arquivos do recibo devem estar nessa árvore com o blob Git, o SHA-256 e o tamanho esperados. O resultado informa esse commit em `recorded_commit`. Alterações posteriores nos arquivos não alteram essa prova. Se faltar evidência, o resultado é `reconciliation_pending`, com motivo e sem arquivos para reaplicar. A linha de comando retorna código 2 nesse estado. A confirmação da referência remota continua a cargo do operador.

O cadastro das cinco bases e seus catálogos serve à navegação. Um índice derivado pode estar desatualizado e uma busca negativa nele não prova inexistência. Antes de aplicar qualquer efeito, verificar ocorrência, causa, autoridade, proprietário e estado/revisão reais; conferir se já foi aplicado. A ficha tem contrato próprio.

## 2A. Vínculos de ficha por personagem

Para a coleção geral, o adaptador `ficha-2.0-conta` usa o UUID da campanha em `scope`. Confira esse UUID junto com a instalação e o ID técnico no retorno da ficha. A operação `config-update` pode receber `profile_updates` com `ia_project` e `sheet_app`, mediante `expected_profile_sha256` do perfil no mesmo corte. Os vínculos de ficha em `updates["owners.fichas"]` e o perfil entram no mesmo pacote. O perfil registra a conexão verificada e o escopo. O código de acesso fica fora do repositório.

`configuracao/entrada-operacional.json` guarda a lista canônica `owners.fichas`, inicialmente vazia. Cada vínculo é identificado pelo par `character_id` e `technical_id`. Use a identidade estável do personagem reconhecida pela campanha e o ID retornado pelo serviço da ficha. A URL localiza o serviço, `adapter` identifica como consultá-lo e `scope` registra o escopo conforme o contrato desse serviço. Os cinco campos são textos não vazios. `verified` é um booleano que registra a conferência do vínculo. A ficha continua sendo a fonte de valores mecânicos.

Envie a lista completa que deve vigorar em `updates["owners.fichas"]` com o hash da entrada no corte verificado. A atualização substitui a lista anterior. Inclua cada vínculo que deva permanecer. Pares repetidos e campos além dos seis descritos são recusados.

Exemplo dos campos de `updates` para dois personagens fictícios.

```json
{
  "owners.fichas": [
    {
      "character_id": "personagem-lia",
      "technical_id": "ficha-ensaio-lia",
      "url": "https://fichas-a.example.invalid",
      "adapter": "adaptador-ensaio-a",
      "scope": "escopo-lia",
      "verified": false
    },
    {
      "character_id": "personagem-ivo",
      "technical_id": "ficha-ensaio-ivo",
      "url": "https://fichas-b.example.invalid",
      "adapter": "adaptador-ensaio-b",
      "scope": "escopo-ivo",
      "verified": false
    }
  ]
}
```

Nos cortes legados, o leitor recupera a referência de `owners.ficha` como registrada. Confirme o personagem e o escopo pelo vínculo documental da instância e pelo serviço antes do uso. Campos de atualização `owners.ficha.*` continuam disponíveis para entradas que ainda usam somente esse formato. Para migrar, confirme os dados da ficha existente e inclua seu vínculo na lista completa que for enviada. A primeira atualização por `owners.fichas` substitui a chave legada no mesmo pacote. Os cortes anteriores continuam recuperáveis pelo Git.

Na abertura, use o commit verificado da campanha e o identificador do personagem. Informe também o ID técnico quando a sessão ou o ato de vinculação já indicar qual ficha usar. Na retomada e na consolidação, use o par registrado na sessão e o corte da entrada que fundamentou o vínculo. Confira a identidade e o escopo efetivos no serviço antes de trabalhar com o estado mecânico. Siga a [consolidação por sessão](Consolidacao-da-Ficha-por-Sessao.md) para bases, logs, efeitos e recibos.

```bash
python3 ferramentas/vinculos_ficha.py --repo /caminho/campanha \
  --commit HEAD --personagem-id personagem-lia --ficha-id ficha-ensaio-lia
```

O leitor consulta a entrada gravada no commit. Pode omitir `--ficha-id` ao identificar o vínculo inicial do personagem e pode omitir os dois seletores para recuperar a referência legada. Em ambiente somente com conector, leia a entrada no SHA do corte e aplique os mesmos critérios de correspondência exata.

Na retomada, acrescente `--commit-abertura SHA_DA_ABERTURA` e informe os dois IDs registrados na sessão. O leitor recupera o vínculo daquele commit, verifica sua posição no histórico e o compara com o mesmo par em `--commit`. O retorno inclui `opening_commit`. Se a comparação indicar mudança ou se os cortes divergirem, `reconciliation_pending` indica `reconcile_binding`. Se o par não puder ser localizado em um dos cortes, use a consulta indicada pelo resultado desse corte. Em ambiente com conector, faça a mesma comparação pelas duas revisões.

| `status` | Resultado ou consulta indicada em `required_query` |
| --- | --- |
| `resolved` | A entrada identifica um vínculo com verificação registrada. Retorna o vínculo e o corte. |
| `character_required` | `identify_character`. Recupere o identificador estável na Configuração ou na sessão. |
| `ambiguous` | `identify_technical_id`. A consulta por personagem retornou mais de um vínculo. Confirme o ID técnico adotado para a sessão entre os candidatos informados. |
| `missing` | `find_binding`. Recupere o vínculo nos registros da campanha e confirme no serviço a ficha do personagem e, quando informado, o ID técnico exato. |
| `legacy` | `confirm_legacy_binding`. A referência única foi recuperada. Confirme a identidade e o escopo pelos registros legados e pelo serviço. |
| `verification_pending` | `verify_binding`. Use o serviço e o adaptador indicados para verificar o vínculo recuperado. |
| `divergence` ou `reconciliation_pending` | `reconcile_entry` ou `recover_entry`. Concilie a configuração inválida ou recupere a entrada no corte. |
| `invalid_query` | `identify_character` ou `identify_technical_id`. Corrija o identificador informado. |

O resultado informa os seletores consultados. O comando retorna código 0 em `resolved` e 2 quando há uma consulta a resolver. Preserve a última base válida do vínculo afetado enquanto a consulta estiver pendente. Cada vínculo tem sua própria prova de revisão e escopo no serviço.

## 3. Adoção e retomada do método

As Cartas e demais normas da campanha determinam quem pode autorizar o método e em que escopo. O ato competente fundamenta o registro em `governanca/MANIFESTO-ADOTADOS.md`. A entrada operacional espelha o bloco de adoção desse manifesto. Somente `method-adopt` altera o bloco por operação documental. Uma atualização do texto ao redor pode ser preparada também em pacote de identidades. O inventário `configuracao/manifesto-instrumentos.json` registra a procedência e a integridade da fotografia do Gerador. Seu campo `available_method` indica a versão disponível no esqueleto. Na campanha nova, a adoção começa pendente e os campos de versão, fonte, revisão e ato ficam vazios nos dois registros. Propostas podem ser guardadas em Governança como documentos próprios.

### Registrar uma adoção ou substituição

1. Confirme o ato expresso à luz das normas da campanha. Registre a fonte integral e a procedência em caminho próprio da campanha. Use a fotografia de `instrumentos/` quando corresponder ao texto aprovado ou registre outra fonte autorizada em `referencias/`. A revisão da fonte é o commit da campanha que contém os bytes adotados. Guarde também a procedência de qualquer documento obtido de outro repositório. Resolva as dependências pertinentes na revisão indicada ou nas revisões próprias declaradas no ato.
2. Registre em `governanca/` um documento JSON do ato já autorizado, no formato abaixo. O caminho e o commit do ato devem ser recuperáveis antes de preparar a adoção. Preencha `supersedes` com o objeto `act` da adoção vigente quando houver uma troca. Para o primeiro registro estruturado, use `null`. Uma proposta com `kind: rpg.method_proposal` permanece propositiva.
3. Envie `method-adopt` pelo preparador documental. Informe os hashes atuais dos dois registros e o objeto `act` mostrado abaixo. Use `null` em `expected_manifest_sha256` somente na ausência do manifesto V2. O preparador confere a identidade, a cadeia de revisões, a integridade da fonte e a adoção que o ato substitui. A competência e o conteúdo do ato exigem conferência pelo operador. Publique o pacote completo pelo procedimento da seção 2, relendo a ponta para verificar o resultado.

Exemplo fictício de ato em `governanca/atos/adocao-01.json`.

```json
{
  "kind": "rpg.method_adoption",
  "campaign_id": "00000000-0000-4000-8000-000000000001",
  "authority": "autoridade prevista nas normas da campanha",
  "authorization": "referência recuperável à decisão expressa",
  "date": "2026-01-20",
  "scope": "preparação da campanha",
  "instrument": {
    "version": "7.1",
    "source": "referencias/instrumentos/metodo-v7.1.md",
    "revision": "<SHA de 40 dígitos do commit da fonte>"
  },
  "supersedes": null
}
```

Use a seguinte ação no pedido documental. A etapa de preparação calcula o SHA-256 da fonte e grava os mesmos dados nos dois registros.

```json
{
  "kind": "method-adopt",
  "expected_sha256": "<SHA-256 da entrada>",
  "expected_manifest_sha256": "<SHA-256 do manifesto>",
  "act": {
    "path": "governanca/atos/adocao-01.json",
    "revision": "<SHA de 40 dígitos do commit do ato>"
  }
}
```

### Retomar pelo corte verificado

```bash
python3 ferramentas/adocao_metodo.py --repo /caminho/campanha --commit HEAD
```

Informe o SHA do corte quando precisar recuperar uma revisão específica. O leitor coteja a entrada e o bloco de adoção no mesmo corte. Em `adopted`, retorna `method` e `source_text` com a fonte UTF-8 do commit registrado, conferida pelo SHA-256. A referência `act` aponta para a revisão do ato que identifica essa fonte. Uma troca preserva os cortes anteriores. Alterações posteriores em arquivos de fonte ou atos são lidas apenas quando vinculadas por nova adoção.

| Resultado | Significado |
| --- | --- |
| `pending` | A campanha ainda aguarda ato competente para o método. |
| `divergence` | Os registros discordam entre si ou da evidência indicada. |
| `reconciliation_pending` | Faltam registros ou objetos Git para comprovar a leitura. |
| `legacy` | A instância usa o formato anterior. O leitor apresenta o método declarado e o caminho do manifesto quando disponíveis. As fontes e os atos da instância continuam a orientar a leitura documental do perfil anterior. |

Somente `adopted` retorna código 0. Os demais estados retornam código 2 e indicam a condição da leitura. Em caso de pendência ou divergência, preserve os registros existentes e contenha o trabalho que dependa da fonte em questão. O primeiro registro estruturado numa instância legada requer conferência do que ela já adotou e um ato competente recuperável. Em ambiente somente com conector, faça o mesmo cotejo por commit e recupere os arquivos da fonte e do ato nos caminhos e revisões registradas.

## 4. Busca literal por commit

`ferramentas/buscar_textos.py` lê os objetos originais de um commit Git e grava o relatório num caminho novo fora do repositório. A busca ignora alterações da cópia de trabalho e substituições locais de objetos Git.

```bash
python3 ferramentas/buscar_textos.py --repo /caminho/campanha \
  --commit HEAD --termo "expressão" --saida /caminho/resultado.json
```

Aceita de um a oito termos literais por linha, com comparação sem distinção de caixa, sem normalizar acentos. Registra commit, hashes de blobs UTF-8 examinados, ocorrências por caminho/linha e exclusões. Links, submódulos, PDFs, binários, LFS e texto não UTF-8 não são examinados; também não são cobertas fontes externas ou ideias expressas com sinônimos. Uma pesquisa não é interpretação nem autoriza expor conteúdo reservado. Examine escopo e exclusões antes de formular qualquer negativa; recuperar fontes faltantes quando indispensáveis.

Quando o Git identifica um objeto ausente, o relatório conserva os resultados dos objetos lidos, inclui o caminho e o identificador do objeto em `excluded` e marca `complete_for_utf8_blobs` como `false`. O comando retorna código 1. Se o leitor em lote falhar durante a comunicação ou no encerramento, o comando retorna código 1 antes de gravar o relatório.

## 5. Estado de disponibilidade

O modelo contém software local para criação, preparação documental, validação, busca e composição dos plugins próprios de Mestre e Ilustrador. As bases completas de plugins são versionadas no Gerador. Não há garantia de um ambiente Python/Git no dispositivo do jogador; os programas locais não publicam remotamente por conta própria. Serviços de publicação, ficha, mídias e mestragem precisam ser identificados e testados na instância. Os ensaios automatizados de dados fictícios não certificam a operação remota nem uma campanha real.

## 6. Plugins e escolha estética por campanha

Aplicar a [etapa de geração dos plugins](Geracao-Plugins-e-Escolha-Estetica.md) na criação integral. O esqueleto conserva o contrato anterior de rascunho e acrescenta os instrumentos visuais neutros e um perfil sem preenchimento estético. O gerador de pacotes exige identidade coerente, repositório indicado e escolha estética expressa, com sua origem.

`configuracao/perfil-campanha.json` e `configuracao/visual/CADERNO-ESTETICO.md` pertencem exclusivamente à campanha. O primeiro registra a escolha; o segundo especifica sua aplicação. Nenhum desses valores particulares é gravado nos modelos ou nas bases gerais. A pergunta obrigatória é **“Qual padrão estético você quer para esta campanha?”**; resposta anterior válida é recuperada sem repetição, e ausência de resposta não adota um estilo.

Os pacotes específicos contêm `campanha.json` com identidade, repositório, ramo, função e caminhos das fontes próprias. Consultar a entrada e o perfil vivos antes de operar; não usar nomes ou vínculos de outras campanhas. A composição não herda os Apps de ficha particulares ligados aos plugins gerais. Integração de ficha é etapa posterior e explícita.

O manifesto dos pacotes registra os arquivos e seu estado real. Conteúdo gerado, publicado, conectado e verificado são estados separados. Uma repetição idêntica não duplica resultados; uma divergência existente exige conciliação. Publicação usa a ferramenta própria disponível e seus retornos, com conferência antes de repetir uma operação incerta. Não criar servidores, acessos ou instalação fictícios para concluir a etapa.
