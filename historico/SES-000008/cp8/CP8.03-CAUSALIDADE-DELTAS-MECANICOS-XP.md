# SES-000008 — CP8.03 — causalidade, deltas mecânicos e XP

Projeto: O Trono das Cinco Chamas [RPG]  
UUID: `1f5b0631-cee3-42a1-aa4a-b7fb67453163` · ramo `main`  
Contrato: E05 CP8.03 — auditoria independente dos deltas mecânicos e XP, causalidade e não duplicação.  
Limite: auditoria documental; não ler/escrever a ficha, executar motor, importar/exportar, aplicar efeitos ou alterar registros aceitos.

## Fontes e bases comparadas

- CP4.01, vínculo/base, blob `7e1bf758d21ad542314f9eb0d85a63f275a83892`.
- CP4.02, causas, blob `662a7bb0ce3aa8f3bf161b87723966ab9c41ff8c`.
- CP4.03, categorias, blob `7b9abd11fdbffb58fa5ba50dc91e977cd255b0c3`.
- CP4.04, conciliação, blob `4dd5d8a8abe1ae81cb8a64cfd72630ceacd1fbd9`.
- CP4.05, itens, blob `5ebb87ae59b66f752bab50dc84a4040759facc2a`.
- CP4.06, consolidação, blob `0a4d5ccf4e79fea9e7eccfe64588b457326ffef9`.
- Aceite documental CP4, blob `444f65e6cc46b2c2845f74fe420c1ca602cce0a9`.
- CP5.01–05, feitos, ND/participantes, cálculo, decisões e companheiros: blobs `9d692b93fc805b7e57a211dd8199e9ec5b4d6739`, `8b4d2701a37f646c1058e8c62834f1149ff29917`, `fd3905b3243db647ad8c05de247f3bd6aefb24b9`, `e98abaeaf8f9ad76ec0db49fceade7ee068a7447`, `1cd6ed277318aa672321ada8f8875bebea02b328`.
- CP5.06 e aceite CP5/CP6: blobs `3b6b44a86d68dea2297bbd3e5bc24fabbef22bd2` e `75c6e56438fb7c066d9cfad528c681e6cf4cd02e`.
- CP6.01, matriz causal, blob `ac089b380b0cde07652ffd27dcdbdaf72cb6fe1a`; CP6.06, proposta cruzada, blob `05e0027811ba6ae06e2625fc1850f87c14c90790`.

Os documentos acima foram relidos no ramo main nesta operação; não foram reabertos os 236 arquivos físicos T/I nem executado o motor proprietário.

## Auditoria causal de CP4

| Causa ou grupo | Estado apurado em CP4 | Conclusão independente CP8.03 |
|---|---|---|
| Fechamento mecânico anterior | Operação anterior identificada na janela da ficha; CP4 proíbe recreditar por coincidência de saldo | Sem causa nova demonstrada; nenhuma repetição ou crédito |
| Hospedagem/ceia, 24 Nightal | Pagamento narrado único de 2 PO; aplicação incerta, sem recibo causal localizado; CP4 proíbe debitar novamente | Fato narrado não equivale a débito comprovado. Manter aplicação incerta; não criar despesa aplicada nem reembolso |
| Refeições/provisões | Compartilhamento narrado, sem quantidade/origem patrimonial demonstradas | Não quantificar nem debitar estoque por inferência |
| Preparação de magias/armazenamento | Preparação declarada; ocupação das pedras e estado das espadas sem prova independente | Não lançar consumo, transferência, carga ou estado preparado na ficha |
| Invisibilidade | Uso comum narrado em duas ocasiões; duração/estado no corte não comprovados; item descrito com modo comum livre | Nenhum consumo superior demonstrado; não criar condição ativa ou gasto de uso |
| Teleporte, botas, vendas, entregas e transferências | Intenções não executadas no corte | Nenhum deslocamento, uso, pagamento, receita, transferência ou baixa de item |
| Itens triados em CP4.05 | Botas do Teletransporte, cavalo leve e anel da Invisibilidade Suprema com peso/valor positivos nos registros consultados; botas/cavalo não consumados; demais itens/ocupações/transferências sem prova | Triagem documental não homologa propriedades, posse, carga, uso ou transação. Nenhum delta novo demonstrado |

CP4.06 e o aceite documental mantêm expressamente a homologação mecânica integral pendente, o motor não executado e as ressalvas acima. CP5 não removeu nem converteu essas pendências em efeitos.

## Auditoria causal de CP5 e XP

CP5.01 triou os feitos da sessão: deslocamentos, reconhecimento, refeições, hospedagem, chegada e audiência. O combate contra Zeth pertence à sessão anterior e foi excluído. CP5.02 examinou encontros e desafios não combatentes: não identificou combate, criatura vencida, armadilha superada ou desafio com risco real e resultado relevante concluído. CP5.03, aplicando DMG 3.5, pp. 36–39, apurou zero encontros elegíveis e nenhuma conclusão do objetivo de investigação; chegada e cooperação verbal não são conclusão de aventura nem desafio remunerável. CP5.04 não encontrou decisão de evolução declarada. CP5.05 confirmou a participação dos companheiros sem feito remunerável.

| Titular | XP padrão | XP de história | XP adquirido e aceito |
|---|---:|---:|---:|
| Aelar Valethor | 0 | 0 | **0 XP** |
| Thilvara | 0 | 0 | **0 XP** |
| Thorek | 0 | 0 | **0 XP** |
| Tae | 0 | 0 | **0 XP** |

O aceite CP5/CP6 confirma os quatro resultados de 0 XP e não autoriza alteração de ficha. A regra RC-002 assegura crédito integral quando XP é devido; não cria prêmio sem feito elegível. Não há XP anterior desta sessão a recreditar, e o combate anterior contra Zeth não pode ser duplicado. Não se recalculou XP de sessões anteriores nem saldo acumulado.

## Deltas e duplicação — conclusão adversarial

1. **Deltas mecânicos novos comprovados em CP4:** nenhum.
2. **Deltas mecânicos cuja aplicação permanece incerta:** exclusivamente o pagamento factual de 2 PO, sem prova de débito individual ou agregação; não alterar.
3. **Itens/consumos pendentes:** quantidades e origem de provisões; ocupação/estado de magias e espadas. As pendências não autorizam inventar valores nem afirmar não aplicação.
4. **Intenções não executadas:** teleporte, venda, entrega, transferência e demais operações futuras. Não converter em efeitos.
5. **XP da SES-000008:** zero para os quatro titulares, aceito em CP5; nenhum crédito, duplicação, nível ou evolução.
6. **Aplicação:** CP4 e CP5 foram documentais. Não houve alteração na ficha nem execução de motor, segundo os registros e limites aceitos.

Não foi identificada divergência material entre a consolidação CP4, a proposta/aceite CP5 e a matriz CP6 quanto a deltas mecânicos e XP. A concordância é documental, não certificação mecânica pelo motor. A lacuna de validação proprietária de CP4 continua sendo ressalva material aberta.

## Conclusão CP8.03

**Concluído com ressalva não impeditiva para a auditoria documental:** a cadeia causal e os valores aceitos não apresentam duplicação nem delta mecânico indevidamente presumido. A homologação mecânica integral de CP4 permanece não concedida; a aplicação do pagamento de 2 PO e as pendências de provisões/magias continuam indeterminadas. CP5 mantém 0 XP para Aelar, Thilvara, Thorek e Tae. Não há autorização nem execução de efeitos nesta etapa.

Nenhuma ficha, fonte CP1–CP7 ou estado ficcional foi alterado. CP8.04 fará a conferência cruzada das consequências e dos proprietários, sem reabrir conteúdo aceito ou avançar o tempo.
