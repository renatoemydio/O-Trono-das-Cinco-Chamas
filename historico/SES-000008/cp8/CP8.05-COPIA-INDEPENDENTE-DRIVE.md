# SES-000008 — CP8.05 — cópia independente e integridade do pacote CP7

Projeto: O Trono das Cinco Chamas [RPG]  
UUID: `1f5b0631-cee3-42a1-aa4a-b7fb67453163` · `renatoemydio/O-Trono-das-Cinco-Chamas` · ramo `main`  
Base exclusiva: CP8.04, commit `64bee998d36730f8b3c3f7e672650c545cbdc57b`, blob `7f737c0c7d2ec238ccc8952e25803e4145d01ad6`.  
Contrato: E05 CP8.05 — cópia independente.  
Limite: não baixar novamente o ZIP, não alterar o Drive, não alterar fontes originais, ficha ou efeitos.

## 1. Autoridade, objeto e método

CP7 foi aceito expressamente e CP8 autorizado no documento `historico/SES-000008/cp7/ACEITE-CP7-AUTORIZACAO-CP8.md`, blob `84652f9ebcc041f63622e76b7734ed61bf1fc1a9`. O recibo CP7 aceito é `historico/SES-000008/cp7/RECIBO-CP7-FINAL.md`, blob `ab9ceacb12d7fb519f7638e1615b1bbfc4df9c2f`, no commit `a9afcd76684602f6918b3339eaf4cd6e48987246`.

O escopo é o conjunto finito selecionado em CP7 no corte Git `98221747f8d08e834994b46e378aec5312856c65`; não é backup integral do Histórico, Controle ou repositório. O CP8.05 não repete o download, a extração, o CRC ou os cálculos dos hashes do ZIP, pois essas operações já foram executadas e entregues pelo coordenador. Faz conferência independente de metadados atuais do Drive, da árvore Git no corte, dos vínculos do recibo e da prova técnica atribuída ao coordenador.

## 2. Drive — metadados consultados nesta execução

Arquivo: [SES-000008-CP7-9822174.zip](https://drive.google.com/file/d/1aVk_JZ0U5eKdNlCxH8W2oQzua38bakIt/view?usp=drivesdk)  
ID: `1aVk_JZ0U5eKdNlCxH8W2oQzua38bakIt`  
Pasta oficial: `RPG/O Trono das Cinco Chamas/Sessões/SES-000008`  
Pasta ID: `1NuNI0HLx06-m5MIxIjN7wN4kRQxyLUsx`

Consulta de metadados feita diretamente ao Drive nesta execução:
- nome: `SES-000008-CP7-9822174.zip`;
- MIME: `application/zip`;
- tamanho: **323.496 bytes**;
- MD5: `2a5b66a051ab89ebd52be235da5ed83f`;
- SHA-256: `da94df9f232287c94124399ba07d33c4fc388877c9f7c09d12713bd7134af4a3`;
- pai: pasta oficial SES-000008 acima.

Consulta separada dos metadados da pasta confirmou o ID, nome e vínculo hierárquico. Os valores de tamanho, MD5, SHA-256 e pai coincidem com o recibo CP7. Nenhum download foi feito nesta etapa. Metadados provam a identidade/estado reportado pelo Drive, não substituem a validação de bytes do arquivo.

## 3. Prova de bytes e pacote — atribuída ao coordenador

O coordenador declara que, nesta auditoria CP8, baixou novamente o ZIP real do Drive e executou:
- tamanho de 323.496 bytes e SHA-256 `da94df9f232287c94124399ba07d33c4fc388877c9f7c09d12713bd7134af4a3`;
- teste CRC válido;
- 78 entradas únicas: 77 arquivos documentais e o manifesto interno; nenhuma duplicata;
- 77/77 arquivos confrontados por caminho, tamanho e SHA-1 de objeto Git;
- SHA-256 dos bytes de cada arquivo conferido;
- manifesto interno com SHA-256 `040014bbebc4f051effc94b4bdfb2f4be1b00b757ae676a3141f1818a2a197df`;
- soma de 1.396.239 bytes dos 77 arquivos de origem;
- árvore Git recursiva integral do corte confrontada: zero ausentes, extras ou divergências de caminho/tamanho/SHA-1.

Essa prova é **atribuída ao coordenador**. Não alego ter repetido download, extração, CRC ou hashes dos 77 conteúdos nesta execução. O recibo CP7 já identificava expressamente a autoria dessa prova, e os metadados foram agora confirmados independentemente.

## 4. Árvore Git no corte — verificações independentes nesta execução

A árvore recursiva integral do commit `98221747f8d08e834994b46e378aec5312856c65` foi consultada. A presença dos arquivos físicos de identidade no Controle foi conferida por caminho e faixa:
- T-002616 a T-002747: **132/132** caminhos presentes;
- I-000448 a I-000551: **104/104** caminhos presentes;
- nenhuma lacuna de caminho nessas faixas.

Os 12 lotes CP3 estão incluídos no ZIP, constam do manifesto e foram conferidos individualmente entre os 77/77 arquivos documentais. Seus caminhos e blobs no corte são:
- `historico/SES-000008/cp3/LOTE-01.md` — `d5e394a1926e2b1c3767b15d71370d2cfd4570f7`;
- `LOTE-02.md` — `99c6518cc05e39931290398f65479d06849a8212`;
- `LOTE-03.md` — `b0f3860bb6f8884b1a761b91f15c6e581a272adb`;
- `LOTE-04.md` — `6208ba6bc7609aa48d23a4d0573513f43e42a01c`;
- `LOTE-05.md` — `f95d8f3f07d210e3d8c45aeacaf173d419ba6c32`;
- `LOTE-06.md` — `0965cf77c9cc6dd7825fd8cf5d6c3f921b682a38`;
- `LOTE-07.md` — `285d0154326687db0041c39f6cffd8612ec77f95`;
- `LOTE-08.md` — `21c55843ff7f525b4e5d4d47ea9085049e3fe1b6`;
- `LOTE-09.md` — `80fce3ffa966391d24286ac679e2716cdc139509`;
- `LOTE-10.md` — `8966df7618fb766b24b1bd2d15cc952621d69722`;
- `LOTE-11.md` — `88ac7d7410a863cb376aa4982173933249dd2696`;
- `LOTE-12.md` — `50d2141954494959607307aebb1cb7fde23217df`.

Os 12 pares CP3 de autorização/aceite também estão incluídos no ZIP e no manifesto (arquivos `lote-01` a `lote-12`, cada qual com `-autorizacao.json` e `-aceite.json` em `historico/SES-000008/cp3/aceites/`). Seus caminhos foram confirmados na árvore e sua inclusão no pacote integra a conferência 77/77. Os 12 recibos correspondentes são arquivos distintos, externos ao ZIP, em `controle/operacoes/recibos/*.json`; a verificação semântica integral dos pares e desses 12 recibos é prova atribuída ao coordenador, conforme addendum CP8.01, não repetida nesta etapa.

**Distinção de escopo:** os 12 arquivos `LOTE-01.md` a `LOTE-12.md` e os 12 pares de autorização/aceite CP3 estão dentro do ZIP, constam do manifesto e integram os 77/77 arquivos conferidos. Em contraste, os 12 recibos em `controle/operacoes/recibos/*.json` e os 236 arquivos físicos T/I em `controle/identidades/` são externos ao ZIP e permanecem em seus caminhos no GitHub, referidos pelo corte. A árvore recursiva contém também o restante do repositório, que não faz parte desta cópia.

## 5. Confronto independente dos 104 I com os blocos dos 12 lotes — prova atribuída

O coordenador informa ter confrontado novamente os **104 arquivos I físicos** com seus **104 blocos** nos respectivos `LOTE-NN.md`, verificando para cada ocorrência:
1. âncora exata;
2. chave;
3. categoria;
4. estado epistêmico;
5. prova T;
6. lista de T idêntica à registrada na identidade;
7. campo de efeito marcado **NÃO estabelecido**;
8. unicidade das 104 chaves e identidade do conjunto com o Controle CP3.

Distribuição informada:
- 55 fatos;
- 15 percepções;
- 14 relatos;
- 10 intenções;
- 7 decisões;
- 2 compromissos;
- 1 hipótese.

Total: **104/104**. Nenhuma divergência estrutural foi encontrada, segundo essa conferência. A soma das categorias é 104. Esta prova é atribuída ao coordenador e não equivale a revalidação mecânica, aplicação de efeitos ou recálculo dos 236 registros físicos por mim.

## 6. Limites materiais da cópia

- O pacote é uma **cópia finita de 77 arquivos documentais + manifesto**, 1.396.239 bytes de conteúdo-fonte; não é backup integral.
- Os 236 arquivos físicos T/I e os 12 recibos em `controle/operacoes/recibos/*.json` permanecem no GitHub, referidos no corte, fora do pacote. Os 12 lotes CP3 e os 12 pares de autorização/aceite estão incluídos no ZIP.
- Duas imagens externas permanecem apenas como referências; seus bytes não estão na cópia. O pacote não é autossuficiente para essas mídias.
- O manifesto interno tem SHA-256 `040014bbebc4f051effc94b4bdfb2f4be1b00b757ae676a3141f1818a2a197df`, conforme prova do coordenador.
- A cópia não homologa a mecânica de CP4, não confirma saldos, inventário, consumo ou aplicação de recursos.

## 7. Resultado CP8.05

**Concluído no escopo de cópia independente, com ressalvas de proveniência e cobertura deliberadamente delimitadas.** Os metadados atuais do Drive coincidem com o recibo CP7; a árvore no corte confirma a presença das faixas físicas T/I, dos 12 lotes CP3 e dos 12 pares de autorização/aceite; a prova de bytes e a comparação individual do conteúdo do ZIP e dos 104 blocos I são atribuídas ao coordenador, não repetidas por esta execução.

Não há divergência ou falha bloqueante demonstrada. As duas referências de imagem sem bytes e a natureza finita da cópia são limitações explícitas do objeto aceito, não falhas ocultas. Nenhum arquivo de origem, Drive, ficha ou estado ficcional foi alterado. Nenhum efeito mecânico ou temporal foi aplicado.
