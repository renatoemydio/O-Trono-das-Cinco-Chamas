# Registro de execução — 01B.07

Data: 04/12/2026 (America/Sao_Paulo). Estado: **ato competente publicado e confirmado; operação oficial de adoção bloqueada tecnicamente em Chat; lote ainda não concluído**.

## 1. Condição de ingresso e ato humano

01B.06 foi publicada e confirmada conforme [LOTE-01B-06.md](LOTE-01B-06.md) e checkpoint `fe8ff5ffa1e9cdc31c5b0434d85e7e8963cae2be`. A fotografia dos 66 instrumentos está completa. Não repetir a consolidação.

- Autoridade: jogador humano único e árbitro da campanha solo, conforme Fundação §3, Constituição art. 3.4 e competência de adoção de modelo de preparação (art. 8.4 e arts. 23.1–23.5). Foram consultadas a Fundação, a Constituição, seu Título I, dispositivos pertinentes dos Títulos II e V, a arquitetura integrada V2.2, as Cartas históricas de Arquitetura e Implementação para identificação de seu estado, o método V7.2 e o contrato operacional V2, especialmente seções 2 e 3. Não se atribuiu adoção de todos os instrumentos históricos, reforma, migração ou homologação pela decisão limitada ao método.
- Decisão efetivamente recebida do usuário: [transcrição e contexto de autoridade](../atos/decisao-adocao-metodo-2026-12-04.md), blob `b7aab4c27c896fc4e0c82f258bf57f28213f5951`. A citação literal é “Na qualidade de jogador e árbitro da campanha, autorizo expressamente a adoção da Inteligência Dramática V7.2 como método de preparação e continuidade desta campanha.” Não há nova decisão humana a solicitar para o mesmo escopo.
- [Ato estruturado de primeira adoção](../atos/adocao-01.json), tipo `rpg.method_adoption`, UUID `1f5b0631-cee3-42a1-aa4a-b7fb67453163`, autoridade, referência recuperável à autorização, data, escopo, instrumento V7.2 e `supersedes: null`, blob `987bed1db700f1821bc655666f97c1c4cb1a10fd`. Fonte: `instrumentos/documentacao/Metodo-Inteligencia-Dramatica-V7.2.md` na revisão da campanha `fe8ff5ffa1e9cdc31c5b0434d85e7e8963cae2be`, blob `8d5e3fc8b25ecade2b712387f434f57e78519079`, SHA-256 `272973195692d1420d380670affb3760f8c0fafe650cb2eb1bf7191a1bac2c4a`. Procedência: Gerador 5.6.0, `9553cca49a09e5777e18cf09861cc63b59f3e1f2`. O commit do ato é [5489e8684c2835e1e13cb4cd47fd5c268dbc7098](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/5489e8684c2835e1e13cb4cd47fd5c268dbc7098), cujo pai direto é a revisão da fonte; ato, declaração e fonte foram relidos. Publicação não forçada com revisão-base esperada; 178 blobs anteriores preservados integralmente, duas adições, nenhuma alteração ou exclusão. A pasta própria `governanca/atos/` foi criada conforme o contrato.

## 2. Impedimento técnico delimitado

A seção 3 exige operação isolada `method-adopt` por `ferramentas/operar-documentos.py` em checkout Git limpo, íntegro, no HEAD esperado, com objetos históricos que demonstrem a fonte e o ato. O conector GitHub recupera e publica documentos e objetos via API, mas não oferece execução de Python em um checkout nem transferência direta de um clone com seu histórico para o ambiente local de Chat. A tentativa real de `git ls-remote https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas.git refs/heads/main` falhou: `Could not resolve host: github.com`. A alternativa de obter um arquivo compactado por download de URL não se concretizou no ambiente; ademais, um arquivo de fotografia da árvore não é clone com os objetos históricos exigidos. Não se fabricou checkout, histórico ou recibo; não se editou manualmente a entrada nem o bloco de adoção, nem se substituiu o preparador por emulação. Área temporária local do projeto `/mnt/data/O Trono das Cinco Chamas/_Temporários` criada para a tentativa e eliminada, sem arquivos descartáveis remanescentes. Nenhuma alteração em Drive, Gerador ou ficha.

Releitura no corte do ato: a entrada e o bloco JSON do manifesto de adoção correspondem exatamente, com `adoption: pendente-de-ato-competente`, versão, fonte, revisão, hash e ato ainda nulos nos registros operacionais (estado do dado, não negação da autorização já publicada). Não há pacote, recibo ou confirmação `adopted` do leitor oficial. A leitura por conector constatou coerência no estado anterior à operação; não se declarou resultado do programa.

## 3. Ponto preciso de retomada — exclusivamente a operação oficial

Recuperar a ponta atual de main, ler este registro, o [ato](../atos/adocao-01.json) e sua autorização, a seção 3 do contrato e o [comando oficial](PROMPT-01B-06-07.md). Usar um ambiente que permita clonar legitimamente a campanha (Work somente para este recorte se necessário). Não refazer 01B.06, não criar novo ato, não solicitar novamente a decisão humana já expressa, não avançar para 01C.

No corte `5489e8684c2835e1e13cb4cd47fd5c268dbc7098`, os valores conferidos dos registros são:

| Arquivo | SHA-256 | Blob Git |
|---|---|---|
| `configuracao/entrada-operacional.json` | `913f2c1c32503d8965cba1591b0a1e65311f72e634706f83b086941d5b1b9909` | `a5a2f71779f71a2ec5fdb286fc32d4fcd7f0c9f9` |
| `governanca/MANIFESTO-ADOTADOS.md` | `d66ab9d8cb128e54249b69e0f1ed47edb3c1b0dab8fac2aa4a0ccaa35b0ef8af` | `c3133425321bc1bd68dd92097965bd7ac521315c` |

Calcular novamente os hashes a partir dos bytes do checkout limpo no HEAD real (o presente checkpoint altera o HEAD, não os registros operacionais). Preparar pedido JSON UTF-8, com uma única ação, fora do checkout, em área temporária própria do projeto; usar `expected_commit` efetivo, nunca o marcador abaixo literalmente. A causa está reservada como identificação da operação a executar; não é recibo ou efeito aplicado:

```json
{
  "campaign_id": "1f5b0631-cee3-42a1-aa4a-b7fb67453163",
  "cause": "01B.07-adocao-inteligencia-dramatica-v7.2",
  "author": "Mestre IA — operador documental autorizado pelo árbitro da campanha",
  "authorization": "Ato competente governanca/atos/adocao-01.json@5489e8684c2835e1e13cb4cd47fd5c268dbc7098; decisão humana em governanca/atos/decisao-adocao-metodo-2026-12-04.md, publicada no mesmo commit.",
  "expected_commit": "<HEAD real e limpo de main na retomada>",
  "actions": [
    {
      "kind": "method-adopt",
      "expected_sha256": "913f2c1c32503d8965cba1591b0a1e65311f72e634706f83b086941d5b1b9909",
      "expected_manifest_sha256": "d66ab9d8cb128e54249b69e0f1ed47edb3c1b0dab8fac2aa4a0ccaa35b0ef8af",
      "act": {
        "path": "governanca/atos/adocao-01.json",
        "revision": "5489e8684c2835e1e13cb4cd47fd5c268dbc7098"
      }
    }
  ]
}
```

Executar `python3 ferramentas/operar-documentos.py --repo <clone> --pedido <pedido.json> --saida <diretório-novo-fora-do-clone>`; conferir pacote, entrada, manifesto, recibo e pré-condições; publicar conjuntamente em main com revisão-base esperada, sem force; reler os três produtos no commit publicado e executar `python3 ferramentas/adocao_metodo.py --repo <clone-atualizado> --commit <commit-publicado>` para confirmar `adopted` e a fonte íntegra. Registrar commit, recibo e confirmação em LOTE-01B-07.md e RETOMADA.md, limpar temporários descartáveis e fechar 01B somente após isso. Se a ponta mudar, recuperar o novo corte e conciliar, preservando o ato real. Não criar outra adoção por iniciativa própria.

## 4. Limites

Não houve pesquisa narrativa, preparação ficcional, vínculo ou recriação da ficha, configuração visual particular, sessão, instalação de plugin ou avanço de etapa. Não se consultou outra campanha. 01B.06 concluída; 01B.07 parcialmente executada até o ato publicado; 01B global permanece aberta. Retornar à central de direção para encaminhar somente o recorte bloqueado da operação oficial, sem nova autorização material do jogador.

## 5. Complemento de execução em Work — 01B.07 concluída

Em 04/12/2026 (America/Sao_Paulo), a retomada autorizada por [PROMPT-01B-07-RETOMADA.md](PROMPT-01B-07-RETOMADA.md) concluiu a adoção operacional da Inteligência Dramática V7.2 para a preparação e a continuidade da campanha `1f5b0631-cee3-42a1-aa4a-b7fb67453163`. Os itens 1 a 4 registram o estado anterior a esta execução.

- Recuperei um clone Git com histórico completo da `main`, em checkout limpo na base [2756fe89a643be024df3461666ff15daaca6c3e2](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/2756fe89a643be024df3461666ff15daaca6c3e2). A verificação de integridade do Git passou. A revisão da fonte, `fe8ff5ffa1e9cdc31c5b0434d85e7e8963cae2be`, é o pai do [commit do ato e da decisão humana](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/5489e8684c2835e1e13cb4cd47fd5c268dbc7098), que é antecessor da base usada. O preparador, o leitor e seus módulos importados correspondem aos blobs do Gerador 5.6.0 em `9553cca49a09e5777e18cf09861cc63b59f3e1f2`.
- No corte-base, o leitor oficial retornou `pending`, e o histórico alcançável não continha o recibo da causa. Reaproveitei o pedido da seção 3 com o HEAD efetivo e recalculei os dois SHA-256, que coincidiram com a tabela do checkpoint. O preparador oficial `ferramentas/operar-documentos.py` retornou `prepared` e gerou os três produtos abaixo para a causa `01B.07-adocao-inteligencia-dramatica-v7.2`. O SHA-256 semântico do pedido registrado no recibo é `67b25a0b1465ecfb05c0f353ec62a07c0dc6b302bf674ada9fe53b7e06729671`.
- Publiquei os três produtos em um único commit [c97a4d26453918db61b2921f2276cfb701a4982c](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/c97a4d26453918db61b2921f2276cfb701a4982c), árvore `1657f904973f5a72379ed8c22f7aaa1181577c13`, por atualização não forçada da `main` com a base esperada. Os três arquivos foram relidos byte a byte no commit publicado. Na entrada operacional, a mudança de conteúdo se restringiu ao campo `method`. No manifesto, ela se restringiu ao bloco estruturado de adoção.
- Após atualizar o clone a partir da `main`, executei `python3 ferramentas/adocao_metodo.py --repo <checkout> --commit c97a4d26453918db61b2921f2276cfb701a4982c`. O leitor retornou código 0 e estado `adopted`, versão `7.2`, com o ato na revisão `5489e8684c2835e1e13cb4cd47fd5c268dbc7098` e a fonte íntegra em `fe8ff5ffa1e9cdc31c5b0434d85e7e8963cae2be`, SHA-256 `272973195692d1420d380670affb3760f8c0fafe650cb2eb1bf7191a1bac2c4a`.

| Produto publicado | Blob Git | SHA-256 | Bytes |
| --- | --- | --- | ---: |
| [`configuracao/entrada-operacional.json`](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/blob/c97a4d26453918db61b2921f2276cfb701a4982c/configuracao/entrada-operacional.json) | `21a2f816f11a4a167c8ba91f7e55551ffd50eb74` | `83e992c697b50f5fa3da4df34a2ca0d794d03031da8cc196664675a21d1ff8c4` | 2811 |
| [`governanca/MANIFESTO-ADOTADOS.md`](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/blob/c97a4d26453918db61b2921f2276cfb701a4982c/governanca/MANIFESTO-ADOTADOS.md) | `e333cdbca15988845f9f441b4df64378032af624` | `21e072bdb2ff59ed05766212707c093a5da9fe9d73721c250989919dae4b5a3d` | 3111 |
| [`controle/operacoes/recibos/c6bcf4fc5c023a6ad783b2cc2d94c074d97db43908e30d99d5f70eff1b64cf61.json`](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/blob/c97a4d26453918db61b2921f2276cfb701a4982c/controle/operacoes/recibos/c6bcf4fc5c023a6ad783b2cc2d94c074d97db43908e30d99d5f70eff1b64cf61.json) | `6c598e37a041ec58e7ae5861584545edc20e464c` | `9af8cf38cbfc41ed7c02a25ae30cebfdfdef65f295215bb011815e30be23bf12` | 1140 |

**01B.07 e Etapa 01B concluídas.** A constituição e a homologação geral da campanha seguem pendentes. A direção retoma o fluxo em Chat. A Etapa 01C aguarda comando próprio.
