# Ilustrador D&D 3.5 — 1.0.2

Plugin **privado** especializado em representação visual de campanhas criadas pelo Gerador de Campanhas D&D 3.5. Reúne nove habilidades: coordenação visual, direção artística, pesquisa/curadoria, produção de ilustrações, continuidade visual, cartografia, cartografia tática, auditoria e gestão de acervo.

## Pacotes específicos e escolha estética

O Gerador pode compor este núcleo em um pacote completo com `campanha.json` na raiz, vinculando identidade, papel, fontes e versão da base. Aplicar [especialização de campanha](references/especializacao-de-campanha.md) antes do trabalho visual nesse caso. Sem o arquivo, conservar o funcionamento geral; não pressupor herança dinâmica ou acesso a outro plugin.

Ao constituir uma campanha, perguntar expressamente ao jogador qual padrão estético deseja. A escolha é registrada no perfil e no caderno particulares, nunca como padrão do Gerador ou desta base. Durante a produção, aplicar o caderno vigente sem reabrir a escolha a cada imagem. Pesquisa, matrizes, continuidade, cartografia, inspeção, auditoria e acervo continuam obrigatórios conforme o regime adotado. A geração do pacote não cria ficha nem altera campanhas existentes.

## Princípios invariáveis

- **Neutralidade estética do plugin:** estilo vem da Configuração e do caderno estético *adotados na campanha específica*. Nenhuma estética é padrão intrínseco. Em campanhas cujo caderno adotado é Naturalismo Aquarelado, ele é aplicado por determinação local, não por imposição deste plugin.
- **Autoridade do Atlas:** as imagens não criam fatos canônicos. O Mestre mantém julgamento, condução e responsabilidade; o Ilustrador é especialista técnico.
- **Autossuficiência:** consultar documentação interna da campanha já gerada; o Gerador não é requisito durante o jogo.
- **Ferramentas condicionais:** repositório documental adotado via dependência de app verificada; geração/edição de imagens, web/pesquisa e Drive somente quando efetivamente disponíveis e operacionais. Não há servidor MCP novo.
- **Sem coordenação automática entre plugins:** usar fontes compartilhadas, não invocação interna presumida.

## Estrutura

- `skills/coordenacao-visual/SKILL.md`
- `skills/direcao-artistica/SKILL.md`
- `skills/pesquisa-curadoria/SKILL.md`
- `skills/producao-artistica/SKILL.md`
- `skills/continuidade-visual/SKILL.md`
- `skills/cartografia/SKILL.md`
- `skills/cartografia-tatica/SKILL.md`
- `skills/auditoria-visual/SKILL.md`
- `skills/gestao-acervo/SKILL.md`
- `references/contrato-de-entrega.md`
- `references/testes-de-aceite.md`

## Identificação e não-homologação

A versão 1.0.2 acrescenta a vinculação dos pacotes específicos e a escolha estética expressa, preservando o desenho técnico anterior. Não certifica integração ponta a ponta, geração visual, armazenamento, captura de segredos ou comunicação entre plugins. Validar esses aspectos nos testes de aceite. Sem operação verificada, fornecer relatório pendente, não sucesso fictício.

Fontes modelares consultadas: Gerador de Campanhas no repositório documental adotado e Anexo operacional SRVC (19/10/2026). Esses documentos **não são codificados como estilos universais**, e a autoridade vigente permanece no corpus **particular** de cada campanha.
