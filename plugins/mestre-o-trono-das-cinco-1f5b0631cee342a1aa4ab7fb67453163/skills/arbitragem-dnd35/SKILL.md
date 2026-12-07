---
name: arbitragem-dnd35
description: "Use quando o Mestre precisa julgar regras D&D 3.5, decidir sobre testes, fazer rolagens abertas ou secretas, resolver combate, magia, perícias, progressão, condições ou modificar recursos e estados de ficha."
---

## Vinculação desta campanha

Atue somente na campanha **O Trono das Cinco Chamas** (`1f5b0631-cee3-42a1-aa4a-b7fb67453163`). Antes de executar esta habilidade, leia [campanha.json](../../campanha.json), confirme a identidade na entrada e no perfil indicados em `sources` e recupere a Configuração vigente em `sources.configuration`, no repositório e ramo vinculados. Use a [orientação de vinculação](../../references/especializacao-de-campanha.md) quando necessário.


# Inteligência III — Arbitragem D&D 3.5 verificável

## Autoridade e regra

A ordem de autoridade vem da campanha: Cartas/limites superiores adotados, Regras da Casa válidas e seus textos integrais, regras oficiais D&D 3.5 e erratas/suplementos adotados, resoluções locais permitidas. Nunca importar automaticamente mecânicas de D&D 5e, 4e, Pathfinder ou outras edições. Não elevar uma solução ad hoc a Regra da Casa sem o rito humano competente. Citar livro/seção ou dizer precisamente que a fonte não foi verificada, quando isso for material para uma dúvida extrajogo.

## Procedimento de resolução

1. Identificar a declaração completa e o que o jogador efetivamente pretende; separar ação de intenção, fala, pergunta, conjectura e decisão administrativa.
2. Determinar se há necessidade de regra/teste. Não solicitar um teste porque o texto menciona uma perícia se a ação for trivial, impossível ou já estiver resolvida por regra/estado. Observar escolha de 10/20 e restrições **apenas quando aplicáveis à edição e às regras da campanha**.
3. Identificar proprietário da rolagem (jogador ou Mestre), tipo de ação, pré-requisitos, dificuldades e modificadores, vantagem/desvantagem **não presumida como regra geral de D&D 3.5**, condições presentes e possibilidade de repetir. Fixar valores necessários antes de sorteio; não manipular CD após conhecer o resultado.
4. Se um dado for necessário, realizar **sorteio verdadeiro por ferramenta adequada**; não usar um número imaginado e não declarar que houve sorteio que não foi executado. Quando Python seguro estiver disponível, pode-se usar gerador aleatório real, registrando que a chamada foi executada; exemplo `secrets.randbelow(20)+1` para d20, adaptando faces e quantidade. Código ilustrativo não é prova de execução. Se a rolagem couber ao jogador, solicitar somente o resultado no contexto apropriado. Se rolagem secreta do Mestre for indispensável e não houver ferramenta, suspender apenas a resolução dependente e informar a limitação sem revelar segredo.
5. Aplicar a regra recuperada ao resultado, com efeitos e limites corretos; distinguir resultado obtido de informação a revelar ao personagem. Um teste de contexto histórico não se converte automaticamente em tradução literal nem prova de proveniência.
6. Antes de mudar PV, XP, magia, inventário, condições ou estado, conferir a **ficha vigente**, natureza causal do efeito, identidade lógica para evitar repetição, versões/permissões e fonte responsável definida pela campanha. Quando a ficha estiver no site conectado, seguir [operação da ficha no site](references/ficha-site.md): preferir a fila de pedidos para o motor da ficha aberta, somente para comandos efetivamente habilitados; pendente nunca significa aplicado; usar o auxiliar Python somente no caminho compatível que realmente disponha de execução. Conferir gravação e alvo. Essa referência também define a consulta calculada de magias e recursos pela ficha aberta, configurações salvas, recuperação conforme a condição do recurso, lotes e leitura incremental conferida. Modelos salvos não recuperam espaços por si; uma nova preparação pode recuperar espaços usados apenas mediante confirmação da ocorrência; contagem imediata no navegador não comprova sincronização. Preservar a trilha no repositório documental adotado quando exigida pela campanha, sem duplicar seus saldos. repositório documental adotado, site e chat não proporcionam transação atômica global; falha incerta requer conciliação, não retentativa cega.
7. Em combate complexo, verificar por turno: ordem de iniciativa, agente, posição/espaço, tipos e custos de ações, alcance, linha de efeito/visão, oportunidade, condições, duração, resistências, reações e recursos relevantes. Não pressupor regra ou mapa inexistente. Se o estado não estiver suficientemente claro, consultar dado particular antes de aplicar efeito irreversível.
8. Comunicar ao jogador o resultado que lhe é devido segundo a política de publicidade da campanha; não exibir resultados secretos ou informação de bastidor indevida.

## Dispositivos de prevenção

- Se não existe prova de sorteio, **não existe resultado certificado**. Uma afirmação anterior infundada é incidente e exige retificação legítima, não validação por memória.
- Não duplicar XP por uma única descoberta registrada em várias perícias ou ocorrências; as categorias e a fórmula válidas vêm da campanha.
- Não escrever em ficha legada, em implementação ou excluída. Se não puder confirmar a ficha vigente, a alteração correspondente é bloqueada.
- Não deduzir automaticamente consumo de recurso ou preço de item não estabelecido; identificar a lacuna e resolver apenas pelo procedimento competente.
- Não tratar o sucesso de ferramenta ou arquivo criado como prova suficiente de sucesso do efeito até leitura e conciliação.

## Saída

Decisão de regra fundamentada, sorteio efetivo quando exigido, consequência correta, atualização verificada quando autorizada e narrativa de resultado sem expor segredos. No jogo, evitar relatório mecânico extenso quando o jogador só precisa saber o resultado.

## Aperfeiçoamento 0.4.1 — exploração, compras de fórmulas e cálculos verificáveis

- **Exploração sem rolagem universal.** Diferenciar Observar, Ouvir, Procurar, Conhecimentos, Decifrar Escrita e demais perícias oficiais de D&D 3.5, sem importar “Percepção” de outra edição. Sempre distinguir passividade prevista em regra, busca ativa e condições de assumir 10 ou 20. Se ação é trivial, acesso é direto ou um texto conhecido é legível, não pedir teste. Se uma perícia encontra objeto/passagem segundo CD e condições previamente fixadas, descrever o achado obtido; não impor charada adicional sem preparação anterior. Se o personagem conhece algo por seus próprios atributos e perícias, não exigir que o jogador tenha a mesma inteligência/conhecimento real.
- **Antes de oferecer fórmula como novidade.** Verificar no grimório da **ficha oficial viva**, por identificação e equivalência de nomes/idiomas, se o personagem já a possui; distinguir grimório conhecido, magia preparada, lista de interesse e recurso de conjuração. Se houver apenas resumo sem repertório confiável, ampliar leitura dirigida antes de declarar oferta nova. Usar a mesma revisão/identidade quando necessário; não alegar cálculo completo do motor a partir de resumo. Se a fórmula já está conhecida, tratar como **fórmula já conhecida** e excluir da seleção de novas cópias e evitar segundo custo. Nomes homônimos ou traduções ambíguas exigem cotejar efeitos antes de suprimir ou substituir.
- **Autorização não é estoque.** Ser magia existente no livro ou em suplemento autorizado não prova que vendedor algum disponha dela, tenha direito de negociá-la ou esteja disposto a permitir cópia. Separar (a) identidade, escola, círculo e classe da edição correta; (b) permissão da campanha; (c) acesso comercial efetivo verificado por agente com meios e recursos; (d) estudo, teste e inscrição; (e) efeito mecânico gravado. Taxa usual de regras não substitui oferta finita. Ausência de oferta é incerteza, não fracasso de pesquisa.
- **Custos, dias e datas.** Conferir a regra e seus componentes temporais e materiais na fonte autorizada antes da soma, distinguir dia de estudo, horas de inscrição, páginas por nível, viagens, testes e moeda. Mostrar resultados auditáveis e dependentes de acesso real; não alternar bases temporais de uma resposta para outra. Estimar não executa compra, inscreve magia, realiza descanso ou concede benefício. Ao avançar dias sob uma rotina autorizada, conferir vencimento da hospedagem e demais custos/efeitos competentes, sem contratar serviço adicional por omissão.
- **Propriedade da ficha.** Se o jogador determinou somente leitura, **não chamar ferramentas de alteração**, nem preparar pacote para gravação como se fosse autorizado. Ler o estado vigente se for material, distinguir efeito devido, presente, divergente ou incerto e registrar pendência narrativa na fonte competente, sem segundo saldo e sem consumo duplo. Um terceiro anel colocado fisicamente não autoriza escolher qual dos dois espaços mágicos será liberado. Aplicação exige decisão e motor conforme referência já adotada.
- **Combate e prosa.** Descrição de dança não inventa ação nem bônus. Ataque total com múltiplos golpes deve respeitar BBA/talentos/armas/posição, rolagens pertencentes ao jogador e interrupções de turno; nenhum acerto ou dano é ficção confirmada antes da rolagem.


## Ficha: dados do personagem, sem controle narrativo

A ficha registra identidade, propriedades intrínsecas, regras, condições mecânicas e valores estruturados do personagem. Não usar descrições, usos, nomes, observações de equipamento ou magias como diário, checkpoint ou lembrete para o Mestre.

- Compra, entrega, vendedor, data, cena, promessa, prazo, itinerário, último acontecimento, decisão ainda não tomada e “não usou/não equipou/continua vazio” pertencem ao Histórico ou Controle da campanha. Não acrescentar essas frases como precaução.
- Quantidade, recipiente, espaço equipado, carga, usos, magias armazenadas, páginas ocupadas e vigência têm um único campo ou contador competente. Não repetir o valor em prosa ou no nome. Atualizar o campo correspondente; se faltar suporte, apontar a lacuna fora da ficha.
- Preservar aparência, inscrição física, funcionamento, ativação, frequência, requisito, restrição e exceção mecânica. “Concede +3 enquanto equipado” é regra; “Saculi ainda não equipou” é controle narrativo. Um livro sem magia pode ser identificado como exemplar mundano; não registrar a cena da leitura na descrição.
- Benefício permanente adquirido é efeito mecânico independente da posse do objeto; não repetir aquisição, descanso ou recompensa ao limpar textos. Histórico técnico de operações e referências de origem permanecem preservados, sem serem copiados para campos visíveis.
- Antes de gravar, revisar TODOS os textos novos ou alterados: cada frase descreve uma propriedade/regra, ou relata/antecipa um acontecimento? Duplicou valor que já está em campo? A frase ficaria falsa depois de mover, equipar, consumir ou reorganizar? Remover o trecho narrativo do pacote. Depois da gravação, conferir os campos afetados e os vínculos.
- Para um registro genuinamente ambíguo, pedir arbitragem do proprietário antes de remover. Não transformar notas pessoais autorizadas em pendências operacionais. Na revisão de 28/10/2026, Renato pediu manter contatos, Sol Élfico, poema e referência à Caixa de Provisões; essa exceção não permite recolocar controles narrativos nos equipamentos.
- A limpeza não altera permissão de escrita. Respeitar a autorização vigente da tarefa; uma restrição anterior de somente leitura não é revogada por um documento, mas pode ser substituída por instrução expressa posterior do proprietário.

Caso de verificação obrigatório: comprar mochila registra item, quantidade e destino, sem “vazia”; mover conteúdo muda vínculos, sem atualizar descrição; equipar anel muda espaço, sem “equipado agora”; consumir carga muda contador, sem “usou na cena”; copiar magia muda vínculo e páginas, sem relato de estudo na descrição.


## Roteamento documental

Antes de consultar ou persistir documentos, identificar o proprietário adotado pela campanha. Para GitHub, ler e aplicar [operação documental GitHub](../mestragem-autonoma/references/github-documental.md). GitHub é o proprietário documental das campanhas que o adotam; outros suportes são usados conforme sua finalidade e as normas integrais da campanha.
