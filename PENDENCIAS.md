# Pendências da auditoria M50TU Rev 2.3

A revisão de trabalho de 08/12/2026 é [OEM + A/C + BARO, auditoria r2](bom/Pazi88_M50TU_Rev2.3_OEM_AC_BARO_auditoria_r2.xlsx). A aba Pinagem VR confronta os oito contatos do módulo com a placa-base. A aba Evidências identifica os arquivos de origem e a data de consulta.

## P0 — componentes e montagem

- [x] Conferir as 41 linhas da BOM específica do motor, as cores por referência, as quantidades e os opcionais contra o esquema do autor. Arquivar o esquema, o layout e o Gerber do commit `0198ede2f604564d30c515d5bdcfb279372bfc55` em `fontes/Pazi88_Rev2.3/`.
- [x] Confirmar U1 como LM2940T-5.0/NOPB de 5 V. Recotar o item 22 da Proesi. O LM2940-12 tem saída incompatível.
- [ ] Obter procedência para os seis STP75NS04Z de Q1/Q2/Q3/Q4/Q6/Q10. A ST encerrou esse modelo e o STP62NS04Z. O usuário encontrou no AliExpress um lote de 10 por R$ 20,00 antes de impostos, registrado na aba Ofertas. Pendem identificação do anúncio, vendedor, lote e frete. A compra segue bloqueada. Eventual equivalente exige verificar clamp e avalanche repetitiva, acionamento real de gate, corrente, SOA e dissipação.
- [ ] Para D16/D19, exigir Zener axial de 5,6 V e 3 W. Recotar C23 de 100 V e C25 pelo MPN original de 100 V. A descrição original de C25 informa 50 V. Confirmar MPN, encapsulamento e pinagem de Q9/Q19 e as especificações das demais ofertas, inclusive ESR de C14.
- [x] Conferir faixa, curva e pinos do BARO e do MAP contra os circuitos A5 e A3. Registrar a transferência dos sensores de pressão Freescale/NXP à ST e o estado NRND dos dois sufixos de U5. [Comunicado da NXP](https://www.nxp.com/products/sensors/mems-portfolio%3AMEMS-PORTFOLIO) e [catálogo ST do BARO](https://www.st.com/en/mems-and-sensors/mpxh6115a6.html).
- [ ] Confirmar o ciclo de vida atual do MAP de 4 bar com a ST e a disponibilidade comercial dos sensores para entrega no Brasil.
- [x] Identificar o condicionador VR especificado pelo usuário e rastrear os oito contatos de J1 no projeto Speeduino. O esquema do módulo identifica Rev 3.5 e a PCB identifica Rev 3.7. O item 50 da BOM de origem corresponde a um módulo montado. [PCB KiCad do condicionador](https://github.com/speeduino/Hardware/blob/ee6a9242834891877744ff2137663b6ca8d79ed6/VR%20Conditioner/Latest/VR-Conditioner-MAX9926%2Breg.kicad_pcb).
- [ ] Confirmar a revisão e orientação do módulo físico. J1-1/2 chegam a IN1+/IN1− no módulo. A Pazi88 identifica esses contatos como VR1−/VR1+. Conferir a continuidade até o conector BMW e medir o sinal diferencial do virabrequim junto com COUT1 para validar a borda de sincronismo. Em J1-3/4, conferir a rede de fase por JP23 e JP31. A serigrafia 2.3 diverge do esquema nesse par e o PDF de layout é da 2.2.
- [ ] Conferir os três TC4424EPA pelas redes devido à diferença de designadores no esquema.
- [ ] Confirmar códigos e curvas dos sensores BMW instalados contra a tabela do autor. R1 (IAT) e R3 (CLT) são os resistores de polarização de 2,49 kΩ. Validar sinais de A/C no chicote, entrada D21 e configuração de leitura na versão de firmware usada.

## P1 — cotação

- [x] Confrontar as 23 linhas do orçamento Proesi com o PDF local e recalcular as listas de consulta. A r1 distribui 187 unidades em 111 sob confirmação na Proesi, 70 para consulta de preço e seis MOSFETs bloqueados. Há duas unidades excedentes na oferta de 1 kΩ.
- [ ] Completar os MPNs e a validação dos itens condicionais, atualizar saldos, preços, mínimos, frete e prazo e obter a aprovação do usuário antes de qualquer pedido. O orçamento 663121 registra validade até 09/12/2026.

## P2 — bancada

- [ ] Conferir conectores, orientação, módulos, acessórios e itens a reaproveitar, inclusive P1 Bosch de 88 vias e disponibilidade da placa processadora U79. Preparar e executar os testes de alimentação, sensores, A/C, injetores e ignição antes da instalação.
