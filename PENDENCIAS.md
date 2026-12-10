# Pendências da auditoria M50TU Rev 2.3

A revisão de trabalho de 09/12/2026 é a [BOM OEM + A/C + BARO, auditoria r3](bom/Pazi88_M50TU_Rev2.3_OEM_AC_BARO_auditoria_r3.xlsx). O usuário confirmou a revisão e o uso do hardware pela comunidade. A auditoria adota como definitivos o desenho, a especificação e a configuração da Rev 2.3 de Pazi88. A BOM M50TU define quais posições montar no esquema compartilhado entre motores. [Projeto completo](https://github.com/pazi88/Speeduino-M5x-PCBs) · [Rev 2.3 no commit auditado](https://github.com/pazi88/Speeduino-M5x-PCBs/tree/0198ede2f604564d30c515d5bdcfb279372bfc55/m50-m40-m60_Pnp/Rev%202.3)

## Referência de montagem consolidada

- [x] Conferir as 41 linhas, referências, quantidades e opcionais contra os arquivos do autor. A configuração inclui sensores e ignição originais BMW, A/C, módulo VR MAX9926, MAP de 4 bar e BARO independente. R39 e R59 ficam sem montagem. Os arquivos oficiais e as datas constam da aba Evidências.
- [x] Registrar três TC4424EPA em IC2/IC3/IC5 conforme a BOM e a serigrafia. O esquema usa os designadores IC1/IC2/IC3.
- [x] Registrar R1 (IAT) e R3 (CLT) de 2,49 kΩ conforme a tabela do autor, U1 de 5 V, o MAP em A3 e o BARO em A5.
- [x] Identificar a linha 50 como um módulo Speeduino montado com MAX9926. Pazi88 documenta testes com esse condicionador. A aba Pinagem VR conserva o mapeamento dos oito contatos e as diferenças de legenda como referência de montagem. [README de Pazi88](https://github.com/pazi88/Speeduino-M5x-PCBs/blob/0198ede2f604564d30c515d5bdcfb279372bfc55/m50-m40-m60_Pnp/README.md) · [PCB do módulo consultado](https://github.com/speeduino/Hardware/blob/ee6a9242834891877744ff2137663b6ca8d79ed6/VR%20Conditioner/Latest/VR-Conditioner-MAX9926%2Breg.kicad_pcb)

## P0 — componentes ofertados e substitutos

- [ ] Recotar o item 22 da Proesi pelo LM2940T-5.0/NOPB de 5 V especificado para U1. O regulador ofertado é de 12 V.
- [ ] Obter procedência para os seis STP75NS04Z de Q1/Q2/Q3/Q4/Q6/Q10. A ST encerrou esse modelo e o STP62NS04Z. O usuário encontrou no AliExpress um lote de 10 por R$ 20,00 antes de impostos, registrado na aba Ofertas. Pendem identificação do anúncio, vendedor, lote e frete. A compra segue bloqueada. Eventual equivalente exige verificar clamp e avalanche repetitiva, acionamento real de gate, corrente, SOA e dissipação.
- [ ] Para D16/D19, solicitar Zener axial de 5,6 V e 3 W. Recotar C23 de 100 V e C25 pelo MPN original de 100 V. Para Q9/Q19, solicitar PN2222ABU/PN2907ABU, respectivamente. Avaliar o MPN, o encapsulamento e a pinagem de qualquer alternativa. Confirmar a ESR e as dimensões do C14 ofertado.
- [x] Registrar a transferência dos sensores de pressão Freescale/NXP à ST e o estado NRND dos dois sufixos de U5, conforme consulta de 08/12/2026. [Comunicado da NXP](https://www.nxp.com/products/sensors/mems-portfolio%3AMEMS-PORTFOLIO) e [catálogo ST do BARO](https://www.st.com/en/mems-and-sensors/mpxh6115a6.html).
- [ ] Confirmar o ciclo de vida atual do MAP de 4 bar com a ST e a disponibilidade comercial dos sensores para entrega no Brasil.

## P1 — cotação

- [x] Conciliar as 23 linhas do orçamento Proesi com a necessidade de montagem. Das 187 unidades, 111 estão sob confirmação na Proesi, 70 estão na segunda cotação (23 linhas) e seis MOSFETs aguardam procedência. A oferta de 1 kΩ tem duas unidades excedentes.
- [ ] Completar os MPNs e a validação dos itens condicionais, atualizar saldos, preços, mínimos, frete e prazo e obter a aprovação do usuário antes de qualquer pedido. O orçamento 663121 registra validade até 09/12/2026.

## P2 — bancada

- [ ] Na unidade física, identificar o módulo entregue e orientar J1 pelo pino 1. Conferir os conectores, P1 Bosch de 88 vias a reaproveitar e a placa processadora U79.
- [ ] Na montagem, testar alimentação, sinais dos sensores, A/C, injetores e ignição. Usar a aba Pinagem VR para localizar sinais no chicote e a tabela do autor para comparar as leituras de temperatura. Esses registros pertencem à unidade montada.

## Cotação DigiKey, Mouser e LCSC

A fila, as observações por MPN e os critérios do piloto estão no [registro de retomada](cotacoes/2026-12-09/RETOMADA.md). O [checkpoint por loja](cotacoes/2026-12-09/progresso.json) registra as consultas já feitas e as ofertas com preço e saldo.

- [x] Gerar o [comparativo v2](bom/Pazi88_M50TU_Rev2.3_Cotacao_BR_sem_modulo_VR_v2.xlsx) e reconciliar as 40 linhas e 186 unidades. A seleção cobre 38 linhas e 178 unidades com base nos preços e saldos publicados.
- [ ] Confirmar disponibilidade de duas unidades VNLD5090TR-E para U6/U7. As capturas recentes com saldo explícito mostram zero. Os seis STP75NS04Z seguem bloqueados por procedência.
