# Pazi88 M50TU Rev 2.3 — instruções do projeto

- Responda em português do Brasil. Leia CONTEXTO.md e PENDENCIAS.md antes de alterar qualquer arquivo.
- A configuração decidida é PCB original Rev 2.3, sensores originais BMW, ar-condicionado, ignição original, condicionador VR MAX9926, MAP 4 bar e BARO independente. Não mudar a configuração sem autorização.
- A planilha `bom/Pazi88_M50TU_Rev2.3_OEM_AC_BARO.xlsx` é o ponto de partida, não uma BOM liberada para compra. A planilha original e a cotação são fontes primárias locais; preserve-as intactas.
- Diferencie MPN, fabricante, código do distribuidor, embalagem, ciclo de vida, estoque e preço. Verifique fontes primárias (fabricante e distribuidor) com URL e data. Não tratar presença em catálogo como estoque.
- Não aprovar substituição elétrica apenas por pinagem ou encapsulamento. Verifique datasheet, footprint, temperatura, tensão, corrente, dissipação, proteção e condições de uso. Bloqueie itens não validados.
- Respeitar DNP e opcionais. Conferir referências por posição, quantidade e configuração contra a BOM original e esquema; reconciliar totais.
- A cotação Proesi não equivale a compra. Não incluir item em pedido definitivo sem validação da especificação e aprovação do usuário.
- Crie novas versões em `bom/`; mantenha rastreabilidade e changelog. Se usar Python, prefira ambiente virtual e openpyxl para inspeção e atualização cuidadosa; preserve formatação e fórmulas, valide o arquivo salvo.
- O PDF original contém dados pessoais. Não envie o documento a fornecedores externos nem publique em Git sem autorização. Use somente dados de componentes na lista de cotação.
- Não execute compras, envios de e-mail ou alterações no firmware sem autorização explícita. Nunca desative o sandbox para contornar permissões.
