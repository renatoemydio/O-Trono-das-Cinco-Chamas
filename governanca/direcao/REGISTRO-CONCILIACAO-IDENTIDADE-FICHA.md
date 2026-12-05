# Conciliação da identidade da Ficha 2.0

05/12/2026. Campanha O Trono das Cinco Chamas. O UUID documental verificado na entrada operacional é `1f5b0631-cee3-42a1-aa4a-b7fb67453163`. O UUID de origem do cadastro é `d48fe75b-e339-423b-b8bf-7523469316b7`, conforme o [registro da etapa PES-II-F](../../preparacao/producao/unidades/PES-II-F/REGISTRO.md).

## 1. Implementação e publicação

- Instalação `appgprj_6b12f3b1c5b081919b2becf8804d763f`, revisão **59**, publicação **5** e contrato **1**. Publicação confirmada na instalação original pelo identificador `appgdep_6b13d76c07448191b0bca9f6c1a62d1e` e pela ferramenta de identificação da coleção.
- Código versionado no repositório-fonte da coleção em `5a5ed4bc4921eabd1fc96bd4daf2874fce9b2e34`. Procedimento em `documentacao/CONCILIACAO-IDENTIDADE-COLECAO.md` desse corte. A [base da coleção](https://github.com/renatoemydio/Gerador-de-Campanha/blob/9ffe94915d8c5252520162a6aa84ed189b7ffe8a/integracoes/ficha-2.0/BASE-COLECAO.json) e o [guia de integração](https://github.com/renatoemydio/Gerador-de-Campanha/blob/9ffe94915d8c5252520162a6aa84ed189b7ffe8a/documentacao/Integracao-Ficha-2.0.md#conciliar-o-uuid-de-uma-campanha-existente) foram atualizados no Gerador.
- O cadastro recebe um UUID público, condicionado à titularidade, ao Projeto, à disponibilidade do destino e à revisão. A chave usada pelas fichas, pelos rascunhos, pelos Extras, pelas concessões de acesso, pelo histórico e pelas mídias é preservada. A gravação do UUID público e do recibo ocorre na mesma instrução de banco.

## 2. Evidência de teste

Os ensaios com dados sintéticos passaram. Foram conferidos o isolamento por conta e por campanha, a recusa de destino ocupado e de prévia obsoleta, a recusa em caso de mudança de revisão durante a aplicação, a reexecução concorrente, a igualdade do checkpoint e dos identificadores da ficha, a continuidade dos acessos e das imagens e a reversão condicionada. O ensaio executa o serviço real da coleção sobre dados isolados. A seção seguinte registra a conferência separada da campanha real.

## 3. Aplicação e verificação em produção

**Conciliação aplicada e confirmada em leitura independente.** O Gerador resolveu o cadastro original para o mesmo UUID da entrada operacional do GitHub. A alteração ocorreu em 05/12/2026 às 06:55:39 (horário de Brasília). Recibo `5c656d4c-079b-4c8c-81c3-d976d5d69582`.

| Item | Antes | Depois |
| --- | --- | --- |
| UUID público da campanha | `d48fe75b-e339-423b-b8bf-7523469316b7` | `1f5b0631-cee3-42a1-aa4a-b7fb67453163` |
| Cadastro | rascunho, revisão 2 | rascunho, revisão 3 |
| Projeto de IA | URL conferida | Mesma URL |
| Ficha original | Aelar Valethor | Aelar Valethor |
| UUID técnico da ficha | `3ad564a8-ebff-41eb-8cb2-a8e7c1d6f70a` | `3ad564a8-ebff-41eb-8cb2-a8e7c1d6f70a` |
| Identificador do personagem | `3ad564a8-ebff-41eb-8cb2-a8e7c1d6f70a` | `3ad564a8-ebff-41eb-8cb2-a8e7c1d6f70a` |
| Revisão da ficha | 2 | 2 |
| SHA-256 do checkpoint comprimido | `87b9bd39e979ce731303c178f6f9dc9b1595fbcfdb14f71d2fc7d8b050f9a7dd` | Igual |
| SHA-256 da ficha persistida | `b9aa8056352e05bb7b846a5ed1ebc2f259837c5eb8670ad1dbd4b522affea34c` | Igual |
| Fichas, rascunhos e Extras | 1, 0 e 0 | Iguais |
| Acessos, transferências, cópias e exclusões | 1, 1, 0 e 0 | Iguais |
| Objetos de mídia | 0 | 0 |

A prévia autenticada confirmou o destino livre, o Projeto exato e a única ficha ativa de jogador antes da gravação. A leitura independente retomou o mesmo recibo e confirmou a igualdade integral do checkpoint, da linha persistida e do conjunto de referências. O UUID anterior serve de chave interna do cadastro original. A ficha já existente foi mantida no mesmo registro.

O UUID documental permanece `1f5b0631-cee3-42a1-aa4a-b7fb67453163` na entrada operacional e no perfil do GitHub. A prova acima atende à condição de conciliação para que PES-II-F-R01 retome a leitura de escopo e o vínculo documental pelo `config-update` oficial.
