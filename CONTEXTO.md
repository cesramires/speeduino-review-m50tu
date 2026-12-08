# Contexto transferido — 08/12/2026

## Objetivo
Revisar a BOM Pazi88 Speeduino M50TU Rev 2.3 para substituir MPNs descontinuados e completar a cotação com outro fornecedor, preservando a PCB original. Produzir uma lista de compras sem duplicações, com alternativas tecnicamente verificadas.

## Decisões da conversa
- Sensores originais BMW; circuito de ar-condicionado obrigatório; ignição original mantida.
- Configuração de trabalho: VR MAX9926, MAP principal MPXH6400AC6U (4 bar), BARO independente MPXH6115A6U. Sensor Hall alternativo excluído.
- A/C: D19, D20, Q19, R67, R68 e R66 incluídos. Hall: R39 e R59 excluídos. BARO: U5, C26, C27, C28, R64 incluídos. Essas referências foram adotadas na revisão anterior e devem ser reconferidas na BOM e no esquema.
- A revisão anterior manteve resistores de 2,49 kΩ, com calibração CLT/IAT no firmware; verificar a decisão contra o circuito e sensores reais.
- Relato anterior: 187 peças/acessórios, 23 linhas e 75 unidades para segunda cotação. São números de trabalho, não certificação; recalcular a partir das abas e conferir DNP/alternativas.

## Arquivos
- `fontes/BOM_speeduino_v0.4.3_50tu_rev2.3.xlsx`: BOM original enviada pelo usuário.
- `fontes/Proesi_663121.pdf`: orçamento 663121 de 02/12/2026; 23 linhas, R$ 64,18 em produtos, R$ 41,71 de frete, R$ 105,89 total; validade informada 09/12/2026. Não representa compra. Contém dados pessoais.
- `bom/Pazi88_M50TU_Rev2.3_OEM_AC_BARO.xlsx`: última planilha (quatro abas: BOM revisada, Segunda cotacao, Notas, Validar Proesi).
- `historico/`: versões anteriores, para rastreabilidade, não para novas compras.

## Histórico resumido
1. Pedido do usuário: identificar faltantes da primeira cotação Proesi.
2. Anexou orçamento PDF e depois BOM original XLSX.
3. Solicitou revisão de MPNs por obsolescência/disponibilidade.
4. Exigiu sensores originais e ar-condicionado. Foi gerada versão OEM+AC.
5. Solicitou acrescentar BARO. Foi gerada versão OEM+AC+BARO.
6. Solicitou transferir o trabalho para Codex CLI. Este pacote resume o contexto e preserva os arquivos; não é exportação integral da conversa nem nova validação de engenharia.

## Fontes externas a consultar
- Projeto original: https://github.com/pazi88/Speeduino-M5x-PCBs/tree/master/m50-m40-m60_Pnp/Rev%202.3
- Calibração: https://wiki.speeduino.com/en/configuration/Sensor_Calibration
- URLs específicas já constam na planilha revisada; revalidar antes de usar. O pacote não inclui esquemático/Gerber originais do GitHub, que devem ser recuperados da revisão exata.
