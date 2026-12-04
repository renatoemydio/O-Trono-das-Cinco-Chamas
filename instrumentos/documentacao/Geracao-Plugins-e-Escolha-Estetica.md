# Geração dos plugins e escolha estética da campanha

**Gerador 5.4.0 — 02/12/2026.** Esta etapa produz pacotes próprios de Mestre e Ilustrador a partir das bases completas incorporadas ao Gerador. A estética é escolhida pelo jogador e gravada apenas na campanha. O procedimento não cria ou altera a ficha, não inicia sessão e não produz imagens por si.

## 1. Pergunta e definição particular

Durante a criação, perguntar expressamente:

> Qual padrão estético você quer para esta campanha?

Se o jogador já respondeu para esta campanha, recuperar a resposta e sua origem sem repeti-la. Pode ajudar com propostas concretas quando solicitado; proposta, silêncio e preferência de outra campanha não substituem a escolha. Uma delegação para sugerir uma direção não autoriza registrar um exemplo histórico como escolhido: apresentar a direção concreta e resolver a definição conforme o mandato recebido.

Guardar em `configuracao/perfil-campanha.json` a identidade da campanha, a resposta, sua origem e o estado da definição. A especificação visual fica em `configuracao/visual/CADERNO-ESTETICO.md`, dentro da mesma campanha. O modelo do Gerador permanece vazio. O registro local é a evidência disponível da resposta; o programa não comprova por si que uma pessoa efetivamente a pronunciou.

Converter a escolha em uma direção utilizável, com os campos pertinentes do Sistema Visual: técnica, acabamento, traço, cor, luz, suporte, materiais, referências, invariantes, variações e restrições realmente adotadas. Não transformar os 23 campos em um interrogatório: recuperar o que foi informado e perguntar apenas o que impede uma definição ou entrega concreta. Distinguir detalhes definidos, propostas e lacunas. Tanto o Mestre quanto o Ilustrador consultam esse mesmo caderno.

Sem resposta, manter a escolha pendente. A preparação narrativa independente pode continuar; o gerador de pacotes finais recusa essa pendência. Não selecionar automaticamente aquarela, fotografia, gravura, pintura digital ou qualquer outra estética.

## 2. Estrutura preservada do Sistema Visual

O [SV-2.0](../fontes-gerador/paginas/3fec6b4691e281cc914ce222f7e2f178.md) mantém classificação, 23 campos gerais, dez famílias, 43 perfis, levantamento das necessidades, pesquisa, produção, continuidade de identidade, cartografia, conferência, adoção e conservação. Seus campos estéticos são preenchidos conforme a campanha.

Requisitos de fidelidade, conhecimento do jogador, anatomia estabelecida, geometria, texto exato, escala e legibilidade continuam aplicáveis. Uma linguagem estilizada não pode modificar um fato ou tornar uma planta metricamente falsa. Cada entrega combina o padrão adotado com sua finalidade.

Naturalismo Aquarelado e demais exemplos antigos são recuperáveis como material histórico; sua presença não os transmite à campanha. As campanhas existentes mantêm seus instrumentos e estilos até uma revisão própria autorizada. A falta de imagem continua sem impedir, por si, a sessão; produção artística é uma operação separada.

## 3. Bases completas e especialização

As bases reutilizáveis ficam em:

- `integracoes/mestre-dnd-35/base/`;
- `integracoes/ilustrador-dnd-35/base/`.

Cada integração registra a procedência da base e sua versão. O diretório antigo `integracoes/mestre-dnd-35/candidato/` é uma referência parcial preservada; não é a base usada para gerar os plugins.

O gerador compõe dois pacotes completos, **Mestre — Nome da Campanha** e **Ilustrador — Nome da Campanha**, com seus próprios nomes técnicos e versões. A composição acontece na geração; não presume herança dinâmica, chamada automática de outro plugin ou disponibilidade de habilidades carregadas em outra conversa.

Cada pacote contém `campanha.json`: identidade, nome, repositório, ramo, função, fontes internas e versão da base. Uma habilidade de entrada orienta a leitura dessa vinculação antes da operação. O estado vivo permanece nos documentos e serviços da campanha, não é congelado nas instruções do pacote. Não oferecer troca ordinária de campanha ou estética durante o jogo; uma alteração expressa é manutenção com preservação de histórico.

Os pacotes novos preservam a integração GitHub da base. Quando o perfil confirmar o App da coleção, o pacote do Mestre usa esse App e traz `sheet_scope` com a instalação e o UUID da campanha. O App pode ser comum a várias campanhas. Para operar ficha ou Extras, o Mestre usa o escopo indicado e a autorização emitida pela coleção. Uma integração pendente requer a confirmação da conexão e a geração do vínculo.

## 4. Execução local

1. Criar a instância pelo `criar_esqueleto.py`, preservando o nome e a identidade de sua entrada operacional.
2. Confirmar o repositório e o ramo da campanha em `configuracao/entrada-operacional.json`. A validade sintática de um nome de repositório não prova acesso ou publicação remota.
3. Recuperar ou solicitar a escolha estética; registrar resposta e origem na própria instância.
4. Executar `ferramentas/gerador_campanhas/gerar_plugins.py` conforme seu `--help`. A entrada pode conter um perfil já adotado ou uma resposta expressamente fornecida. Em terminal interativo, a ausência da resposta produz a pergunta; sem interação disponível, o comando informa a pendência e não inventa resposta.
5. Conferir os dois diretórios de pacotes, os ZIPs e `plugins/manifesto-plugins.json`. O registro distingue conteúdo gerado de publicação e instalação. Repetir a mesma entrada deve reutilizar os mesmos resultados; conteúdo divergente preexistente exige conciliação, sem sobrescrita silenciosa.

O criador de esqueleto continua sendo um utilitário de rascunho, utilizável isoladamente. No pedido integral de criar uma campanha com seus plugins, quem executa deve completar a etapa de composição e a publicação disponível; não encerrar apenas por ter copiado o esqueleto.

## 5. Publicar e comprovar

Quando a criação autorizada da campanha incluir os plugins e houver ferramenta de criação disponível, enviar cada pacote privado pelo instrumento próprio. Usar exatamente os arquivos conferidos, preservar os retornos e registrar os IDs, versões, links e evidências em `plugins/publicacoes.json` da campanha, separado do manifesto de geração. Uma publicação incerta deve ser conciliada antes de repetir; um plugin já criado deve ser atualizado pela sua identidade, não recriado.

A publicação na conta, a conexão das dependências e a disponibilidade na conversa são estados diferentes. Os campos `published` e `installed` do manifesto descrevem somente a operação local que gerou os arquivos; não consultam nem substituem o registro posterior de publicação. Conferir os componentes retornados e, quando possível, fazer uma consulta somente leitura às fontes daquela campanha. Se a plataforma exigir instalação, conexão ou nova conversa, informar somente essa pendência concreta. Não afirmar uso demonstrado por ter gerado ou salvo um ZIP.

Os programas locais não usam rede, não criam repositórios remotos e não instalam plugins por conta própria. A IA executora coordena as ferramentas disponíveis sob o pedido do usuário. Criar o pacote específico não muda o plugin geral nem uma campanha existente.

## 6. Atualização e limites

Uma correção comum pode ser incorporada à base versionada e depois reaplicada deliberadamente aos pacotes específicos. Preservar a escolha estética, os vínculos, as regras e os dados da campanha. Atualizar o Gerador não atualiza silenciosamente seus descendentes.

Esta etapa deixa a ficha, seu site, seus motores e os personagens como estão. Os recursos mecânicos já presentes na base do Mestre são conservados sem alteração; operação real depende do serviço e do contrato efetivamente ligados à campanha. Testes de geração e releitura de pacotes não comprovam qualidade narrativa, fidelidade de imagens futuras ou comportamento em partida real.
