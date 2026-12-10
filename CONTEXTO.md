# Contexto da auditoria M50TU Rev 2.3

## Objetivo
Completar a cotação da BOM Pazi88 Speeduino M50TU Rev 2.3, identificar peças descontinuadas e validar eventuais substitutos antes de propor sua compra.

## Referência de projeto adotada em 09/12/2026
O usuário confirmou a revisão e o uso do hardware pela comunidade e adotou o desenho, a especificação e a configuração de Pazi88 como referência definitiva desta montagem. O repositório do autor publica a BOM específica do M50TU, o esquema, o layout e os Gerbers da Rev 2.3. As quatro fontes locais correspondem ao commit `0198ede2f604564d30c515d5bdcfb279372bfc55`. [Projeto completo](https://github.com/pazi88/Speeduino-M5x-PCBs) · [Arquivos da Rev 2.3 no commit auditado](https://github.com/pazi88/Speeduino-M5x-PCBs/tree/0198ede2f604564d30c515d5bdcfb279372bfc55/m50-m40-m60_Pnp/Rev%202.3)

## Decisões da conversa
- Sensores originais BMW; circuito de ar-condicionado obrigatório; ignição original mantida.
- Rotação VR com módulo MAX9926, fase Hall original BMW, MAP principal MPXH6400AC6U (4 bar) e BARO independente MPXH6115A6U.
- A/C inclui D19, D20, Q19, R66, R67 e R68. R39 e R59 ficam sem montagem (DNP) na opção de rotação VR. O BARO inclui U5, C26, C27, C28 e R64.
- R1 (IAT) e R3 (CLT) usam o valor de polarização de 2,49 kΩ da tabela de calibração do autor.
- A BOM cheia tem 41 linhas e 189 unidades. Com duas posições DNP, são 187 peças e acessórios. A r3 distribui 111 unidades sob confirmação na Proesi, 70 na segunda cotação e seis STP75NS04Z com compra bloqueada por procedência do lote.

## Arquivos
- `fontes/BOM_speeduino_v0.4.3_50tu_rev2.3.xlsx`: BOM original enviada pelo usuário.
- `fontes/Proesi_663121.pdf`: orçamento 663121 de 02/12/2026; 23 linhas, R$ 64,18 em produtos, R$ 41,71 de frete, R$ 105,89 total; validade informada 09/12/2026. Não representa compra. Contém dados pessoais.
- `bom/Pazi88_M50TU_Rev2.3_OEM_AC_BARO.xlsx` é a planilha de partida. A [auditoria r3](bom/Pazi88_M50TU_Rev2.3_OEM_AC_BARO_auditoria_r3.xlsx) contém a BOM de trabalho, a conciliação da cotação e o histórico no Resumo.
- `historico/`: versões anteriores, para rastreabilidade, não para novas compras.

## Histórico resumido
1. Pedido do usuário: identificar faltantes da primeira cotação Proesi.
2. Anexou orçamento PDF e depois BOM original XLSX.
3. Solicitou revisão de MPNs por obsolescência/disponibilidade.
4. Exigiu sensores originais e ar-condicionado. Foi gerada versão OEM+AC.
5. Solicitou acrescentar BARO. Foi gerada versão OEM+AC+BARO.
6. Solicitou transferir o trabalho para Codex CLI. Este pacote resume o contexto e preserva os arquivos; não é exportação integral da conversa nem nova validação de engenharia.

## Fontes para consulta
- O esquema, o layout e o Gerber consultados estão em `fontes/Pazi88_Rev2.3/`. A aba Evidências registra os links por arquivo e as datas. O README de Pazi88 relata testes da família de placas com condicionadores MAX9926. [Documentação do autor](https://github.com/pazi88/Speeduino-M5x-PCBs/blob/0198ede2f604564d30c515d5bdcfb279372bfc55/m50-m40-m60_Pnp/README.md)
- A tabela do autor fornece os pontos de calibração dos sensores de temperatura M50. [Tabela M50](https://github.com/pazi88/Speeduino-M5x-PCBs/blob/0198ede2f604564d30c515d5bdcfb279372bfc55/m50-m40-m60_Pnp/M50%20temp%20sensor%20calibrations.xlsx)

## Cotação em andamento

A cotação pública da DigiKey, Mouser e LCSC tem [registro de retomada](cotacoes/2026-12-09/RETOMADA.md) e [progresso por loja](cotacoes/2026-12-09/progresso.json). A consulta parte da lista de 40 itens e 186 unidades, exclui o módulo VR e compara o desembolso por quantidade, com verificação dos substitutos por datasheet. O piloto de capacitores e resistores precedeu a coleta geral.
