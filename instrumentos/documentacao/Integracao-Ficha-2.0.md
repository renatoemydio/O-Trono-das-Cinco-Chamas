# Integração da Ficha 2.0

## Remissão particular E05 — DEL-036/037

Após recibo final verificado, aplicar [índice normativo E05](../../configuracao/operacional/PROTOCOLO-ENCERRAMENTO-E05.md). MEC rege o registro de encerramento, sem importador, exportador, motor ou escrita automática. Contrato técnico existente preservado.


## Coleção geral da conta

O fluxo de campanha nova usa [uma coleção versionada](https://github.com/renatoemydio/Gerador-de-Campanha/blob/9553cca49a09e5777e18cf09861cc63b59f3e1f2/integracoes/ficha-2.0/BASE-COLECAO.json) por conta proprietária. A coleção funciona por conta própria, com fichas avulsas. Cada campanha tem UUID e Projeto de IA próprios. Cada ficha tem ID técnico, revisão e, quando é uma cópia, origem verificável. A identidade do personagem pode aparecer em mais de uma campanha. O estado jogável pertence a `technical_id`.

O rodapé da coleção e o rodapé de cada ficha exibem a revisão pública do aplicativo. Confira o mesmo valor em `app_revision`, no retorno de `identificar_instalacao_ficha` e no manifesto da base da coleção. A publicação do Site usa o contador `version`. A ficha de cada personagem tem a sua própria revisão de gravação, `seq`.

### Localizar ou instalar

1. Consulte a conexão já registrada pela conta. Quando o ambiente oferecer uma lista de Sites, procure o Gerador de Fichas naquela conta. Confirme com `identificar_instalacao_ficha`, que deve devolver `mode: conta`, `contract_version`, `installation_id` e o endereço. Confirme separadamente o ID real do App conectado e reúna os campos em um recibo local com `app_id`. Se a consulta estiver indisponível ou mostrar candidatos incompatíveis, recupere a URL ou o recibo anterior antes de decidir pela instalação.
2. Quando a conta ainda não possuir coleção, provisione um Site privado e execute `gerar_ficha.py --instalar-conta --fonte CAMINHO_DA_BASE --projeto-site ID_DO_SITE --saida DESTINO`. Use o commit fixado no manifesto. O código pode chegar por um checkout autorizado ou por um arquivo de transporte nativo do Git (`git bundle`) produzido a partir do mesmo commit. O pacote retira os estados de exemplo, atribui o ID do novo Site e deixa o armazenamento inicial para o provedor. Publique, confirme a ferramenta de identificação e retenha o recibo da instalação para a próxima campanha. O Site de destino recebe seus próprios dados e vínculos.
3. No painel **Campanhas → Acessos para o ChatGPT**, emita um acesso de Gerador para o cadastro da conta. O Mestre usa o acesso emitido para a sua campanha. A delegação de personagem de jogador ou NPC usa o acesso de jogador para a ficha atribuída. Guarde os códigos em destino privado próprio, fora dos arquivos versionados.

### Importar uma ficha da Prévia

Abra a coleção geral e selecione **Importar cópia** para carregar o JSON exportado pela Prévia. Na lista geral, a ficha entra como avulsa e pode ser vinculada à campanha escolhida depois do cadastro do Projeto de IA. O endereço de entrada da instalação publicada acompanha o manifesto da coleção.

### Constituir uma campanha

1. Recupere o UUID da entrada operacional e peça ou confirme o Projeto de IA. O usuário pode começar com nome provisório. Use o endereço do Projeto, sem o link de uma conversa compartilhada. Uma campanha pode permanecer rascunho durante a preparação. Ativá-la requer o vínculo com o Projeto.
2. Consulte `consultar_colecao`. Ofereça criar um personagem com as escolhas já recebidas, vincular a ficha ou rascunho avulso, ou continuar com uma cópia ligada à nova campanha. Para a cópia, confirme a revisão e o ponto de partida. Estados e ajustes particulares ficam na ficha que pertence a cada campanha. Um cadastro encerrado continua disponível como origem.
3. Para preparar os pedidos, use `gerar_ficha.py --campanha CAMINHO --colecao RECIBO_DA_INSTALACAO --saida DESTINO`. Acrescente `--projeto-ia URL --estado ativa` quando o jogador já tiver confirmado o Projeto. `--primeiro-personagem JSON` guarda escolhas e pendências, mesmo sem biografia pronta. `--transferencia JSON` recebe `id`, `seq`, `source_campaign_id`, `action` e, quando existente, o UUID `operation`. Use `source_campaign_id: null` e `action: vincular` para a ficha avulsa, ou `action: continuar` para uma nova ficha a partir da revisão indicada.
4. Envie `pedido-campanha.json` a `registrar_campanha_ficha`, com o acesso do Gerador. Use a revisão retornada se precisar alterar o cadastro. Use o pedido de criação em `salvar_criacao` com o acesso do Mestre daquela campanha, ou o pedido de transferência em `transferir_ficha_campanha` com o acesso do Gerador. Em retomada, reutilize os pedidos e seletores gravados. Releia o cadastro, a criação ou a ficha antes de anunciar o resultado.
5. Para registrar o vínculo no GitHub, use `gerar_ficha.py --campanha CAMINHO --colecao RECIBO_DA_INSTALACAO --confirmar-campanha RECIBO_DO_CADASTRO`. Com ficha já gravada, acrescente `--ficha-confirmada LEITURA_DA_FICHA` obtida em `ler_ficha_2`. A ação produzida é `config-update` e segue a revisão do perfil e da entrada operacional. O adaptador `ficha-2.0-conta` usa o UUID da campanha como `scope`. O vínculo verificado do App alimenta o pacote do Mestre. O Gerador nunca persiste o checkpoint ou o código de acesso nessa etapa.

### Atualizar a coleção

Publique o código na instalação existente e confira a identidade, a revisão do rodapé e a importação de uma ficha de ensaio. Atualize o commit, a revisão do aplicativo e o número da publicação em `BASE-COLECAO.json`. A próxima campanha usa essa coleção pelo seu recibo de instalação.

## Contrato particular adotado por campanhas legadas

A Ficha 2.0 do Gerador 5.5.0 tem uma [base comum versionada](https://github.com/renatoemydio/Gerador-de-Campanha/blob/9553cca49a09e5777e18cf09861cc63b59f3e1f2/integracoes/ficha-2.0/BASE.json). A base é recuperada pelo commit no repositório-fonte autorizado da Prévia. Cada campanha recebe um Site e armazenamento próprios. A atualização da base pode ser reaplicada às fichas particulares por uma revisão explícita, conferida no mesmo Site da campanha.

## 1. Preparar a instância

Para atualizar uma instância que já usa o contrato legado, confira o UUID e o nome na entrada operacional e no perfil. Confirme o repositório, o ramo, o ID do Site e o identificador devolvido em `/api/campanha`.

Recupere o commit da base pelo acesso autorizado ao repositório-fonte do Site. A partir do Gerador, execute:

```bash
python3 ferramentas/gerador_campanhas/gerar_ficha.py \
  --campanha /caminho/da/campanha \
  --fonte /caminho/do/checkout-da-ficha \
  --projeto-site ID_CONFIRMADO_DO_SITE \
  --saida /caminho/da/campanha/ficha/site-preparado
```

O programa prepara `app/` e registra o commit e os hashes no manifesto. A pasta `app/` contém código, acervo e a configuração particular para publicar no Site indicado. A publicação inclui as ligações de armazenamento do projeto. A verificação posterior deve conferir o endereço publicado, a identidade retornada e as ferramentas autorizadas da ficha.

## 2. Iniciar pela biografia

Se o jogador já enviou a biografia, acrescente `--primeiro-personagem` com um JSON privado que contenha `biography`, o `name` se conhecido, `choices` com as decisões recebidas e `pending` com perguntas em aberto. Um UUID técnico v4 existente pode ser indicado como `id`. O gerador escreve `pedido-criacao.json` ao lado de `app/` e conserva o identificador no manifesto. Use os argumentos do pedido apenas na ferramenta privada `salvar_criacao` do Site já verificado.

O serviço registra as lacunas de criação. Recupere-as com `consultar_criacao`. Quando houver escolhas suficientes, processe-as com `app/scripts/operar-campanha.py`, conforme `app/documentacao/OPERACAO-PELO-CHAT.md`. Use a revisão e o identificador de operação retornados. Confirme a gravação com `ler_ficha_2` e use `concluir_criacao` quando o relatório do motor confirmar a resolução das pendências.

## 3. Vincular os serviços

1. Na entrada operacional, registre cada par `character_id` e `technical_id` em `owners.fichas` pelo [contrato de vínculos](Contratos-Operacionais-Gerador-V2.md#2a-vínculos-de-ficha-por-personagem). Guarde o endereço do Site, o adaptador e o escopo demonstrados na conferência. Use a identidade estável do personagem na campanha e o UUID que o serviço confirmou.
2. Quando o aplicativo privado da ficha estiver provisionado e testado, registre em `configuracao/perfil-campanha.json` o objeto `integrations.sheet_app` com seu ID de aplicativo, `verified: true` e a prova em `proof`. A [geração dos plugins](Geracao-Plugins-e-Escolha-Estetica.md) usa esse vínculo ao compor o pacote do Mestre. O Ilustrador consulta a identidade e as fontes visuais da mesma campanha segundo seu perfil.
3. Na operação, recupere a ficha e sua revisão pelo vínculo em vigor. Use a [consolidação por sessão](Consolidacao-da-Ficha-por-Sessao.md) para registrar a base e as alterações no repositório da campanha.

Para atualizar a base legada, valide a nova revisão em fichas de ensaio, fixe o novo commit em `BASE.json` e reconcilie o código com a configuração particular antes de publicar no Site de cada instância. Confira a leitura das fichas e dos Extras após a publicação.
