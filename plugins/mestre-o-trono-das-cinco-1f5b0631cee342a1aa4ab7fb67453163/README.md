# Mestre D&D 3.5 — SIM

Plugin privado, versão 0.6.25. Compõe **habilidades de mestragem**, não um novo Gerador nem um repositório de campanha.

## Pacotes específicos de campanha

Esta versão pode ser composta pelo Gerador em um pacote completo, com `campanha.json` na raiz vinculando identidade, papel, fontes e versão da base. Aplicar [especialização de campanha](references/especializacao-de-campanha.md) antes da condução nesse caso. Sem o arquivo, conservar o funcionamento geral. Não há herança dinâmica de outro plugin, troca ordinária de campanha nem migração automática de regras particulares.

O pacote específico consulta os documentos vivos da campanha; não incorpora seu Histórico ou seus saldos como instruções. A estética é perguntada ao jogador e registrada somente na campanha. Criar o pacote não demonstra instalação, conexão, coordenação entre plugins ou disponibilidade de ferramentas. A composição não cria uma ficha nem modifica fichas e campanhas existentes; os vínculos e a compatibilidade da ficha precisam ser explicitamente configurados e verificados quando essa etapa for autorizada. As notas de integração abaixo descrevem os mecanismos preservados do núcleo e não homologam automaticamente uma nova campanha.

## Estrutura

- `mestragem-autonoma`: coordenação, preparo, início/retomada e fechamento sem duplicação documental.
- `julgamento-causal`: causalidade, verdade, identidade, classe A/B/C e prudência na improvisação.
- `agencia-de-agentes`: NPCs, facções, tarefas e continuidade independente.
- `arbitragem-dnd35`: regras oficiais, Regras da Casa, rolagens e operações verificáveis.
- `expressao-em-cena`: condução narrativa, ritmo e limites de divulgação, SRVC.
- `validacao-de-mestragem`: auditoria adversarial e comparação E01–E18.

## Dependências

Referencia a conexão GitHub existente e a conexão técnica do site da ficha via `.app.json`. O servidor MCP permanece no próprio Site; este pacote não cria outro servidor. As operações da ficha utilizam a mesma distribuição do motor Python publicada no navegador, incluída em `skills/arbitragem-dnd35/assets/regras.zip`. No Chat, somente comandos anunciados em integration.actions — incluindo vida, magias e recursos quando habilitados — podem ser enviados pela fila autenticada do Site; aplicar a referência ficha-site.md vigente. A ficha deve estar aberta, visível e com “Receber pedidos do Mestre” ativado; pode estar em outro aparelho, na mesma conta. O motor original no navegador processa e grava o efeito. O Chat não precisa executar Python nem contratar serviço externo. Outros comandos continuam usando o auxiliar Python local e a ferramenta autenticada existente.

## Compatibilidade da ficha

Motor idêntico ao publicado na ficha oficial. Reconhece configurações salvas de preparação de magias, recuperação de usos sem pedir motivo ao jogador e comandos rápidos em lote. O auxiliar reúne partes da mesma revisão e pode atualizar uma cópia local por leitura incremental autenticada, conferindo assinaturas antes de calcular. Nenhuma previsão local ou sincronização pendente é tratada como gravação confirmada.

## Limites

A criação deste pacote não certifica funcionamento de `@Mestre D&D 3.5` no Projeto, ferramentas repositório documental adotado disponíveis simultaneamente, gravação segura, sorteios, captura automática de conversas ou operação no Android. Validar os pontos antes de declarar o plugin homologado.

A fonte de cada componente continua definida pela campanha: ficha e saldos podem estar no site, enquanto narrativa, preparação e processos permanecem no repositório documental adotado; o Gerador não é dependência de execução. Segredos não são exibidos automaticamente apenas porque o proprietário pode acessá-los.

## Revisão narrativa 0.4.1

Aprimora, sem modificar o motor da ficha: conhecimento situado de NPCs; divulgação proporcional do que eles efetivamente sabem; diferenciação de textura, consequência e segredo; livre exploração sem pistas retroativas; integração de perícias da edição 3.5; interpretação fiel de fala ditada; economia de consultas e de prosa; deduplicação de fórmulas já conhecidas; processos externos com e sem prazo público; e respeito à separação entre imagem e narração.

Os ensaios estruturais e cenários adversariais em `skills/validacao-de-mestragem/references/ensaios-narrativos.md` são especificação e verificação documental. A mestragem narrativa em nova versão exige ensaio real posterior; aprovação de arquivos não equivale a homologação de execução.

## Integração 0.5.0 — pedidos pelo Chat

Conserva todas as melhorias narrativas 0.4.1. Pedidos possuem identidade estável, revisão e assinatura da base, conferência do motor e recibo. Estados pendente ou em processamento não significam gravação; conflitos exigem nova leitura. O prazo para começar é de cinco minutos. Mudanças apenas de layout não alteram esse contrato. A cópia publicada foi testada por Chat comum e em comunicação com o Opera de outro aparelho; dano, cura, repetição sem duplicação e persistência foram verificados. O proprietário aprovou a velocidade percebida em seu uso. Isso não é um benchmark quantitativo nem uma garantia de ausência de todo erro; Android/iOS não foi testado diretamente.
