# CP5 — Conciliação da ficha de Aelar

O jogador aprovou o CP4 em 09/12/2026 e autorizou conciliar na ficha os dados apurados no encerramento de `SES-000001`. A conciliação usa o corte aprovado no CP1 e as ocorrências aprovadas no CP3. A Ficha 2.0 é a autoridade do saldo. Este registro conserva a prova da operação.

## Resultado relido na Ficha 2.0

| Recurso | Resultado na revisão 46 | Origem |
| --- | --- | --- |
| Experiência | **2.350 XP**, dos quais **1.150 XP** lançados nesta conciliação. Ranger de nível 2, com próximo limiar em 3.000 XP. | Histórico de progressão da ficha e apuração abaixo. |
| Vitalidade e flechas | **20/20 PV**, zero dano não letal, sem fadiga registrada, **35 flechas**. | [Conferência do CP4](CONFERENCIA-FICHA-CP4.md) e releitura do motor. |
| Moedas | **243 PO e 9 PP**, a partir de 327 PO e zero PP. Crédito de 5 PO de Meron, compra de 87 PO e 1 PP e duas despesas de 5 PP, pela hospedagem e pelo estábulo. Despesas consolidadas em 89 PO com 9 PP de troco contábil. | [Adiantamento](OCORRENCIAS.md#i-000021) e [compra e pouso](OCORRENCIAS.md#i-000022). As 5 PO restantes de Meron dependem do retorno. |
| Rações de viagem | **10 rações**, com lançamento das seis entregues por Meron. A retirada de seis já constava da ficha. | [Entrega de Meron](OCORRENCIAS.md#i-000024), [doação a Tarbee e Tanasha](OCORRENCIAS.md#i-000026) e prova da revisão 45 abaixo. |
| Montaria | **Cavalo leve baio** de Aelar, no abrigo na floresta com Murdows. A sela, o freio e as rédeas e a alimentação comprada para dois dias somam **23 kg na montaria**. O consumo posterior da alimentação ficou sem quantidade comprovada. | [Aquisição](OCORRENCIAS.md#i-000022) e [abrigo das montarias](OCORRENCIAS.md#i-000053). |
| Cajado | **Cajado de Henwen** sob a posse de Aelar. Seu peso permanece por apurar, e a ficha sinaliza a carga pessoal total como pendente. A identificação e as cargas referidas por Henwen permanecem como depoimento. | [Posse](OCORRENCIAS.md#i-000049) e [depoimento](OCORRENCIAS.md#i-000051). |

O patrulheiro ainda está abaixo do 4º nível, quando recebe companheiro animal pelo *Livro do Jogador 3.5*, p. 49. O cavalo consta como montaria comum na ficha. Thorek e os demais continuam como aliados autônomos do grupo no Histórico, conforme [a preparação da abordagem](OCORRENCIAS.md#i-000044) e [a composição corrigida](OCORRENCIAS.md#i-000053).

### Apuração dos 1.150 XP

| Feito | Crédito para Aelar | Fundamento |
| --- | ---: | --- |
| Goblin no abrigo rural | 100 XP | Premiação expressamente fixada em jogo. [I-000019](OCORRENCIAS.md#i-000019) · [T-000232](../../controle/identidades/T-000232.md) |
| Confissão e retirada de Murdows | 150 XP | Premiação de história arbitrada no encerramento pelo objetivo concluído de obter a colaboração e retirar o informante da aldeia. Foi usado **ND 1** por analogia, 300 XP divididos entre Aelar e Thorek, que executaram a retirada. Yellis e Zarn encontraram o grupo depois da travessia. [I-000038](OCORRENCIAS.md#i-000038) · [I-000039](OCORRENCIAS.md#i-000039) |
| Rendição e captura de Henwen | 900 XP | Henwen, druida 3 e clériga 5, tem **ND 8** pela regra de níveis de classe de personagem do jogador. A Tabela 2–6 dá 5.400 XP para Aelar no nível 2. A parcela corresponde a 5.400 ÷ 6 participantes efetivos, incluindo Aelar, Thorek, Yellis, Zarn, Thilvara e Vesley. A custódia pertence ao mesmo feito da rendição. [Preparação tática já vigente no encontro](../../preparacao/producao/unidades/IV-13-P01/10-COMPLEMENTO-TATICO-CAPELA-SES-000001.md) · [I-000048](OCORRENCIAS.md#i-000048) · [I-000049](OCORRENCIAS.md#i-000049) |

Critérios de superação, divisão, níveis de desafio e premiação de história do *Livro do Mestre 3.5*, pp. 36–40, em especial a Tabela 2–6 e a orientação da p. 40. Os 600 XP do javali e os 600 XP do texugo já constavam do histórico. A fuga do hobyah deixou o desafio em aberto. Os lançamentos do CP5 constam no histórico como `entry-8e9b4360209d43a8f30d`, `entry-574dda9a9b9ba4ce5f63` e `entry-79c246805386b95b8abd`.

### Vínculo das rações

A leitura da revisão 44 foi feita antes da entrega por Meron. A última aplicação da ficha na revisão 45, `fda4c71e-2ba6-4c07-a756-dc023dbaa4db`, corresponde à operação interna `op:de123c89e87d2b6935988e578c838593`. A assinatura `ee474d1627d55c7cc5033400a9f774baef794de628b88986a97dc29aa00c5153` coincide com a do comando de ajuste de **−6** no registro `item-c695b54dec98b711827b`. Esse ajuste único, de 10 para 4, coincide com a doação de seis no mesmo intervalo. Aplicou-se só o ingresso de Meron, de 4 para 10. [Leitura intermediária](OCORRENCIAS.md#i-000023) · [Doação](OCORRENCIAS.md#i-000026).

## Prova da gravação

- Ficha de Aelar Valethor `3ad564a8-ebff-41eb-8cb2-a8e7c1d6f70a`, no escopo da campanha `1f5b0631-cee3-42a1-aa4a-b7fb67453163`, instalação `appgprj_6b12f3b1c5b081919b2becf8804d763f`. A revisão 66 do aplicativo forneceu o motor usado na operação, código-fonte no commit `6f9a2707d2935b21f324c7617900b38415dcae6f`, identificação do motor `ficha-2/sha256:f3ec4f8eb90a605d6541a3a62ed284dad210f89fc2cb1dc6294a04dcdf28feab`. [Ficha oficial](https://gerador-de-fichas-2.renatoemydio.chatgpt.site/?ficha=3ad564a8-ebff-41eb-8cb2-a8e7c1d6f70a&campanha=1f5b0631-cee3-42a1-aa4a-b7fb67453163).
- Operação oficial `5270d33d-ef81-4aec-acbe-5a1eb3cc1194`. Base de escrita na revisão 45, hash do estado comprimido `9dafc97b19a7f970960c2f862822e45afc96953254128936efce32e204027566`. Gravação e releitura oficial na revisão 46 com coincidência dos bytes do estado e do recibo da aplicação. Hash SHA-256 dos bytes comprimidos `335014eceeb6d407983f92ae55301777fa635a2e663958c8df274c1af2cf1434`. Hash SHA-256 dos bytes descomprimidos `6673ad6f46f85965a9407f498ea14bddab7f14e24bf037b7f7c999c68c4e9871`.
- Vínculos das novas entradas da ficha. Cavalo `item-e61030e5a7641dcd9c81`, sela `item-41bf4ec3b9bd690f0d5f`, freio e rédeas `item-a77514cf1638ba924b1e`, alimentação `item-8129303a21c61315a925` e cajado `item-bcf815e9e41cb9671d3a`.
- Continua aplicável a ressalva sobre a recuperação integral dos valores da revisão 11, cuja identidade e prova de abertura constam em [SESSAO](SESSAO.md#base-inicial-de-consolidação-da-ficha).

O jogador aprovou o CP5 em 09/12/2026, com a retificação abaixo, e liberou o CP6.

## Retificação do peso do cajado

Em 09/12/2026, o jogador aprovou o CP5 e determinou que o cajado tivesse o peso lançado na ficha para o cálculo de carga. Foi aplicado **2,5 kg**, peso típico do cajado no *Livro do Mestre 3.5*, p. 243, seção Cajados, Descrição Física. O valor foi adotado para o cálculo, dispensada pesagem individual em cena. O motor passou a calcular **42,145 kg**, na faixa **média**, com deslocamento terrestre de **6 m**. O peso ocupa o campo próprio do item `item-bcf815e9e41cb9671d3a`.

A Ficha 2.0 gravou da revisão 46 para a **47** e confirmou a mesma operação e os mesmos bytes na releitura. Operação `9e64b17f-6cd1-44e0-9783-0a4ea7f28b02`, SHA-256 comprimido `dc9353be1891c2db7c1d4353dbde1f7f8f66159e31aa5d4e124257f51f1415ac`, SHA-256 descomprimido `3c3f30f2f9dc4b14d05c2c6aee24ebe699e4cab2a0414e1db2129a553c56a608`. O cálculo usou o mesmo motor da conciliação inicial. O [Histórico da sessão](SESSAO.md#cp5--conciliação-da-ficha) registra o aceite.
