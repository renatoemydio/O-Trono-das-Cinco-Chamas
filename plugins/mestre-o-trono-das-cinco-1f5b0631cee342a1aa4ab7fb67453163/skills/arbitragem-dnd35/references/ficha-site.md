# Operar a ficha conectada

Aplicar quando a campanha ou o proprietário tiver adotado a ficha do site.
Não presumir personagem ou campanha por semelhança de nome. Usar somente
ferramentas realmente disponíveis. O site guarda ficha e saldos; Histórico,
preparação narrativa e processos permanecem na fonte particular da campanha.
Não copiar transcrições ou recibos para campos da ficha.

## Consolidar o estado ao concluir uma sessão

Use este procedimento quando a campanha tiver adotado a consolidação e
o site anunciar `integration.session_consolidation=1`.
Confira os ajustes mecânicos e a revisão final. Preserve a prova e a cópia
restaurável no procedimento de encerramento da campanha. Em O Segundo
Despertar, a consolidação é uma operação técnica após o recibo efetivo do CP10.

Releia a ficha oficial e confira se ela ainda está na revisão conciliada.
Se mudou, concilie as alterações posteriores antes de gravar o corte. O
recibo do preparo do próximo jogo e os aceites intermediários não constituem
o recibo efetivo de encerramento.

Use o auxiliar empacotado, com a revisão conferida como `cutRevision`.
`session_consolidate` recebe `session` no formato `SES-000000` com o número real
da sessão e `receipt` com o SHA-256 do recibo final efetivo arquivado na sessão.
Use uma `request_id` estável vinculada a esse encerramento, com causa breve.
Envie pelo caminho direto `alterar_ficha` e exija `verified=true`.
Confira a gravação com a mesma chave em caso de perda da resposta.
Depois da gravação, releia saldos, condições e o marco de consolidação.
Lançamentos anteriores continuam recuperáveis pelos arquivos de prova e pelas
cópias. A ficha mantém os saldos, os vínculos e os marcos que ainda têm efeito.

## Conferir a ficha na abertura e na retomada

Quando a campanha tiver adotado a consolidação e autorizado a leitura, aplicar a [recuperação da ficha por personagem](../../mestragem-autonoma/references/recuperacao-da-ficha.md). Conferir identidade e escopo no retorno do serviço e usar o registro de operações da sessão quando estiver disponível e vinculado à mesma ficha.

## Pedidos pelo Chat — fila e motor da ficha aberta

Usar somente quando `solicitar_alteracao` e `consultar_pedido` estiverem
realmente disponíveis. Não requer serviço externo nem Python no chat. O motor
é executado na ficha aberta, com “Receber pedidos do Mestre” ativado. Pode ser
outro aparelho, na mesma conta e ficha. Página fechada, suspensa ou oculta não
oferece processamento imediato. Estar publicado na internet não é estar aberto.

1. Identificar a ficha com `listar_fichas`. Ler `ler_ficha(secao=resumo)` e
   conferir `integration.mode=browser-queue`, `available=true` e contrato 2.
   O resumo fornece entradas, identidades, revisão e assinaturas; não é uma
   consulta de projeções calculadas. Não inferir PV final por subtração manual.
2. Conferir a ocorrência autorizada e as ações efetivamente anunciadas em
   `integration.actions`. Para vida, `vital` e `temp_hp` abrangem dano, cura
   e PV temporários. `vital` recebe
   `mode:damage|nonlethal|heal`, `amount` inteiro positivo e, para dano, `type`
   com ID vigente (ex.: `cortante`, `perfurante`, `concussao`). Cura não recebe
   `type` nem `reserves`. `temp_hp` recebe apenas `amount`, inteiro não negativo.
   O motor da ficha valida as regras e calcula o efeito real.
3. Enviar `solicitar_alteracao` com `ficha_id`, `request_id` causal estável,
   `contract_version:2`, `expected_revision`, `engine_hash`, `base_hash` da
   leitura, `action`, `params` e `reason` breve, derivado da ocorrência autorizada.
4. `pending` significa aguardando, nunca gravado. Informar isso claramente.
   Consultar `consultar_pedido` com o MESMO ID. Somente `applied=true` e
   `status=applied`, com revisão, chave e comando correspondentes, confirmam
   gravação. `processing` significa iniciado, ainda sem confirmação.
   Não alegar que o chat continuará consultando sozinho depois de encerrar a
   resposta. Se ainda pendente, comunicar o estado real e a necessidade de
   ficha visível com recepção ativada; não criar automação nem serviço externo.
5. Prazo de 5 minutos para INICIAR. `expired` não é executado ao abrir depois.
   Pedido já iniciado conserva seu ID para recuperar uma gravação cuja resposta
   se perdeu. Cancelamento só é garantido para `pending`; conferir o retorno
   de `cancelar_pedido`. Nunca anunciar cancelamento de pedido em processamento.
6. Resposta perdida: consultar o mesmo ID antes de reenviar; se necessário,
   repetir argumentos idênticos. Nunca usar nova chave para contornar incerteza.
   Não enviar vários efeitos contra a mesma revisão: aguardar a confirmação,
   reler e enviar o próximo. `conflict` exige reavaliar na ficha atual; jamais
   trocar apenas a revisão. `rejected` exige corrigir a causa e nova autorização
   somente se a ação deixar de corresponder à intenção já autorizada.
7. Mudança de motor ou contrato recusa processamento. Solicitar atualização da
   página ou da integração conforme o erro. Layout e posição dos botões não são
   usados. Sem ferramentas da fila, manter apenas o caminho Python abaixo se
   houver execução real e versão compatível; nunca criar patches manualmente.
8. Para afirmar um saldo final, usar uma leitura calculada realmente disponível
   ou a confirmação visual da ficha. O recibo desta etapa confirma a operação e
   a revisão; não fornece todas as projeções. Não inventar um saldo.

XP, inventário, moedas, condições e companheiros continuam fora desta fila.
As operações de magia e recursos são habilitadas apenas quando constarem em
`integration.actions`; outros comandos continuam pelo auxiliar Python quando
houver execução real. Não presumir disponibilidade sem consultar as ferramentas.


### Consulta calculada de magias e recursos pela ficha aberta

Quando `solicitar_consulta_calculada` estiver disponível e a ficha anunciar
`integration.queries` com `magias_e_recursos`, esta leitura usa o motor da
ficha aberta e **não altera o personagem**.

1. Ler `ler_ficha(secao=resumo)` e usar os dados da mesma revisão. Enviar
   `solicitar_consulta_calculada` com `ficha_id`, `request_id` causal
   estável, `contract_version:2`, `expected_revision`, `engine_hash` e
   `base_hash` do campo `state_hash`. Opcionalmente fornecer `params`:
   `sections` contém uma ou mais de `preparadas`, `repertorio`,
   `espacos`, `recursos`, `configuracoes` e `talentos`;
   `className` e `level` filtram classe e nível. Pedir só o necessário.
2. Consultar `consultar_pedido` com o mesmo ID. Só `status=completed`,
   `completed=true` e `result` presente fornecem a leitura calculada.
   `pending` ou `processing` não são resultado. A consulta não cria
   evento da ficha, não gasta nem recupera recursos. Um resultado antigo pode
   ser removido após 24 horas; se ausente, faça nova leitura da revisão atual.
3. Para usar uma magia, obter em `preparadas` o `groupKey` calculado e
   enviar `prepared_use {group:GROUP_KEY}` somente após a conjuração
   autorizada. Se houver variantes com metamagias ou espaços diferentes,
   distinguir a variante escolhida; não inventar o identificador ou a escolha.
4. Para preparar, usar `repertorio`, `espacos.channels` e
   `espacos.recovery` da consulta para identificar magias, espaços,
   escolas e dados de recuperação. `magic_prepare_edit`,
   `magic_restore_last`, `magic_preset_save` e `magic_preset_apply`
   passam por `solicitar_alteracao`, sempre que a ação constar da lista
   atual. Os parâmetros e as condições estão na seção de preparação abaixo.
5. Para recursos, a leitura `recursos` informa saldo calculado, capacidade,
   condição e `inQuickTable`. Usar IDs verdadeiros; para
   `quick_resources_restore_all`, selecionar somente recursos elegíveis da
   tabela, com os marcos reais e confirmação quando exigidos pelo motor.
   Recuperação, descanso, passagem de período e escolha de magia armazenada
   precisam ter ocorrido na campanha; nunca presumir só porque o botão existe.
6. A cada alteração reler a ficha e a revisão antes de um novo pedido; não
   usar um resultado antigo como saldo atual. Conflito exige nova consulta e
   reavaliação. As ações de classe, cadastro e talentos seguem a lista
   anunciada e as decisões autorizadas do jogador. O motor valida as regras;
   texto livre de talentos e metamagias não se torna automaticamente mecânico.

Se a ferramenta dedicada de consulta ainda não aparecer, a mesma consulta
pode ser enviada por `solicitar_alteracao` com
`action:"consultar_magias_recursos"`, os mesmos dados de ficha e revisão,
`params` com os filtros e uma `reason` técnica curta como “Consulta
calculada”. Ela continua sendo **somente leitura**: `status=completed` e
`result` confirmam a consulta; não há gravação de personagem. Se a interface
do Chat recusar a ação por conservar o esquema anterior, abra uma nova conversa
com o Mestre para carregar as ferramentas atualizadas; não finja que consultou.

A ficha deve estar aberta, visível e com a recepção ativada na mesma conta.
Sem essa condição, informe que a consulta ou alteração está aguardando; não
declare o efeito concluído nem ofereça a fila como se funcionasse com a ficha
fechada. Se a ferramenta ainda não estiver disponível, use apenas o caminho
Python compatível quando houver execução real.


## Leitura e cálculo com auxiliar Python — caminho existente

1. Usar `listar_fichas` e selecionar a identidade inequívoca. Reutilizar uma
   identidade já conferida enquanto válida. `ler_ficha(secao=resumo)` permite
   consultar entradas e identidades; saldos derivados precisam do motor.
   Verificar conexão e identidade não exige Python; calcular e preparar uma
   alteração exigem a execução do auxiliar.
2. Sem uma cópia local conferida, obter `ler_ficha(ficha_id, secao=estado,
   parte=0)` e as partes restantes, de zero até `partes-1`. Guardar o
   `structuredContent` integral por composição de ferramentas em arquivo
   temporário; não transcrever o estado no chat ou reconstruí-lo do resumo.
   Para várias partes, salvar uma lista JSON das respostas completas.
   `operar_ficha.py` reúne e confere identidade, escopo, revisão, motor,
   assinatura, índices e cobertura. Revisão diferente exige outro conjunto.
3. Executar com Python 3, a partir da raiz desta habilidade:

   `python3 scripts/operar_ficha.py --raw /caminho/estado.json --output /caminho/visao.json --cache-output /caminho/base-confirmada.json`

   O auxiliar confere a assinatura e seleciona entre os motores instalados o
   pacote cujo SHA-256 coincida exatamente com `engine_hash` publicado. Uma
   opção `--bundle` explícita também é conferida. A saída calculada fornece
   PV, bônus, carga, recursos e preparações. Ler só as seções pertinentes e
   respeitar a publicidade de informações da campanha.
4. Em leituras seguintes, se `ler_ficha_incremental` estiver realmente exposta
   e a cópia local persistir, passar `ficha_id`, `desde_revision` e `base_hash`
   dessa cópia. Salvar a resposta e executar o mesmo comando acrescentando
   `--base-cache /caminho/base-confirmada.json`; manter `--cache-output` para
   atualizar a base recebida. O auxiliar reconstrói o estado, confere a base,
   identidade, motor e assinatura final antes de calcular. `requires_full`,
   cache ausente/corrompido, revisão incompatível ou motor diferente exigem
   leitura completa. Não usar só o cache como se fosse uma consulta atual.

`--cache-output` guarda apenas o estado recebido do servidor e conferido,
mesmo quando houver `--command`. Nunca adianta a base para o resultado candidato
antes da confirmação remota. Uma atualização incremental pode então confirmar a
nova revisão sem transferir novamente toda a ficha. Se a ferramenta incremental
não estiver disponível, a leitura completa continua funcionando.

## Alteração autorizada

1. Conferir regra, ocorrência confirmada, recursos, autorização e identidade.
   Criar uma chave causal estável com 8–100 letras, números, `_` ou `-`.
   Em retentativa conservar a chave e o pacote original. Se houver dúvida de
   gravação, consultar `conferir_alteracao` antes de recalcular ou repetir.
2. Gravar JSON com `request_id`, `action` e `params`. `reason` técnico é
   opcional no arquivo: o auxiliar gera um texto curto quando omitido.
   **Recuperar usos não exige que o jogador explique o motivo**, nem um campo
   `reason` em `params`. Recursos com `recoveryPeriod` exigem o marco real da
   campanha (`cycle`) e `conditionConfirmed:true`; não usar o relógio civil.
   Armazenamento de contramágica exige também `storedSpell` identificado. O registro técnico do transporte permanece automático.
   Se informar `reason`, usar no máximo 500 bytes. Campos mecânicos exigidos
   por outras operações, como o registro de XP, conservam seu contrato próprio.
3. Executar o auxiliar com `--command /caminho/comando.json` e
   `--output /caminho/pacote.json`. Isso valida estado e transição e produz os
   argumentos completos para `alterar_ficha`; não realiza gravação remota.
4. Passar o JSON produzido integralmente a `alterar_ficha` por composição de
   ferramentas. Não editar `patch`, revisão ou assinaturas à mão. A alteração
   preserva o comando original e a compatibilidade com cópias e desfazer.
5. Confirmar `verified=true`, identidade, chave e assinatura. Para resposta
   perdida, consultar `conferir_alteracao` com a mesma chave e conferir comando
   e assinatura; `repeated` indica efeito já gravado, não outro consumo.
   Reconsultar o estado pertinente quando necessário para comunicar o saldo.

O navegador apresenta contadores imediatamente e sincroniza cliques em blocos.
Enquanto houver sincronização pendente, sua previsão local não constitui saldo
confirmado do Mestre. Nunca recriar por conta própria cliques já enfileirados.
Se o jogador relata uma alteração ainda pendente, reler o servidor e conciliar
sua confirmação antes de registrar o mesmo efeito por outra via. Não remover
pedidos do aparelho nem sobrescrever a ficha para fazer os números coincidirem.

Conflito de revisão exige nova leitura e avaliação do efeito presente. Nunca
trocar a revisão de um pacote velho para forçá-lo. Motor desatualizado exige
atualizar esta integração; não desabilitar a conferência nem substituir as
fórmulas. Falta de Python ou ferramenta bloqueia apenas a operação dependente.
Não pedir aprovações adicionais para ocorrências ordinárias já autorizadas.

## Configurações da preparação de magias — comandos legados

Esta seção descreve os comandos antigos do caminho Python. Na fila, preferir
`magic_preset_save` e `magic_preset_apply`, conforme a seção “Preparação
de magias e recuperação em lote”; renomear e excluir também estão disponíveis
quando anunciados em `integration.actions`.

- As configurações ficam em `state.ui.bio.preparationPresets`; consultar IDs
  e nomes atuais. São modelos de preparação, distintos da preparação narrativa
  de uma sessão. Salvar captura as magias atualmente preparadas, suas
  quantidades, canal, nível do espaço, grimório e metamagias reconhecidas.
- `preparation_preset_save` aceita `{name}` para criar ou `{id,name}` para
  atualizar uma configuração com a preparação atual. Renomear usa
  `preparation_preset_rename {id,name}` e excluir usa
  `preparation_preset_delete {id}`. Esses comandos não consomem nem recuperam
  recursos. Não inventar entradas, IDs ou configurações pelo nome sugerido.
- Aplicar usa `preparation_preset_apply {id}`. O motor substitui as preparações
  ainda disponíveis nos canais abrangidos, mantém outros canais e valida
  quantidades, espaços, escolas, grimórios e metamagias. **Não recupera espaços
  gastos, não concede descanso e não reinicia usos.** Se faltar capacidade,
  resolver a limitação real; não recuperar recursos silenciosamente.
- Em dados antigos, pode haver magia sem volume vinculado. Somente com o
  grimório efetivamente identificado e escolhido, aplicar com `{id,book}` ou
  `{id,books:{ID_DA_MAGIA:ID_DO_GRIMORIO}}`; pode combinar um `book` comum com
  exceções em `books`. O motor guarda o vínculo no mesmo comando atômico para
  reutilizações seguintes. Não presumir volume I/II, forjar repertório ou
  remover `bookPending` à mão. Perguntar apenas a escolha de volume que faltar.
- Configuração inexistente, nome duplicado, recurso insuficiente ou vínculo
  inválido impedem a alteração inteira. Não aplicar parcialmente nem dizer
  que salvou antes da confirmação remota.

## Comandos frequentes

A tabela inclui comandos que permanecem apenas no caminho Python. Na fila,
enviar somente os que a ficha anunciar em `integration.actions`.

| Finalidade | `action` | `params` |
| --- | --- | --- |
| Dano letal | `vital` | `{"mode":"damage","amount":7,"type":"cortante"}` |
| Cura | `vital` | `{"mode":"heal","amount":7}` |
| XP, variação | `xp` | `{"amount":100,"session":"SESSAO_ATUAL","reason":"OCORRENCIA_CONFIRMADA"}` |
| Moeda, variação | `coin` | `{"coin":"PO","mode":"add","amount":-5,"item":"ID_DA_PILHA"}` |
| Consumível ou carga | `consume` | `{"id":"ID_DO_ITEM","amount":1}` |
| Recurso, consumo | `resource_use` | `{"id":"ID_DO_RECURSO","amount":1}` |
| Recurso manual, recuperar | `resource_restore` | `{"id":"ID_DO_RECURSO"}` |
| Salvar última preparação | `magic_preset_save` | `{"name":"Ataque com fogo"}` |
| Aplicar configuração sem recuperar | `magic_preset_apply` | `{"id":"ID_DA_CONFIGURACAO"}` |
| PV de companheiro | `companion_hp` | `{"id":"ID_DO_COMPANHEIRO","delta":-3}` |

`resource_restore` só recupera recursos com `recovery=manual`, até a capacidade
atual, sem excedê-la. Para saldo já completo ou consumo em zero, não insistir
nem transformar cliques sem efeito em avisos burocráticos. Falhas reais de
regra ou persistência devem ser informadas com clareza.

`quick_batch` recebe `{commands:[{id,action,params,at}]}`, com 1–30 comandos
reais e IDs distintos da chave externa. Admite `stock_step`, `ammo_step`,
`supply_step`, `consume`, `resource_use`, `resource_restore`, `vital`,
`prepared_use` e `ammo_select`. Preservar ordem e horários reais das ocorrências,
pois uso, recuperação, dano e cura não são intercambiáveis. O lote inteiro é
validado e gravado atomicamente; não é preciso esperar completar 30 comandos.
Configurações salvas não pertencem a esse lote. Não inventar cliques para
preencher um bloco nem agrupar ocorrências que exijam decisões intermediárias.

Conferir condições e contrato no motor para cada uso; exemplos não autorizam
efeitos sem ocorrência real. Consultar `apply_command` e o módulo do comando no
ZIP quando faltar seu contrato. Demais campos continuam com os mesmos comandos
da interface; não escrever diretamente nos registros para contornar o motor.

## Remoção e quantidade zero no inventário

- A política `state.ui.bio.inventoryLifecycle=1` remove automaticamente da lista ativa qualquer item com quantidade zero. Para fichas antigas sem essa marca, executar uma vez `inventory_cleanup {}` e confirmar a gravação antes de outras alterações de inventário. Não modificar a marca diretamente. O site também aplica essa migração ao abrir a ficha.
- `item_delete {id}` aceita todos os tipos, inclusive moedas e recipientes com conteúdo. Zera a quantidade da pilha selecionada, libera o equipamento em uso e conserva o registro no histórico de removidos. O conteúdo de um recipiente removido é transferido para o personagem, sem perda de unidades.
- `item_restore {id}` recupera a quantidade removida manualmente. Se o item foi esgotado, é obrigatório informar `item_restore {id,qty}` com a quantidade positiva efetivamente recebida. Não restaurar automaticamente unidades consumidas.
- `coin {coin,item,mode:"add",amount}` com quantidade positiva pode repor uma pilha removida: acrescenta apenas a quantidade informada, sem recuperar o antigo saldo. Antes de selecionar a pilha, conferir as pilhas ativas da mesma denominação e seu local.
- Quantidade física e cargas são diferentes. Varinhas comuns conservam o exemplar ao esgotar as cargas. No motor que aplica `consumableLifecycle=1`, gastar a última unidade de um consumível ou a última inscrição/carga de um objeto marcado para esgotamento retira o exemplar da ficha. Uma inscrição já gasta deixa a lista ativa; as demais continuam utilizáveis. O site aplica a compatibilização de consumíveis ao abrir a ficha.

## Edição em massa do inventário

`inventory_bulk_edit` recebe `{ids:[ID_1,ID_2],changes:{...}}` para 1–500 itens ativos, sem IDs repetidos. Aplicar somente a seleção e os campos autorizados. Todos os itens são validados e gravados juntos; erro em qualquer item recusa o conjunto inteiro. O histórico e Desfazer conservam o lote como uma única alteração.

Campos opcionais de `changes`:

- `category`: ID de categoria existente ou `""` para retirar a categoria pessoal.
- `quantity`: `{mode:"set",value:5}` define a quantidade de cada item; `{mode:"add",value:-2}` subtrai duas unidades de cada um. Nenhum saldo pode ficar negativo; zero remove o item e preserva o conteúdo de recipientes. Objetos com cargas continuam limitados a um exemplar por registro; não altera suas cargas.
- `price`: valor unitário em PO como texto decimal, por exemplo `"12,50"`. Moedas têm valor unitário fixo e devem ser excluídas de uma seleção que altera preços. Um preço diferente substitui a avaliação automática por cargas ou páginas, sem alterar cargas ou conteúdo.
- `tags`: texto de etiquetas pessoais, separadas por vírgula; vazio remove as etiquetas pessoais. Identidades internas de importação são preservadas.
- `location`: `"carried"`, `"stored:Depósito"` ou `"item:ID_DO_RECIPIENTE"`. Move o estoque inteiro dos itens selecionados. O destino não pode fazer parte da seleção nem criar ciclos; equipamentos movidos são retirados de uso.

Campos omitidos são preservados, incluindo modelos, propriedades mágicas, cargas, recursos e vínculos. Conferir as identidades reais, o efeito sobre cada quantidade e eventuais remoções antes de preparar o pacote. Não converter uma solicitação de implementar a interface em alterações dos bens do personagem.


O comando `inventory_relocate_archived` recebe `{fromContainers:[ID_ORIGEM,...],destination:ID_DESTINO}`. Ele atualiza o vínculo de itens arquivados com quantidade zero para o recipiente de destino e preserva o conteúdo ativo, as quantidades e o histórico. Os recipientes devem estar ativos com um exemplar cada, a lista de origens deve ter de 1 a 500 IDs distintos e o destino deve ser diferente de todas as origens. Use o auxiliar com o motor correspondente ao site quando a operação tiver sido autorizada. Na fila, a ação só pode ser enviada quando constar de `integration.actions`.

## Ficha: dados do personagem, sem controle narrativo

A ficha registra identidade, propriedades intrínsecas, regras, condições mecânicas e valores estruturados do personagem. Não usar descrições, usos, nomes, observações de equipamento ou magias como diário, checkpoint ou lembrete para o Mestre.

- Compra, entrega, vendedor, data, cena, promessa, prazo, itinerário, último acontecimento, decisão ainda não tomada e “não usou/não equipou/continua vazio” pertencem ao Histórico ou Controle da campanha. Não acrescentar essas frases como precaução.
- Quantidade, recipiente, espaço equipado, carga, usos, magias armazenadas, páginas ocupadas e vigência têm um único campo ou contador competente. Não repetir o valor em prosa ou no nome. Atualizar o campo correspondente; se faltar suporte, apontar a lacuna fora da ficha.
- Preservar aparência, inscrição física, funcionamento, ativação, frequência, requisito, restrição e exceção mecânica. “Concede +3 enquanto equipado” é regra; “Saculi ainda não equipou” é controle narrativo. Um livro sem magia pode ser identificado como exemplar mundano; não registrar a cena da leitura na descrição.
- Benefício permanente adquirido é efeito mecânico independente da posse do objeto; não repetir aquisição, descanso ou recompensa ao limpar textos. Histórico técnico de operações e referências de origem permanecem preservados, sem serem copiados para campos visíveis.
- Antes de gravar, revisar TODOS os textos novos ou alterados: cada frase descreve uma propriedade/regra, ou relata/antecipa um acontecimento? Duplicou valor que já está em campo? A frase ficaria falsa depois de mover, equipar, consumir ou reorganizar? Remover o trecho narrativo do pacote. Depois da gravação, conferir os campos afetados e os vínculos.
- Para um registro genuinamente ambíguo, pedir arbitragem do proprietário antes de remover. Não transformar notas pessoais autorizadas em pendências operacionais. Na revisão de 28/10/2026, Renato pediu manter contatos, Sol Élfico, poema e referência à Caixa de Provisões; essa exceção não permite recolocar controles narrativos nos equipamentos.
- A limpeza não altera permissão de escrita. Respeitar a autorização vigente da tarefa; uma restrição anterior de somente leitura não é revogada por um documento, mas pode ser substituída por instrução expressa posterior do proprietário.

Caso de verificação obrigatório: comprar mochila registra item, quantidade e destino, sem “vazia”; mover conteúdo muda vínculos, sem atualizar descrição; equipar anel muda espaço, sem “equipado agora”; consumir carga muda contador, sem “usou na cena”; copiar magia muda vínculo e páginas, sem relato de estudo na descrição.

## Recursos vinculados a objetos

Consultar `inventoryItem`, `requiresEquipped` e `availableByItem`. Usar contadores separados para poderes com frequências distintas, esferas de danos distintos e inscrições de pergaminho. Não consumir o objeto inteiro para gastar uma inscrição ou esfera. A presença do contador não significa que o poder já está ativo. Restrições contra criaturas de um plano e efeitos de terra continuam condicionais; não somar ao ataque ou resistência geral.

Figo e outros benefícios dependentes da posição ou das circunstâncias são conferidos na cena, sem rastreamento de distância nem bônus automaticamente incorporado à ficha. Aplicar o modificador no teste somente quando a condição ocorrer, sem somá-lo duas vezes. Não substituir as decisões da narração por controles na ficha.

Quando `balanceUnconfirmed:true`, o saldo é desconhecido, mesmo que o armazenamento interno apresente zero. Não tratar como gasto ou disponível nem recuperar automaticamente. `field_box_confirm {id,available:true|false}` somente após comprovação; o botão da ficha oferece o mesmo controle. A Caixa não comprova passagem de dia.

Usar `boots_round {id}` para cada rodada explicitamente ativada das Botas da Velocidade: uma operação debita a rodada e ativa o efeito. Encerrar o efeito ao terminar a utilização; o motor não avança tempo de cena. Usar `pearl_recall {id,reserve}` para recuperar a magia preparada e conjurada de terceiro círculo identificada pela reserva: custo da pérola e recuperação ocorrem juntos. Não empregar `resource_use` independente para esses dois itens.

Volumes externos são opcionais e não devem ser estimados sem base. Valores informados alimentam a conferência parcial dos recipientes; itens sem volume ou compartimento permanecem indeterminados. A aljava controla 60 objetos do tamanho de flecha, 18 de azagaia e 6 de arco, cada qual em seu compartimento. As flechas são identificadas automaticamente; outros objetos precisam de tamanho confirmado. `quiver_place {item,compartment}` aceita `flecha`, `azagaia` ou `arco` somente para objeto já na aljava. Tamanho não informado não conta como espaço comprovadamente livre.

O botão **Descanso completo**, quando disponível na ficha, confirma o descanso e o início de um novo período diário. Ele aplica a cura natural, recompõe as últimas magias identificáveis e repõe os usos diários elegíveis. Recursos de uso semanal, cargas sem reposição e magias armazenadas seguem suas próprias condições. A narração confirma a passagem do período.

Na fila, `resource_restore` continua recebendo `{id,cycle,conditionConfirmed:true}` para recursos com marco específico; reutilizar o mesmo marco é recusado. Contramágica usa `recoveryPeriod:stored_spell` e exige `storedSpell` além do marco do armazenamento real. Consumir esvazia essa informação.

A manutenção `sheet_review_20261028` é uma conciliação única da revisão auditada, com guarda por hash e idempotência. Não é um comando genérico para fichas futuras nem autorização para repetir XP, manual, cura ou concessões.



## Preparação de magias e recuperação em lote

Os comandos seguintes podem usar a fila quando estiverem anunciados em
`integration.actions`, ou o caminho Python compatível. Em ambos os casos,
conferir revisão, assinatura e ocorrência. São distintos dos comandos
`preparation_preset_*` antigos, que continuam disponíveis com sua semântica.

- `magic_restore_last {conditionConfirmed:true,reserves:[ID_ESPACO,...]}`
  recompõe as últimas magias usadas nos espaços identificáveis e mantém as
  demais. Sem `reserves`, recupera todas as identificáveis e recusa o conjunto
  se houver alguma preparação não identificada. `channels` é filtro opcional
  de IDs de canais existentes; não supor que o nome exibido é um ID.
- `magic_preset_save {name}` captura o último conjunto, inclusive as magias já
  usadas, ou atualiza com `{id,name}`. Também aceita `entries` explícitas,
  cada uma com `spell`, `channel`, `level`, `book` e `metamagics`.
  Salvar não recupera recursos. Identificar um grimório omitido antes de usar
  uma entrada que o exige; não inventar vínculos.
- `magic_preset_apply {id}` aplica o modelo sem recuperar espaços gastos.
  `{id,recoverSpent:true,conditionConfirmed:true}` confirma uma nova
  preparação: recupera os espaços usados dos níveis do conjunto, mantém
  preparações idênticas e substitui as demais nesses níveis. É uma única
  alteração atômica sujeita a escolas, espaços e demais regras.
- `magic_prepare_edit` recebe `discard` (IDs de preparações), `entries`
  (objetos com `spell`, `reserve` e, quando necessário, `book` e
  `metamagics`), e `recover` (IDs de espaços). Se `recover` não estiver
  vazio, exige `conditionConfirmed:true`. O comando valida o conjunto inteiro.
- `quick_resources_restore_all` recebe `ids` dos recursos selecionados na
  tabela de uso frequente, `conditionConfirmed:true` e, quando necessário,
  `cycles` com marcos reais `day`, `week` ou `stored_spell`. Contramágica
  requer também `storedSpells:{ID_DO_RECURSO:"MAGIA"}`. O motor recusa
  marcos inválidos, consumíveis e recursos inelegíveis; não repõe cargas de
  objetos ou recursos de magia por esse botão. Não afirmar que ocorreu descanso
  ou armazenamento sem a ocorrência na campanha.
- `magic_class_settings` reúne o NC e a progressão por classe. A opção
  `syncExisting:false` registra o perfil sem criar espaços; divergências
  permanecem visíveis e exigem avaliação antes de ajustar saldos. Para avanço
  de nível com perfis automáticos habilitados, usar `magic_advance` com os
  mesmos parâmetros de `advance`: o motor aplica as diferenças de espaços.
  Talentos de magia podem ter efeitos numéricos estruturados para NC, CD e
  resistência; outros efeitos de metamagia exibidos exigem interpretação e
  aplicação compatíveis com sua regra. Não presumir automatização universal.
## Operação na coleção geral da conta

Na coleção geral, use o App declarado e o vínculo exato da ficha na entrada operacional. Na revisão 65 ou compatível, `ler_ficha_2` e `gravar_ficha_2` podem omitir `acesso` para uma ficha existente da campanha quando a conta proprietária autenticada tem autorização vigente de Mestre. Informe `campaign_id` e o ID técnico e confira ambos no retorno, com a instalação do vínculo. Para atualizar a ficha, preserve motor, revisão esperada, identificador de operação e releitura. O painel da coleção permite autorizar ou revogar no mesmo escopo. Operações de constituição e delegações legadas conservam seus requisitos.

Abra com `ler_ficha_2` e confira instalação, campanha, personagem, ficha e revisão. Para criar, use `salvar_criacao` e resolva as pendências reais. Escolha o motor da versão adotada, siga `OPERACAO-PELO-CHAT.md` da Ficha 2.0 e grave o novo checkpoint com `gravar_ficha_2` na revisão lida e com ID de operação estável. Releia o resultado antes de registrar XP, bens ou outros efeitos no Histórico. Preserve a integração particular nas campanhas que a adotaram.
