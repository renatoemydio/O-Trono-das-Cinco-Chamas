# Recuperar a ficha na abertura e na retomada

Aplicar no fluxo normal de abertura e retomada quando a campanha tiver adotado a consolidação por sessão e autorizado a leitura. A norma adotada define o alcance. Quando houver registro estruturado do método, recuperar a fonte e a revisão exatas com `ferramentas/adocao_metodo.py` no corte verificado ou cotejar a entrada, o manifesto e o ato pelo conector. Verificar separadamente se as normas abrangem a visibilidade de oportunidades e a consolidação da ficha. Em instância legada, consultar as normas e os atos efetivamente vigentes. Se a autorização faltar ou os atos divergirem, conter o que depende da consulta e preservar o trabalho independente.

## Resolver o vínculo

Para o adaptador `ficha-2.0-conta`, confira também a instalação do pacote e o acesso emitido para o escopo da campanha. Passe o UUID da campanha à ferramenta e confira no retorno o mesmo UUID e o ID técnico solicitado.

1. Identificar a campanha, a sessão e os personagens pertinentes no Histórico. Na abertura, consultar `owners.fichas` na entrada do corte verificado pelo ID estável do personagem. Informar o ID técnico quando a sessão ou o ato de vinculação já indicar qual ficha usar. Na retomada, recuperar o par personagem e ID técnico no commit de abertura e conferir o mesmo par na entrada vigente da campanha.
2. Se houver executor local e a campanha oferecer o leitor, usar `ferramentas/vinculos_ficha.py`. Na retomada, acrescentar `--commit-abertura SHA_DA_SESSAO` quando a opção estiver disponível. Pelo conector ou pela versão anterior do leitor, recuperar os dois cortes e conferir a continuidade do histórico, a identidade da campanha e a correspondência do par, serviço, adaptador e escopo. Confirmar a ficha retornada pelo serviço no escopo adotado. A verificação documental do vínculo precede a leitura mecânica.
3. Se faltar o personagem, identificar seu código nos registros. Se houver mais de uma ficha para ele, recuperar o ID técnico do vínculo efetivamente adotado. Se o vínculo faltar, estiver sem verificação ou tiver mudado, indicar a consulta necessária para conciliá-lo. Se a campanha usar um vínculo legado, recuperar a referência efetivamente adotada, como `owners.ficha` ou `owners.sheet`, e confirmar personagem, ID técnico e escopo nos documentos e no serviço. Manter o escopo dependente pendente enquanto o vínculo estiver incerto.

## Recuperar a base e conciliar o intervalo

1. Para cada vínculo e escopo, recuperar no Histórico a última consolidação válida com prova recuperável da leitura, corte e recibo efetivo de CP10 ou ato equivalente adotado. Confirmar identidade, alcance, aceite e gravação do registro. Se o último fechamento tiver ressalva, usar para o escopo ressalvado a última base válida. Se houver prova de que é a primeira base, constituí-la no corte autorizado com leitura canônica conferida. Uma base inacessível exige recuperar a prova do escopo afetado.
2. Ler o estado atual no serviço e no adaptador vinculados. Conciliar em ordem causal as mudanças **posteriores à base** e até a revisão consultada. Incluir correções entre sessões e efeitos já aplicados na sessão aberta, seguindo recibos, ocorrências e provas do serviço. Confrontar o resultado esperado, inclusive efeitos não aditivos, com a leitura canônica do mesmo escopo. Preservar a base e a trilha comprovada quando houver divergência ou lacuna.
3. Quando o serviço fornecer log, recuperar o identificador estável vinculado à **mesma sessão, ficha e escopo**, com os limites do intervalo, e cruzar as entradas com as outras provas. Na abertura, criar ou vincular log somente se houver capacidade e autorização no contrato. Na retomada, reutilizar o vínculo e a base registrados. Uma ocorrência que aparece no recibo e no log conserva uma só identidade causal. Se o log for indisponível ou inexistente, usar as demais provas recuperáveis e indicar lacunas que afetem a conciliação.
4. No registro de abertura ou retomada já adotado pela campanha, referenciar o vínculo, a base, a revisão consultada e as provas das alterações e do log, quando houver. A ficha permanece proprietária do estado mecânico. A retomada é conferência. Correções e aceites seguem as autorizações de cada etapa, inclusive CP4, CP5 e a gravação final de CP10. Continuar o que for independente do escopo pendente. Para o adaptador do Site, verificar as capacidades efetivamente oferecidas. [Operação da ficha conectada](../../arbitragem-dnd35/references/ficha-site.md)

## Conferência auxiliar de revisões

Quando o serviço fornecer revisões numéricas e hashes nesse formato, o auxiliar local confere o encadeamento de referências já recuperadas e validadas. A seleção da consolidação, a prova de autorização e aplicação de cada efeito e o cotejo com a leitura canônica continuam a cargo das fontes acima.

```bash
python3 skills/arbitragem-dnd35/scripts/conferir_intervalo.py /caminho/evidencias.json
```

O JSON temporário recebe `binding` com o vínculo resolvido, `session_id` e, se disponível, `log_id`. Os objetos `base` e `current` carregam os metadados das leituras conferidas (`ficha_id`, `scope`, `revision`, `engine_hash`, `state_hash`). Em `effects`, cada alteração comprovada informa os mesmos `ficha_id` e `scope`, o `effect_id`, a referência `proof`, `base_revision`, `base_hash`, `revision` e `state_hash`. Em um efeito, `session_id` e `log_id` identificam uma entrada do log e precisam coincidir com o par vinculado. Uma referência incompleta ao log fica fora da conferência. Recibos já conferidos são aceitos sem esses campos. Usar a mesma identidade causal quando duas fontes provarem o mesmo efeito.

O resultado fornece a última revisão encadeada e os IDs dos efeitos considerados. `reconciliation_pending` indica a consulta necessária diante de lacuna, conflito ou prova insuficiente. Em ambiente somente com conectores, fazer a conferência pelas fontes e pelo contrato adotado, sem depender do auxiliar nem instituir um registro novo.
