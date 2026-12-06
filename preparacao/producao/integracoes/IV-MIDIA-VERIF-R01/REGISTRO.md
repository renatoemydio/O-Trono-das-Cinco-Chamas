# IV-MIDIA-VERIF-R01 — Registro de apoio técnico

Campanha 1f5b0631-cee3-42a1-aa4a-b7fb67453163; 2026-12-06. Reserva IV-MIDIA-VERIF-R01, responsável Operador técnico IV-MIDIA-VERIF-R01, base 72c0909dbb54b659b0839e2aee3fe18d267191fb, prefixo preparacao/producao/integracoes/IV-MIDIA-VERIF-R01/. [Ordem](../../../../governanca/direcao/PROMPT-IV-MIDIA-VERIF.md), [fila](../../FILA-CICLO-IV.json). Estado reservado, sem execução. Escopo: comprovar escrita, recuperação e limpeza de mídia no destino existente; somente se comprovado, publicar config-update de verified pelo contrato. Não gerar arte, mudar destino, permissão ou ficha. Apoio fora das 50.

## 1. Resultado do ensaio em 06/12/2026

**Verificação operacional concluída.** A conta conectada escreveu um arquivo binário sintético e recuperou os mesmos bytes por ID no destino oficial da campanha. A comparação direta dos arquivos e os SHA-256 coincidiram.

| Evidência | Resultado |
| --- | --- |
| Pasta oficial | `RPG/O Trono das Cinco Chamas` |
| ID da pasta oficial | `1EwQ3FBgvl81hUdtEhVRO11UmAd0sjv4I` |
| Estrutura observada antes do ensaio | `Mapas` era a única pasta filha. A listagem estava completa. |
| Subpasta criada para o ensaio | `RPG/O Trono das Cinco Chamas/_Temporários`, ID `1BBvcc7JzfSLV51M1fzuQBkEyw2nsxB5j`, com a pasta oficial como pai |
| Arquivo descartável | `IV-MIDIA-VERIF-R01-2d333dd24a3b41dc8a1a92fc81ca766f.bin`, ID `1EW-jGrMuy3ZKksMuxYiMFJADgOgg0Zcy`, tipo `application/octet-stream` |
| Gravação | 06/12/2026, 11h18 no horário de Brasília. A releitura dos metadados confirmou o ID da subpasta como pai. |
| Recuperação | Conteúdo bruto solicitado pelo ID do arquivo pelo acesso vinculado ao Drive, baixado integralmente e comparado com o original |
| Tamanho | 291 bytes na origem, no Drive e no arquivo recuperado |
| SHA-256 de origem | `ffad03a8c6554e4d31946119108f372317a479d1eaa80857845b5bdefa533859` |
| SHA-256 dos bytes recuperados | `ffad03a8c6554e4d31946119108f372317a479d1eaa80857845b5bdefa533859` |
| Conteúdo | Igualdade byte a byte confirmada por `cmp`. O checksum dos metadados do Drive coincidiu com os hashes calculados localmente. |

## 2. Limpeza

- O arquivo descartável foi excluído pelo seu ID. A releitura retornou `404` e a listagem da subpasta ficou vazia.
- A subpasta vazia criada neste ensaio foi movida para a lixeira. A pasta oficial voltou a listar apenas `Mapas`, com o mesmo ID inicial. A releitura das permissões do destino confirmou os mesmos valores anteriores ao ensaio.
- Foram removidos os arquivos locais de origem e retorno, o clone de trabalho e os pedidos e pacotes intermediários da área temporária do projeto.

## 3. Verificação oficial pelo Gerador de Campanhas

O preparador `ferramentas/operar-documentos.py` executou um pedido isolado conforme o contrato V2 §2. A causa foi `iv-midia-verificacao-operacional`. O clone íntegro e limpo foi atualizado para a ponta efetiva `90c0f7f0831228049c950ff5ce0d0fc3d92f257b`, que é o pai único do commit publicado. O SHA-256 dos bytes da entrada nesse corte era `b2dd36c8de8f588564e7fce730a7cee684be6846239b4bbaa7dc77aca54c6c14`. [Contrato V2 §2](../../../../instrumentos/documentacao/Contratos-Operacionais-Gerador-V2.md#2-preparar-uma-operação-documental).

O pacote mudou exclusivamente `owners.midias.verified` de `false` para `true`. A entrada após a operação tem 3253 bytes, blob `f988378d94e15ec70414cb90f9836ac04c816b52` e SHA-256 `878e075a007171ef3b680ebd95edb93839fd299cd23b01242c123deb21e0315e`. O perfil conservou o mesmo blob. O recibo tem 720 bytes, blob `5a51531306eeed75aa48619138caf1b406bdb710`, SHA-256 `6b5c81f464645d8109978ce799c184f48f6d2e50e352c96f3c6073c0d8a12774` e `effect_execution: false`.

Entrada e recibo foram publicados juntos na `main`, sem força, com a revisão esperada. A releitura no GitHub confirmou os bytes do pacote e o preparador recuperou o mesmo commit com `already_recorded` e zero arquivos para reaplicar. [Commit](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/c5beb1eef09cda1c20f696c019aef4f50ddab202) · [Entrada](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/blob/c5beb1eef09cda1c20f696c019aef4f50ddab202/configuracao/entrada-operacional.json) · [Recibo oficial](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/blob/c5beb1eef09cda1c20f696c019aef4f50ddab202/controle/operacoes/recibos/66c5e24a0c120353ab2e671e22e18d76880bb9247e380b4119102af37cab8712.json).

## 4. Organização para a etapa 18

O Drive registrou `anyone: writer` na pasta oficial e em `Mapas`. Isso permite edição por quem tem o link. A organização existente oferece `Mapas` para o acervo cartográfico autorizado. Para material reservado ao Mestre, confirme um local com acesso efetivamente restrito antes de armazenar ou vincular os arquivos. A versão do jogador deve excluir conteúdo reservado do próprio arquivo, inclusive de nomes, legendas, miniaturas, camadas e metadados. O Atlas deve registrar fonte, versão, destino recuperável e público de cada ativo adotado. O GitHub público é adequado aos registros compatíveis com divulgação pública. [SV-2.0](../../../../instrumentos/fontes-gerador/paginas/3fec6b4691e281cc914ce222f7e2f178.md) · [PES-II-J/03](../../unidades/PES-II-J/03-VALIDACAO-E-FONTES.md).

**Devolvida à central de direção para recebimento.** A reserva comprova a capacidade de armazenamento e recuperação e conclui sua verificação oficial. A etapa 18 permanece à espera de liberação pela direção. [Central de direção](../../../../governanca/direcao/RETOMADA.md).
