# Registro individual de produção e retomada — modelo

Não preencher antes da reserva real. Criar REGISTRO.md em preparacao/producao/unidades/<ID>/ somente na unidade liberada, com o caminho exclusivo e a reserva registrados na fila. Não emitir ID canônico.

## Identificação
Campanha/UUID; ID de trabalho e sublote; número/ID da reserva; responsável designado; escopo e produto; autorização e data; revisão-base confirmada; versão Gerador 5.6.0 e método 7.2; referências de mandato, fila e fontes.

## Estado e cobertura
Estado real (reservado, em produção, entregue, parcial ou bloqueado), último corte recuperado, fontes efetivamente acessadas com edição, revisão, página/trecho e acesso; fontes apenas localizadas; limites de cobertura e escopo não executado. Distinguir referência, leitura, adaptação proposta e fato. Não gravar transcrição inventada ou estado mecânico privado.

## Checkpoint e produtos
Para cada entrega: caminho, descrição, fonte/revisão, critério satisfeito ou lacuna, resultado de verificação e commit recuperável. Referenciar o commit anterior quando houver autorreferência; o retorno da publicação identifica o commit deste registro. Listar arquivos e prefixo autorizado. Preservar checkpoints anteriores no Git. Se a resposta de escrita for incerta, verificar causa/reserva e destino antes de repetir.

## Decisões e dependências
Propostas e pressupostos (não decisões humanas), conflitos semânticos, dependências de outros IDs de trabalho e de proprietários canônicos, partes independentes concluídas, pendências e responsável pela resolução. Se exigir decisão humana, indicar questão mínima; não usar o jogador como transportador de relatórios nem exigir intervenção para Git. Nunca emitir códigos ou consolidar fatos comuns sem ordem própria.

## Próximo passo e integração
Próximo recorte concreto, fonte, estado e condições de retomada; indicação de entrega para integração, critérios e revisão. Identificar somente quando o integrador confirmar o resultado real, sem promover a entrega a fato por si. O produtor não muda fila central nem estado de jogo.

Retorno breve à direção: ID, reserva, estado, commit publicado (se houver), link do registro e bloqueios. Não revelar bastidores narrativos desnecessários.
