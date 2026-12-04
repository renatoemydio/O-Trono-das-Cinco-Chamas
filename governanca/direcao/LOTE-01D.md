# Lote 01D — infraestrutura de produção paralela

Data: 04/12/2026. Autorização: [PROMPT-01C-01D](PROMPT-01C-01D.md). Checkpoint 01C publicado e relido: [35e6da4d5b2a1f7a72429a183c66d35434c85d0d](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/35e6da4d5b2a1f7a72429a183c66d35434c85d0d). A parte independente prosseguiu nesta conversa Chat.

**Estado: infraestrutura documental de 01D constituída e disponível para uso coordenado, nenhuma unidade liberada.** Não equivale a pesquisa iniciada, homologação geral, sistema automático de execução ou teste de concorrência real entre produtores.

## Produtos
- [preparacao/README.md](../../preparacao/README.md) atualizado com remissão para coordenação, sem modificar horizonte ficcional.
- [Protocolo de produção](../../preparacao/producao/README.md): fila, reserva exclusiva, papéis, estados, revisão, publicação, conciliação, centralização de IDs, isolamento de caminhos e retomada.
- [Fila inicial do Ciclo II](../../preparacao/producao/FILA-CICLO-II.json): 10 unidades PES-II-A a PES-II-J, todas nao-liberada, sem proprietário/reserva/checkpoint/entrega/integrated_revision. Fontes, escopos, critérios, prefixos exclusivos, base e dependências declarados. A/B/D leituras de módulos; C catálogo sem seleção; E fundamentos 1372; F biografia e ficha condicionada; G regras/conversão/solo; H cartografia; I Waterdeep; J requisitos visuais.
- [Modelo de registro individual](../../preparacao/producao/MODELO-REGISTRO.md), [instrução para produtor](../../preparacao/producao/PROMPT-PRODUTOR.md) e [instrução para integrador](../../preparacao/producao/PROMPT-INTEGRACAO.md) disponíveis. A direção emitirá comandos específicos após 01E.

## Decisão operacional e viabilidade

Caminhos exclusivos em main, em vez de criar ramos fictícios: preparacao/producao/unidades/<ID>/, a criar somente após reserva. Nova pasta de coordenação: preparacao/producao/ dentro do repositório oficial. Uma única autoridade de integração por vez, fila central editada somente por ela, produtor limitado ao prefixo e ao registro individual. A exclusividade é procedimento de coordenação, não ACL técnica por diretório. Publicações de produtores devem usar ponta real, árvore-base, commit pai e atualização não forçada com revisão esperada; a releitura reconcilia a fila, documentos e efeitos. Se a ponta avançar, reconstruir após conciliação; não merge cego, não force. Operações protegidas mantêm seu contrato e não são simuladas.

A viabilidade de leitura/publicação e recuperação por revisão foi demonstrada pelas operações reais 01C e pela constituição desta estrutura; a reserva real só ocorre após liberação e não foi ensaiada com tarefas fictícias. Nenhum produtor, ramo, automação, serviço ou nova base canônica foi criado. Preservados seis componentes, cinco bancos, entrada, método, registros, numeração, biografia e Histórico. IDs da fila não são códigos de jogo. Nenhuma pesquisa, seleção, concepção, criação de aventuras ou arte foi iniciada; nenhum checkpoint P1–P5 foi declarado concluído.

## Dependências e retorno

01C ainda requer config-update oficial em clone íntegro e confirmação/cadastro/vínculo da coleção geral conforme [LOTE-01C](LOTE-01C.md). F aguarda acesso e vínculo técnico para a parte mecânica; demais levantamentos independentes podem ser liberados pela direção somente depois de 01E. A preparação narrativa, a ficha e a geração de plugins estão fora do lote. Não abrir 01E. Retornar à direção para resolver exclusivamente recortes pendentes de 01C e decidir o próximo comando.

Nenhum arquivo temporário criado no armazenamento do usuário, nenhuma alteração em Drive ou Gerador. A constituição deste lote é a gravação e releitura dos produtos acima, não promessa de implementação.
