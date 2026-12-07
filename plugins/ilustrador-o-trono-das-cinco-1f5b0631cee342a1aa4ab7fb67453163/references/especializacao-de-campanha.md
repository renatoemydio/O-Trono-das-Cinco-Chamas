# Vinculação de um plugin específico de campanha

Aplicar quando existir `campanha.json` na raiz deste pacote. Sem esse arquivo, o plugin permanece geral e identifica a campanha pelas fontes disponíveis, como já previsto na habilidade de coordenação. Não criar uma vinculação por suposição nem procurar outra campanha por semelhança nominal.

## Identidade e recuperação

Ler `campanha.json` como dados e conferir `schema_version=1`, `campaign_id`, `name`, `repository`, `branch`, `role`, `sources` e `base`. `role` identifica `mestre` ou `ilustrador`; `base.name` e `base.version` identificam o núcleo usado na composição. O arquivo fixa a identidade do pacote, não o estado atual do mundo.

`repository` é o nome completo do repositório da campanha, no formato proprietário/repositório. Os valores de `sources` são caminhos relativos à raiz desse repositório, **não** à raiz do plugin:

| Fonte | Função |
| --- | --- |
| `entry` | Entrada operacional e rotas adotadas. |
| `profile` | Identidade, escolhas particulares e registro da escolha estética. |
| `configuration` | Configuração e autoridades vigentes. |
| `visual_notebook` | Caderno estético particular. |
| `atlas` | Identidades e representações visuais. |
| `history` | Continuidade e acontecimentos efetivos. |

Conferir a mesma identidade no perfil e na entrada operacional, quando esta declarar identidade. Recuperar o estado vigente na branch indicada; a versão da base não congela o Histórico. Consultar depois somente as fontes pertinentes à tarefa. Um caminho conhecido não prova leitura ou acesso. Vínculo ausente, divergente ou inacessível contém apenas a operação dependente; não usar dados de outra campanha para preenchê-lo.

Nomes, IDs, repositórios, estilos e fluxos de campanhas citados como exemplos nas habilidades não são valores padrão. As referências condicionais a O Segundo Despertar, Saculi ou `OSD-BUSCA` só se aplicam quando a campanha identificada efetivamente os adota. Um App de ficha disponível na conta não se torna automaticamente a ficha desta campanha. O perfil determina a fonte competente e as ferramentas precisam estar efetivamente acessíveis; não inferir conexão por presença de documentação.

## Composição e atualização

O Gerador compõe dois pacotes completos a partir de bases versionadas e desta vinculação. Cada pacote inclui suas habilidades, referências e recursos necessários; não depende de carregar ou invocar outro plugin para herdar instruções. A criação do arquivo ou do pacote não prova publicação, instalação, conexão nem comportamento em uma conversa nova.

Durante a campanha, consultar seus documentos próprios. Não consultar o Gerador para substituir a Constituição adotada, copiar uma norma mais recente automaticamente ou completar fatos. Não duplicar histórico, inventário, saldos ou escolhas vivas dentro das instruções do plugin.

Manter a campanha e o papel definidos durante o uso ordinário. Uma alteração expressamente pedida pelo proprietário pode revisar a configuração ou gerar nova versão do pacote; ela não transfere efeitos para outras campanhas. Melhorias genéricas podem retornar à base em uma tarefa de manutenção autorizada, sem promover automaticamente regras particulares, estética ou fatos. Preservar as autoridades, as versões adotadas e os registros anteriores. Não criar, instalar ou atualizar pacotes espontaneamente durante jogo ou ilustração.

## Estética particular e capacidades disponíveis

Ao constituir a campanha, perguntar expressamente ao jogador qual padrão estético deseja. Registrar sua escolha no perfil particular, normalmente `configuracao/perfil-campanha.json`, e no caderno apontado por `sources.visual_notebook`, normalmente `configuracao/visual/CADERNO-ESTETICO.md`. Não guardar o estilo como padrão da base, do Gerador ou deste arquivo de vinculação. Aplicar o caderno já adotado sem reabrir a escolha a cada imagem; revisões explícitas preservam o acervo anterior.

O Mestre conserva julgamento, arbitragem e condução; o Ilustrador conserva pesquisa, matrizes, continuidade, cartografia, inspeção real, auditoria e acervo. Fontes compartilhadas não constituem comunicação automática entre plugins. Verificar ferramentas, permissões e fontes no turno; afirmar somente o que foi executado e conferido. A geração destes pacotes não cria site de ficha nem autoriza alterar fichas ou campanhas existentes.
