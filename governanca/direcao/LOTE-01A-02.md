# Registro de execução — 01A, lote 02

Data: 04/12/2026 (America/Sao_Paulo).
Estado: **lote 02 concluído e publicado; Etapa 01A estruturalmente concluída**. A direção deve conferir o fechamento e emitir a ordem própria de 01B. Nenhuma adoção formal, vinculação de serviço, preparação narrativa ou sessão foi iniciada.

## Autoridade e corte

- Ordem: [PROMPT-01A-02.md](PROMPT-01A-02.md). Recuperados o mandato, o plano, a retomada, o prompt geral 01A e o registro do [lote 01](LOTE-01A-01.md); os 32 modelos anteriores estavam presentes e seus identificadores correspondiam à entrega.
- Base real: [7923afe437fbbfb005e25eeb99db49fe6200d8c1](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/7923afe437fbbfb005e25eeb99db49fe6200d8c1); árvore d8739fab28cecc44101be2242b95d452684b28dd. Ausentes entrada operacional, registro canônico e bloco de adoção; nenhum dado existente foi reinicializado.
- Fonte oficial: Gerador 5.6.0, [9553cca49a09e5777e18cf09861cc63b59f3e1f2](https://github.com/renatoemydio/Gerador-de-Campanha/commit/9553cca49a09e5777e18cf09861cc63b59f3e1f2). Lidos o inicializador, as dependências pertinentes, o validador, o procedimento relevante do criador de esqueleto e o [contrato operacional V2](https://github.com/renatoemydio/Gerador-de-Campanha/blob/9553cca49a09e5777e18cf09861cc63b59f3e1f2/documentacao/Contratos-Operacionais-Gerador-V2.md).
- Entrega estrutural publicada: [9178a78ccd0bbc05ef224e0a27abbec2f794d882](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/9178a78ccd0bbc05ef224e0a27abbec2f794d882); árvore 2647c52addff379a84d142a55254f51bb52d5dec. Atualização de main não forçada, com SHA-base esperado e releitura da referência. Alterações: 44 adições, três modificações previstas, nenhuma exclusão. Todos os 47 blobs da árvore correspondem aos produtos locais; os demais blobs da base foram preservados.

## Método efetivamente executado

O acesso Git direto ao Gerador falhou por DNS, novamente. O conector GitHub recuperou a fonte UTF-8. Em Chat, na área temporária própria `/mnt/data/O-Trono-das-Cinco-Chamas/_Temporários/01A-02/`, foram recuperados integralmente e conferidos pelo identificador Git os arquivos oficiais abaixo, sem alterações:

| Arquivo da fonte | Blob |
| --- | --- |
| modelos/campanha-v2/ferramentas/inicializar_controle.py | 7909aed8a965d4b91fd8fb744b92899b31113eef |
| modelos/campanha-v2/ferramentas/registro_ids.py | 88c0526ed7fb58a7f37e0959985c19d20980a3e1 |
| modelos/campanha-v2/ferramentas/indices_particionados.py | 5ce85f6a81d33a9c6d93a95410201f9a55077148 |
| modelos/campanha-v2/ferramentas/adocao_metodo.py | 61e94faff11e4f7e1f4a07e36c7d7ce1e6741d8b |
| modelos/campanha-v2/ferramentas/validar-registro-ids.py | 56110e7f674f062f8cab9ac0418e7d6b774e9964 |

De operar_registro.py foi recuperado para uso temporário apenas o prefixo original até antes de receipt_files (2523 caracteres; conferência de comprimento e FNV-1a de caracteres fdb24a6e). Esse recorte contém as definições importadas por adocao_metodo; os caminhos de preparação documental e prova de ato não foram executados. Não se instalou esse módulo parcial na campanha. A execução real do inicializador Python original utilizou o UUID v4 provisório 1f5b0631-cee3-42a1-aa4a-b7fb67453163 e os arquivos de configuração e manifesto existentes, cujos blobs de base foram conferidos. Retorno: files=45, emitted_ids=0, effect_execution=false. Foram aplicados separadamente os dois ajustes do criador oficial (nome em CONFIGURACAO.md; somente campaign_id/name no perfil), sem executar a fotografia de instrumentos.

A transferência para GitHub pelo conector recompôs os bytes dos 47 produtos e confrontou cada blob da árvore criada com o identificador Git do produto efetivamente produzido pelo Python antes de publicar. A árvore inteira foi confrontada com a base, e a publicação foi relida no commit confirmado. Nenhum utilitário temporário, script parcial, credencial ou relatório de teste foi publicado. A área temporária criada para 01A-02 foi removida ao final; não houve intervenção no Drive, no Gerador ou em outra campanha.

## Produtos e validação

- UUID único provisório: `1f5b0631-cee3-42a1-aa4a-b7fb67453163` (não é uma identidade canônica emitida). Entrada, perfil, método, bancos, registros e catálogo conferidos.
- Cinco bancos lógicos: fila de numeração (13 registros), registro de IDs (0), operações e efeitos (0), vínculos e referências (0), pendências e conciliação (0).
- As 13 filas oficiais (I, NUC, FIC, OPR, AVT, HIS, LIV, PRP, SES, DOC, EVT, ATL e T) têm último emitido 0, próximo disponível 1 e situação Livre. Páginas correspondentes e catálogo da fila conferidos.
- Registro de identidades V2 particionado sem prefixos/fragmentos, com manifesto e descritor de compatibilidade. Onze índices derivados vazios (quatro de identidade, sete de navegação), seus onze manifestos e os dois arquivos de catálogo.
- Bloco de método pendente espelhado na entrada e manifesto; a função oficial reconcile retornou pending. Versão, fonte, revisão, hash e ato permanecem nulos. Nenhuma adoção forjada.
- Seis componentes apontados pela entrada. Fichas vazias, mídia sem verificação, estética pendente no perfil, preparação não iniciada, sessão nula, efeitos mecânicos false. Campos de identidade e publicação/vínculo técnico conservam os valores iniciais do Gerador: provisória, repository.status nao-publicado e identity_storage.validation local-nao-homologado; não significam que a publicação Git dos produtos falhou. Vínculos e homologação são etapas posteriores.
- Validador oficial executado localmente com retorno 0: ok=true, mode=operational, records=0, distinct_codes=0, fragments=0, largest_fragment=0, query_indexes=7, emitted_by_validation=0. SHA-256 lógico: d3a0ae3b4b20901b05ff73970da1220902397f5ef1af7a483b637c216054daa1. Verificadas adicionalmente contagens dos cinco bancos, 13 filas, catálogos, consistência dos UUIDs e ausência de emissão/efeitos. Os 47 blobs publicados são idênticos aos do resultado validado; o SHA-256 do mapa local caminho→blob, JSON UTF-8 compacto com chaves ordenadas, foi 9342e1663098b8baa34945583f27eb6285494517ef297ae5d19ea81c3193974d. Releitura remota dos bancos, entrada, perfil, nome, manifesto e catálogo confirmou os mesmos estados.

### Inventário dos produtos efetivos

| Caminho | Blob Git confirmado | Ação |
| --- | --- | --- |
| `configuracao/CONFIGURACAO.md` | `05aa3c1dcbfabb26841ea57ff74d3af70a295628` | alterado |
| `configuracao/entrada-operacional.json` | `a5a2f71779f71a2ec5fdb286fc32d4fcd7f0c9f9` | adicionado |
| `configuracao/perfil-campanha.json` | `59d5a59716f8d970668481846d0d3fece5d03d3f` | alterado |
| `controle/catalogos/manifesto.json` | `746b4b550f85d35d913191d50d861a2715c0bfeb` | adicionado |
| `controle/catalogos/numeracao/pagina-0001.json` | `5c5b5855eb7ee482024f9ffd36d3939d50978ab3` | adicionado |
| `controle/identidades/registro.json` | `c0d615f950adbecbb6feba6226fd7a8a947cfe76` | adicionado |
| `controle/identidades/registros.json` | `c68f191ba95ef330352dd16ba52d607f2090fce9` | adicionado |
| `controle/indices/identidades-declaradas.json` | `70d50f5a9efd4ad252534f53996c2c87da65adff` | adicionado |
| `controle/indices/identidades-logicas.json` | `0c4737ecb650a48bf6fe430973f9f0f474ee01a6` | adicionado |
| `controle/indices/identidades-por-ordinal.json` | `6dc51e92ec33cb361e4c8dcfa82dda15846e89bf` | adicionado |
| `controle/indices/identidades-por-origem.json` | `dc0872056c2fbf45f768019d5e199a87c1a8de23` | adicionado |
| `controle/indices/particoes/identidades-declaradas/manifesto.json` | `796238e2215525400bfc1b30818414a59b1714a0` | adicionado |
| `controle/indices/particoes/identidades-logicas/manifesto.json` | `db9bc539205e7a209ab27155711b9893dbcbc0ab` | adicionado |
| `controle/indices/particoes/identidades-por-ordinal/manifesto.json` | `fade15205db25e6a33ac174112ddf47ba9df72ac` | adicionado |
| `controle/indices/particoes/identidades-por-origem/manifesto.json` | `fade15205db25e6a33ac174112ddf47ba9df72ac` | adicionado |
| `controle/indices/particoes/por-aventura/manifesto.json` | `e524d6b72fa8b02d9268df65abbc3ed017880fc0` | adicionado |
| `controle/indices/particoes/por-codigo/manifesto.json` | `e524d6b72fa8b02d9268df65abbc3ed017880fc0` | adicionado |
| `controle/indices/particoes/por-componente/manifesto.json` | `e524d6b72fa8b02d9268df65abbc3ed017880fc0` | adicionado |
| `controle/indices/particoes/por-nome/manifesto.json` | `e524d6b72fa8b02d9268df65abbc3ed017880fc0` | adicionado |
| `controle/indices/particoes/por-operacao/manifesto.json` | `e524d6b72fa8b02d9268df65abbc3ed017880fc0` | adicionado |
| `controle/indices/particoes/por-sessao/manifesto.json` | `e524d6b72fa8b02d9268df65abbc3ed017880fc0` | adicionado |
| `controle/indices/particoes/por-tipo/manifesto.json` | `e524d6b72fa8b02d9268df65abbc3ed017880fc0` | adicionado |
| `controle/indices/por-aventura.json` | `3f5263dd302ffc88ca363b675943f61bcac185d9` | adicionado |
| `controle/indices/por-codigo.json` | `b39bff1d3e17dfe3b99bdd5bf43fce011112186f` | adicionado |
| `controle/indices/por-componente.json` | `0cc3ac79448dce7500b32661528afa9d614a38e5` | adicionado |
| `controle/indices/por-nome.json` | `75e3cd3cb94f5de1d20e7fd4dfb169703650d2bf` | adicionado |
| `controle/indices/por-operacao.json` | `474772b27a1fc1fcc9dc20cb26897c8be1bbc404` | adicionado |
| `controle/indices/por-sessao.json` | `ed34e5eb8e477640db196e98b7affe6a4d18f83d` | adicionado |
| `controle/indices/por-tipo.json` | `96c6d01d671a63cec480034fff97856a09437c72` | adicionado |
| `controle/numeracao/ATL.md` | `265fe426e152b106013693d4cd9582fa706e79ae` | adicionado |
| `controle/numeracao/AVT.md` | `2b12e495aba2b8f7af4d323676cf467c9fd8741f` | adicionado |
| `controle/numeracao/DOC.md` | `35d382c35eb3395a98f3d02da97d8a85f0c7f5b4` | adicionado |
| `controle/numeracao/EVT.md` | `2e39e16dc0b8489dad65aa07409f0d9f85795830` | adicionado |
| `controle/numeracao/FIC.md` | `9593e2a9a8538ee0bdcd0543e507fa785a9136a0` | adicionado |
| `controle/numeracao/HIS.md` | `ca8362c1fb66b2073e2317f7bea1a61d7575a385` | adicionado |
| `controle/numeracao/I.md` | `2f42596f6a6608868c8e06362613cdcf66052abf` | adicionado |
| `controle/numeracao/LIV.md` | `8d8a77b44330b64fd9beb94cb5866ae678543330` | adicionado |
| `controle/numeracao/NUC.md` | `7289acb11ecfeed43faa08e55652578507204103` | adicionado |
| `controle/numeracao/OPR.md` | `5ca685c654f553654a415420ea815a64b1014204` | adicionado |
| `controle/numeracao/PRP.md` | `95a51c743daadc58fdb61d5092413ee23a317dd8` | adicionado |
| `controle/numeracao/SES.md` | `2f47d5f9d6b58b4de084a4e83ca27529fe57d0a4` | adicionado |
| `controle/numeracao/T.md` | `de39f25e92caf47fcb3660c2a01960be2d42b236` | adicionado |
| `controle/numeracao/registros.json` | `e7f530226e4716edb560cbaa4381e233f2b27835` | adicionado |
| `controle/operacoes/registros.json` | `8b0daa6564968adf67c0ed4b97f10790f64af084` | adicionado |
| `controle/pendencias/registros.json` | `7d783f202e0c1d2de9bd9ad3d84d0f465bacfe30` | adicionado |
| `controle/vinculos/registros.json` | `5d171feb54fca1aa5ae01a69a0615fe5b0b2198a` | adicionado |
| `governanca/MANIFESTO-ADOTADOS.md` | `c3133425321bc1bd68dd92097965bd7ac521315c` | alterado |

## Pendências e próximo ponto

Etapa 01A concluída quanto ao escopo autorizado: os 32 modelos estáticos do lote 01 e a inicialização estrutural do lote 02 estão publicados e conferidos. Os dez utilitários e teste ainda não incorporados constam do registro 01A-01; seu uso temporário não equivale à incorporação definitiva. A fotografia dos instrumentos, o manifesto de procedência e o ato de adoção continuam pendentes, conforme 01B. Os vínculos e estética aplicada, fila de produção, configuração completa e fechamento da constituição seguem as etapas 01C–01E. Leitura das fontes de cenário, ficha e preparação narrativa seguem as etapas próprias. Não alterar o mandato, o plano ou a biografia.

Retornar à central de direção com este registro e o commit estrutural confirmado. **Não iniciar 01B nesta conversa.** A direção deve conferir a entrega e emitir seu próprio comando antes de qualquer passo subsequente.
