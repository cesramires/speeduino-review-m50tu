# Retomada da cotação de 09/12/2026

A base é a planilha de cotação BR v1 em `bom/`, derivada da auditoria r3. A montagem pede 40 itens e 186 unidades. O condicionador VR fica fora desta consulta. O usuário pediu DigiKey, Mouser e LCSC, busca de alternativas econômicas, conferência por datasheet e retomada após interrupção.

O piloto usou as linhas 4, 8, 30 e 32 da BOM. A identificação dos MPNs, o cálculo por faixa, a compra mínima, os múltiplos e a exclusão de saldo zero foram testados antes da coleta geral. A comparação usa preços públicos em USD, com a idade da captura quando disponível. Os valores de frete e tributos para entrega no Brasil dependem do destino. Registros com preço incompleto, estoque desconhecido ou compatibilidade pendente ficam fora dos totais recomendados.

## Estado da rodada

O [comparativo v2](../../bom/Pazi88_M50TU_Rev2.3_Cotacao_BR_sem_modulo_VR_v2.xlsx) consolida as 255 consultas e seleciona o menor desembolso em USD por linha. A combinação cobre 38 de 40 linhas e 178 de 186 unidades da BOM, por US$ 142,35 em mercadorias. Frete, tributos, saldo no fechamento e prazo de entrega ao endereço seguem pendentes.

### Histórico da v2 · 09/12/2026

- A linha 33 foi fechada com o resistor original de 680 Ω. A [TE](https://www.te.com/en/product-1622545-1.html) vincula o código interno 1622545-1 ao MPN LR1F680R. A [Mouser](https://www.mouser.com/en/c/passive-components/resistors/through-hole-resistors/?resistance=680+Ohms&termination+style=Axial&voltage+rating=350+V) publica US$ 0,10 por unidade ou US$ 0,041 a partir de dez. Dez custam US$ 0,41 e seis custam US$ 0,60.
- A linha 47 continua aberta. As capturas brasileiras mais recentes da [DigiKey](https://www.digikey.com.br/en/products/detail/stmicroelectronics/VNLD5090TR-E/4552573) e da [Mouser](https://br.mouser.com/pt/ProductDetail/STMicroelectronics/VNLD5090TR-E?qs=Rlwi1sSxVL46W0RT9oc2oA%3D%3D) mostram zero para VNLD5090TR-E. Na [LCSC](https://www.lcsc.com/product-detail/C222209.html), a página mais recente não confirmou estoque e a última captura explícita da rodada mostrou zero. A variante em tubo aparece como obsoleta e indisponível na Mouser, com mínimo de 2.000 na DigiKey.
- A linha 25 continua bloqueada pela procedência dos seis STP75NS04Z. O [LM2940T-5.0/NOPB exato](https://www.lcsc.com/product-detail/C308879.html) tem publicação de preço e saldo na LCSC. A busca no catálogo da Proesi não localizou o MPN de 5 V e a recotação com a loja segue pendente.
- O catálogo brasileiro da DigiKey publicou saldo para o [MAP em tubo](https://www.digikey.com.br/en/products/detail/stmicroelectronics/MPXH6400AC6U/1168412), o [MAP em fita cortada](https://www.digikey.com.br/en/products/detail/stmicroelectronics/MPXH6400AC6T1/951828) e o [BARO original](https://www.digikey.com.br/pt/products/detail/stmicroelectronics/MPXH6115A6U/951821?s=N4Ig7CBcoIYE5QIwA5EGYA0IYBcmZAAcBLKANkUQAYyBWMAXwaA). A [ST classifica o BARO como NRND](https://www.st.com/en/mems-and-sensors/mpxh6115a6.html). A [NXP lista o MAP em tubo como ativo](https://www.nxp.com/part/MPXH6400AC6U) e [informa a transferência do portfólio para a ST](https://www.nxp.com/products/sensors/mems-portfolio%3AMEMS-PORTFOLIO). Falta confirmar o ciclo do MAP com a ST.

As [observações revisadas diretamente](revisao_manual.json) prevalecem sobre as extrações automáticas para os MPNs registrados. A aba **Seleção por linha** mostra o distribuidor, a quantidade a comprar e as linhas abertas.

Consulte [o progresso por loja](progresso.json), os registros [DigiKey](DigiKey.json), [Mouser](Mouser.json), [LCSC](LCSC.json), as [análises de substitutos](candidatos.json) e a [taxa de câmbio](cambio.json). Cada registro identifica seu MPN. A coluna de origem na BOM permite ligar cada resultado às posições e à quantidade pedida.

## Reinício

1. Ler `AGENTS.md`, `CONTEXTO.md`, `PENDENCIAS.md` e este registro. Rodar `python ferramentas/teste_cotacao.py` no ambiente com openpyxl.
2. Consolidar qualquer captura já presente em `.cache-cotacao/2026-12-09/` com `python ferramentas/checkpoint.py --dados cotacoes/2026-12-09 --cache .cache-cotacao/2026-12-09 --data 2026-12-09`. Os registros JSON já gravados permitem reconstruir o Excel mesmo em outra máquina.
3. Usar a fila de pendências e o coletor descritos no [guia de ferramentas](../../ferramentas/README.md). Buscar o MPN e o fabricante exatos, registrar limitações das ofertas e comparar alternativas com a documentação técnica.
4. Gerar e reabrir o Excel em `bom/` com nome de versão novo. Para uma nova data, usar nova pasta de dados e de cache. A rodada atual preserva as observações datadas.
