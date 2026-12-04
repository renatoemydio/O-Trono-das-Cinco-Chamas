# Controle

Cinco cadastros lógicos: fila de numeração; Registro de IDs v2; Operações e Efeitos; Vínculos e Referências; Pendências e Conciliação. A inicialização cria bancos vazios e filas sem emitir IDs. Os arquivos de índice e catálogo são derivados; dados mecânicos permanecem na ficha proprietária.

O manifesto `identidades/registro.json` roteia fragmentos; `identidades/registros.json` é somente descritor. O espaço de nomes `rpg.*` implementa uma adaptação genérica do contrato particionado v2, não leitura automática de dados de outra campanha. Conferir tamanhos, hashes, identidade e commit; alterações documentais são preparadas localmente por ferramenta, sem publicar, conceder aceite ou executar efeito.

Antes de publicar, validar pacote, identidade, causa, autorização e base; atualizar ref com proteção de concorrência e reler. Resposta perdida exige conciliação. Consultar [procedimentos](../configuracao/operacional/PROCEDIMENTOS.md) e a documentação das ferramentas; não presumir mecanismo remoto instalado.
