# Conciliação da identidade da Ficha 2.0

05/12/2026. Campanha O Trono das Cinco Chamas. O UUID documental verificado na entrada operacional é `1f5b0631-cee3-42a1-aa4a-b7fb67453163`. O UUID de origem do cadastro é `d48fe75b-e339-423b-b8bf-7523469316b7`, conforme o [registro da etapa PES-II-F](../../preparacao/producao/unidades/PES-II-F/REGISTRO.md).

## 1. Implementação e publicação

- Instalação `appgprj_6b12f3b1c5b081919b2becf8804d763f`, revisão **59**, publicação **5** e contrato **1**. Publicação confirmada na instalação original pelo identificador `appgdep_6b13d76c07448191b0bca9f6c1a62d1e` e pela ferramenta de identificação da coleção.
- Código versionado no repositório-fonte da coleção em `5a5ed4bc4921eabd1fc96bd4daf2874fce9b2e34`. Procedimento em `documentacao/CONCILIACAO-IDENTIDADE-COLECAO.md` desse corte. A [base da coleção](https://github.com/renatoemydio/Gerador-de-Campanha/blob/9ffe94915d8c5252520162a6aa84ed189b7ffe8a/integracoes/ficha-2.0/BASE-COLECAO.json) e o [guia de integração](https://github.com/renatoemydio/Gerador-de-Campanha/blob/9ffe94915d8c5252520162a6aa84ed189b7ffe8a/documentacao/Integracao-Ficha-2.0.md#conciliar-o-uuid-de-uma-campanha-existente) foram atualizados no Gerador.
- O cadastro recebe um UUID público, condicionado à titularidade, ao Projeto, à disponibilidade do destino e à revisão. A chave usada pelas fichas, pelos rascunhos, pelos Extras, pelas concessões de acesso, pelo histórico e pelas mídias é preservada. A gravação do UUID público e do recibo ocorre na mesma instrução de banco.

## 2. Evidência de teste

Os ensaios com dados sintéticos passaram. Foram conferidos o isolamento por conta e por campanha, a recusa de destino ocupado e de prévia obsoleta, a recusa em caso de mudança de revisão durante a aplicação, a reexecução concorrente, a igualdade do checkpoint e dos identificadores da ficha, a continuidade dos acessos e das imagens e a reversão condicionada. O ensaio executa o serviço real da coleção sobre dados isolados. A prova de preservação em produção depende de um recibo emitido após a aplicação na campanha.

## 3. Estado da aplicação

**Aguardando conferência autenticada do cadastro real.** Nesta execução, ainda não foi feita a aplicação ao cadastro existente. A versão publicada disponibiliza a [página de manutenção](https://gerador-de-fichas-2.renatoemydio.chatgpt.site/manutencao-identidade.html), restrita ao proprietário e ao cadastro autorizado. A nova operação não está exposta no conector da conversa. A abertura da instalação no navegador exigiu autenticação da conta.

Depois da prévia real, a aplicação exige o Projeto exato, o destino livre e a identificação inequívoca de Aelar. O recibo deve comprovar a permanência do UUID técnico, do identificador de personagem, da revisão e do SHA-256 do checkpoint, além das dependências e mídias. A leitura e o vínculo documental oficial continuam sob PES-II-F-R01 após a confirmação da identidade comum.

A entrada operacional e o perfil da campanha foram preservados.
