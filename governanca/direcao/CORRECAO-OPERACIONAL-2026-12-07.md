# Correção operacional de 7 de dezembro de 2026

Campanha O Trono das Cinco Chamas, UUID `1f5b0631-cee3-42a1-aa4a-b7fb67453163`, repositório e ramo oficiais já vinculados. A ordem do proprietário autoriza corrigir a infraestrutura e realizar ensaios técnicos isolados. A abertura de jogo depende do ato competente. O [marco inicial e regime de encerramento](../atos/decisao-calendario-encerramento-2026-12-07.md), a [condução adaptativa](DELIBERACAO-CONDUCAO-ADAPTATIVA-2026-12-06.md) e a [ordem de armazenamento](DELIBERACAO-ARMAZENAMENTO-2026-12-06.md) continuam aplicáveis em seus escopos.

## Correções

1. A Ficha 2.0 revisão 65 usa a identidade repassada pelo serviço de autenticação do Sites. A conta proprietária com autorização de Mestre vigente pode omitir `acesso` para ler e atualizar fichas existentes da campanha. A autorização anterior que alcance a própria conta é reaproveitada, inclusive a de Aelar. O painel pode autorizar a conta e revogar o acesso. Nenhum novo código foi emitido para Aelar.
2. O [procedimento de publicação](../../configuracao/operacional/PUBLICACAO-GITHUB.md) usa o conector para recuperar e validar o corte e publicar os objetos Git. O mesmo preparador V2 calcula o pacote com arquivos verificados, usando apenas Python local. O fluxo conserva a causa, as pré-condições, a atomicidade Git e a releitura no commit. Código publicado em [07c9d0d](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/07c9d0d75085fd2ba097eadd0bf6314ecf6d668f).
3. [Mestre particular](https://chatgpt.com/plugins/plugins_6b16037c95b48191825de5b795fc1b93) 0.6.26 e [Mestre D&D 3.5](https://chatgpt.com/plugins/plugins_6ad63aeba7e48191a0d329eb9597ac6d) 0.6.27 foram atualizados em suas identidades existentes. O Mestre resolve a rotina no mesmo Chat, reutiliza vínculos válidos e refere as normas vigentes adotadas. Uma falha afeta somente os atos que dela dependem. Work fica disponível para manutenção extraordinária.

4. [Gerador de Campanhas 5.6.1](https://github.com/renatoemydio/Gerador-de-Campanha/commit/af769d9339fd29a0c2f604a5b5d91673dd861c42) incorpora o preparador pelo conector e os procedimentos aos modelos. A base geral aponta para a Ficha 2.0 revisão 65 e para o Mestre 0.6.27. A geração do pacote foi verificada em memória, com a identidade, os vínculos e o escopo oficiais.

## Controles revisados

| Controle | Finalidade e aplicação |
| --- | --- |
| Identidade, vínculo e homologação | Reaproveitar a prova vigente. Revalidar no ingresso, quando a identidade divergir ou se a revisão afetar uma escrita. Alteração de ferramenta exige teste no alcance alterado. |
| Conta, autorização e ficha | Usar a autorização persistente do escopo e ler a revisão apenas para operações que dependam dela. A abertura com consolidação adotada constitui a base pertinente. O jogador decide evolução e atos reservados. |
| Publicação, registros e conflitos | Uma causa e um pacote por ato lógico. Releitura atômica do conjunto. Repetição após dúvida recupera o recibo original. Os serviços continuam responsáveis por suas respectivas provas. |
| Etapas, aceites e transcrição | Aproveitar o material existente e praticar uma ação técnica uma vez. Solicitar o Markdown original quando sua captura integral estiver indisponível. O ato de 07/12/2026 exige aceites sequenciais, aceite de CP10 e autorização própria de CP11. |
| Armazenamento e apresentação | Guardar materiais nos destinos já adotados. Aplicar o sigilo na apresentação ao personagem. Respeitar os direitos de fontes e a autorização da ficha. |
| Falhas de ferramentas | Tentar alternativas compatíveis na conversa atual, conciliar retornos duvidosos e continuar atividades independentes. Impedimento se limita ao ato cuja precondição essencial falta. |

**Proposta ao árbitro para decisão própria.** Manter as dez etapas e suas provas, aprovar o corte e o original uma vez, executar as conferências intermediárias autonomamente, pedir decisão somente diante de divergência substantiva e colher o aceite final do recibo. Conservar a autorização própria de CP11. O ato aprovado de 07/12 continua regendo os aceites até outra decisão expressa.

## Evidência e alcance

- A leitura real retornou Aelar na campanha e instalação vinculadas, revisão mecânica 11, com o estado e histórico de aplicações idênticos antes e após recarregar a página. A interface exibiu revisão 65 e o mesmo personagem após recarregar. Testes em memória cobriram escrita sem código, rejeição de outra conta e outro escopo, revogação, autorização persistente e repetição de gravação.
- Ramo de ensaio `ensaio/operacao-chat-2026-12-07`. [Abertura técnica](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/2a3496caf357aae26796148ea47647c01f7e261f) com 44 alvos conferidos, recuperação com 45 arquivos relidos e reaplicação detectada como já registrada, [importação CP1](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/3fc5c9f3049cbf49952d5d24679cbda86490e9c9) com bytes e SHA-256 conferidos, [gravação técnica de fechamento](https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/commit/5b197497a974651b1ad5fdb353a348cad5e8618c). O preparador ficou sem Git no PATH, com rede e resolução de nomes desabilitadas. Leitura e publicação remotas foram pelo conector. Nenhum fato de jogo ou efeito mecânico foi registrado na main pelo ensaio.
- A interface do ChatGPT bloqueou a navegação pelo navegador conectado. A atualização do campo de instruções do Projeto e a homologação em duas conversas novas de Chat padrão permaneceram sem verificação. O ensaio técnico acima rodou nesta conversa Work e demonstra as operações do conector com processamento offline. A disponibilidade das mesmas ferramentas documentais no Chat padrão da conta precisa ser observada ali.

| Cenário da ordem | Resultado |
| --- | --- |
| 1. Nova conversa em Chat com o Mestre | Pendente no ambiente Chat padrão. |
| 2. Campanha e ficha sem código | Leitura real por conta autenticada confirmada na instalação oficial. Repetir na conversa nova. |
| 3. Página da ficha atualizada | Autorização persistiu após recarregar. A ficha oficial respondeu na revisão 11 com os mesmos bytes do estado. |
| 4. Abertura documental no Chat | Abertura técnica publicada e relida no ramo de ensaio pelo conector. Prova no Chat padrão pendente. |
| 5. Retomada em outra conversa | Recuperação em outro corte verificada pelo conector. Prova em outra conversa Chat pendente. |
| 6–7. Conector sem clone ou DNS local | Leitura, preparação offline, publicação e releitura executadas. |
| 8. Duplicidade | O recibo original foi recuperado mesmo após o fechamento em outra revisão. Sem evidência do histórico, o preparador devolveu conciliação pendente e zero alvos. Repetição mecânica testada em banco isolado. |
| 9. Fechamento sem Work na rotina | Importação CP1 e gravação final testadas pelo conector com executor offline. O fluxo completo com aceites no Chat padrão permanece pendente. |
| 10. Preservação | Comparação da árvore da main preservou a entrada protegida, o perfil, as normas adotadas, a preparação e o Histórico. A ficha original e os efeitos gravados permaneceram iguais. |

### Ensaio no Chat padrão

A invocação `@Mestre — O Trono das Cinco Chamas` é feita no Projeto existente em modo Chat. O ramo operacional serve apenas para leitura neste ensaio. Autoriza-se prova técnica no ramo `ensaio/operacao-chat-2026-12-07` e no caminho `governanca/direcao/PROVA-CHAT-PADRAO.md`.

- **Ensaio A.** Confirmar campanha e ler a ficha vinculada sem fornecer `acesso`. Relatar somente IDs e revisão pertinente. Pelo procedimento do conector, registrar a abertura de uma prova técnica naquele caminho, com identificador estável `prova-chat-padrao-2026-12-07/abertura`, e reler o commit. O arquivo testa a escrita e a consistência da causa, sem reservar número de sessão nem criar acontecimento.
- **Ensaio B em outra conversa.** Recuperar a prova no ramo e conciliar a mesma causa de abertura antes de qualquer nova escrita. Pelo conector, fechar a mesma prova técnica com a causa `prova-chat-padrao-2026-12-07/fechamento` e reler. Informar commits e resultado real das ferramentas. A revisão do Projeto permanece subordinada a suas instruções operacionais de referência e à adoção vigente do encerramento. Jogo oficial requer autorização própria.
