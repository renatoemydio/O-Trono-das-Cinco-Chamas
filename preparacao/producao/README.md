# Coordenação da produção paralela — 01D

Campanha O Trono das Cinco Chamas, UUID 1f5b0631-cee3-42a1-aa4a-b7fb67453163. Gerador 5.6.0, fonte 9553cca49a09e5777e18cf09861cc63b59f3e1f2, Inteligência Dramática V7.2 adotada. [Mandato](../../governanca/direcao/MANDATO-E-DELIBERACOES.md), [plano](../../governanca/direcao/PLANO-DE-EXECUCAO.md), [contratos](../../instrumentos/documentacao/Contratos-Operacionais-Gerador-V2.md), [arquitetura](../../instrumentos/documentacao/Arquitetura-Integrada-Gerador-V2.2.md), [fluxo P1–P5](../../instrumentos/documentacao/Fluxo-Preparacao-e-Recuperacao-V7.2.md).

## 1. Instrumentos e proprietários

- [FILA-CICLO-II.json](FILA-CICLO-II.json): fonte única para distribuição de trabalho de pesquisa neste ciclo, não fonte de fatos ficcionais, saldos ou emissão de IDs. IDs PES-II-A a PES-II-J são chaves de coordenação, não códigos canônicos. Novos sublotes podem receber sufixos de trabalho, ex. PES-II-A.01, definidos somente pela direção. Não emitir identidades do jogo.
- Cada unidade possui escopo, produto, fonte/revisão, dependências, proprietário, caminho exclusivo, estado, reserva, checkpoint, critério de entrega e próxima ação. Caminhos planejados são prefixos exclusivos; não são arquivos já produzidos. Criar diretórios apenas quando o trabalho for liberado.
- [Modelo de registro individual](MODELO-REGISTRO.md) em cada unidade quando reservada, e produtos no mesmo prefixo. A fila aponta o checkpoint e o integrador recupera os arquivos. Não exigir relatório extenso do jogador.
- Livro, Atlas, Aventuras, Núcleos, Preparação e Histórico conservam proprietários da arquitetura V2.2; Controle mantém os cinco bancos (numeração, IDs, operações/efeitos, vínculos/referências, pendências/conciliação), não uma sexta base. Ficha tem autoridade de estado mecânico e Atlas de identidade/representação visual. Pesquisa de J não cria fila artística concorrente. Produtos de pesquisa são evidências e propostas até integração. Nenhum produto se torna fato por estar escrito.
- [HORIZONTE](../HORIZONTE.md) e [MODELO-CICLO](../MODELO-CICLO.md) permanecem responsáveis pela prontidão e checkpoints do método, não alterados por fila administrativa.

## 2. Liberação, reserva e estados

Apenas a central de direção ou seu integrador único ativo pode alterar a fila. Antes da primeira liberação, 01E deve estar fechada; nenhum lote começa por esta constituição. Quando houver autorização, o integrador recupera a ponta real, verifica a fila e as dependências, delimita sublote e fontes, registra proprietário (identificador recuperável da conversa ou rótulo único designado pela direção), base de trabalho, caminho exclusivo, identificador de reserva exclusivo (ID de unidade + número de tentativa ou outro identificador inequívoco), estado reservado, checkpoint inicial e condição de entrega. Publica com pai igual à ponta e expected_sha, sem força, relê a fila e só então emite prompt com ID e reserva. Uma atualização concorrente que mudou a ponta exige releitura; não assumir que tentativa de escrita incerta foi aplicada. Uma única reserva ativa por unidade, um único produtor por reserva; não aceitar “próxima unidade” sem ID. Se dividir unidade, reservar subunidades mutuamente exclusivas em caminhos filhos e delimitar a integração da unidade-mãe, não manter produtores sobrepostos.

Estados:
- nao-liberada: bloqueio de etapa, nenhuma reserva.
- pendente: direção liberou escopo, aguardando reserva/dependência.
- reservado: um proprietário e uma base confirmados, sem alegar produção.
- em-producao: registro real de início no caminho exclusivo; integrador reconcilia estado da fila com esse registro.
- entregue: produto relido no commit, registro individual com critério e lacunas; não significa integrado.
- bloqueado: dependência específica, parte independente preservada e próximo passo indicado; integrador pode manter reserva ou revogá-la mediante registro.
- integrado: conferência semântica e publicação efetiva no proprietário competente, referência de commit e fechamento da fila. Uma entrega parcial conserva ponto de retomada e não é marcada integrada por conveniência.

O produtor não grava fila central; comunica o mínimo (ID, estado, commit e registro). A direção atualiza estado da fila a partir da releitura. O registro individual é a fonte de progresso do produtor; divergência com a fila exige conciliação, não duplicidade de trabalho. Não reatribuir sem revogar expressamente a reserva anterior, conferir suas entregas e registrar nova tentativa. A conversa que perdeu reserva para imediatamente; não retomar por tempo civil.

## 3. Isolamento e publicação em Chat

Escolha técnica: caminhos exclusivos em main, sem criar ramos ou serviços agora. A integração em áreas próprias é sequencial; conversas podem produzir em paralelo, mas as publicações devem respeitar o HEAD real. Cada produtor escreve somente abaixo do prefixo autorizado (inclusive seu REGISTRO.md e entregas), nunca Livro, Atlas canônico, Aventuras canônicas, Núcleos, Histórico, controles, índices, numeração, entrada, perfil, fila ou registros de direção. Não usar pastas da raiz, outras campanhas, nem livros completos no GitHub. Para propor uma entidade/fato comum, citar origem e dependência, sem emitir ID, duplicar registro ou consolidar. O integrador possui autorização própria para cada alteração canônica, usa programa oficial quando exigido e centraliza IDs.

Antes de cada gravação: ler a ponta atual, verificar identidade, a reserva ativa e todos os arquivos-base necessários, comparar com a base inicial e as mudanças posteriores. Se mudou material relevante, reconciliar ou interromper apenas a parte afetada. Construir árvore sobre a árvore do HEAD atual somente com os caminhos autorizados; confirmar que nenhum caminho fora do prefixo foi alterado; preparar commit com pai HEAD; conferir ponta; atualizar main com expected_sha, force=false. Se a ponta avançou, não reaplicar cegamente: reler reserva e arquivos, reconstruir sobre a nova árvore, resolver conflitos ou marcar bloqueio. Reler produtos por commit e ponta; guardar commit e links no retorno. Um checkpoint que ainda não existe não recebe SHA fictício. A mesma causa/reserva não deve ser repetida sem conciliação.

Operações protegidas não são substituíveis por escrita direta. Quando forem necessárias emissão de IDs, config-update, bancos, efeitos ou documento sujeito a pacote oficial, usar operar-documentos.py e demais instrumentos com seus hashes, checkout e recibos. Se Chat não fornecer clone íntegro ou acesso, delimitar a pendência e preservar entrega independente; Work só nesse recorte, com autorização aplicável. Não presumir atomicidade entre GitHub, Drive, ficha e conversa.

## 4. Integração sequencial

O integrador recupera main atual, fila, reserva, registro, produtos, fontes e revisões. Examina proveniência, cobertura, escopo, qualidade, conflitos factuais e semânticos (edição, data, identidade, topônimos, agentes, causalidade, regras, escala e sigilo); compara unidades dependentes. Distingue fonte, proposta, hipótese e decisão competente. Reutiliza o proprietário canônico e evita versões concorrentes; resolve/encaminha divergências, centraliza emissão de IDs pelos contratos e grava apenas o autorizado. Não fazer merge cego ou force. Integração e fechamento da fila são publicados e relidos; se um ato exigir pacote próprio, concluir e confirmar esse pacote antes de fechar o item. Preservar versões anteriores. Em caso de pendência, conter só dependência real e registrar estado/retomada. Integração P1 é pré-condição para concepção dependente P2/P3, não execução automática.

## 5. Viabilidade e limites

A constituição usa o mesmo conector GitHub que publica e recupera por revisão. 01C demonstrou criação de árvore sobre base, commit com pai, atualização não forçada com expected_sha e leitura por commit de oito arquivos. A constituição 01D usa as mesmas operações reais para os caminhos de coordenação, sem ramificações artificiais ou testes separados. Isolamento é regra operacional de prefixos e conferência, não bloqueio de ACL por caminho; não há scheduler, worker, execução em segundo plano ou reserva automática. O integrador único mantém exclusividade. O procedimento de reserva real será usado após liberação, não ensaiado com reservas fictícias. Dependências 01C não impedem constituir esta fila; F permanece dependente de acesso/vínculo, H/J dependem de fontes pertinentes, todas aguardam 01E.

A direção emite [prompt de produtor](PROMPT-PRODUTOR.md) e [prompt de integração](PROMPT-INTEGRACAO.md) somente com unidade específica e dados reais. Este documento não libera trabalho, não cria frentes ficcionais nem inicia pesquisa.

## Ciclo IV — extensão da coordenação (05/12/2026)

A fila administrativa vigente da produção P4 é [FILA-CICLO-IV.json](FILA-CICLO-IV.json), adotada por [LOTE-08-FECHAMENTO](../../governanca/direcao/LOTE-08-FECHAMENTO.md). FILA-CICLO-II.json preserva histórico P1 e situação da integração; não distribuir trabalho P4 nela. Aplicam-se os mesmos estados, exclusividade, pai/revisão esperada, checkpoints e integração única. Dependências são de entrega semântica; antecipação independente só por autorização expressa e sem remover gate de aceite/integração. A fila propõe escopos, não identidades do jogo. Nenhum produtor escreve os proprietários canônicos. Novos sublotes exclusivamente por direção e prefixos não sobrepostos.

## Recortes propositivos IV-17 — 06/12/2026

[LOTE-IV-07-RECEBIMENTO](../../governanca/direcao/LOTE-IV-07-RECEBIMENTO.md) autoriza preparação paralela de integração, não escrita canônica concorrente. A fila de 50 unidades conserva seus estados; `integration.reconciliation_reservations` registra os dez recortes exclusivos de conciliação (fora da contagem), [coordenação](integracoes/IV-17/README.md). `integration.active_owner` permanece central de direção. Só integrador único posterior publica proprietários com recibo e altera estados, após conciliar deltas e prova global. IV-18 reservada inicialmente só para referências/briefs, sem geração/adoção. Nenhuma preparação homologada ou jogo.


## Integração material sob condução adaptativa — IV-12

[Autorização IV-12](../../governanca/direcao/LOTE-IV-12-AUTORIZACAO.md) e [deliberação adaptativa](../../governanca/direcao/DELIBERACAO-CONDUCAO-ADAPTATIVA-2026-12-06.md) prevalecem sobre prova global matemática das instruções históricas. Todas reservas IV-17/18/IV-CAP encerradas por devolução. [IV-INT-R05](integracoes/IV-INT-R05/REGISTRO.md) é único integrador autorizado para conciliação e publicação nos proprietários conforme contrato V2, sem repetir cálculo/itinerário, com retenções reais localizadas. Sem mídia definitiva, 19–21, homologação ou jogo.
