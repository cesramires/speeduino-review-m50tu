# Cotar componentes da M50TU

A ferramenta lê a aba **Componentes** da planilha BR v1. O número da linha na BOM identifica cada item, inclusive os conectores de nomes parecidos. As observações comerciais e as análises dos substitutos ficam em JSON por rodada. As capturas públicas intermediárias ficam no cache local. Somente o código do componente, o fabricante e o distribuidor entram nas buscas.

## Reproduzir a comparação salva

Na raiz do projeto, use um Python com openpyxl instalado (versão em `requirements.txt`). Para testar o cálculo e recriar a planilha a partir dos dados salvos, execute

```bash
python ferramentas/teste_cotacao.py
python ferramentas/cotar.py excel --dados cotacoes/2026-12-09 --saida /tmp/comparativo-reproduzido.xlsx
```

O comando preserva as versões existentes e exige um nome disponível para a saída.

## Coletar e retomar no Codex

Para uma nova coleta, crie uma pasta de dados e outra de cache com a nova data. Copie `candidatos.json` após rever as fichas e registre o câmbio de referência em `cambio.json` com data e fonte quando desejar a estimativa em reais. Para continuar uma rodada, use as pastas existentes. Rode o trecho abaixo em `functions.exec` a partir da raiz do projeto, ajustando `python` para o interpretador do seu ambiente. A integração usa as ferramentas de pesquisa web e execução local do Codex.

```js
const python = '/tmp/pazi88-venv/bin/python';
const dia = '2026-12-09';
const dados = 'cotacoes/' + dia;
const dir = '.cache-cotacao/' + dia;
const modo = 'busca';
const quote = s => "'" + s.replaceAll("'", "'\\''") + "'";
const run = async argv => {
  const r = await tools.exec_command({cmd:argv.map(quote).join(' '),max_output_tokens:30000});
  if(r.exit_code!==0) throw Error(r.output);
  return r.output;
};
await run(['mkdir','-p',dir,dados]);
const cli = modo==='busca' ? ['ferramentas/cotar.py','fila','--dados',dados]
                           : ['ferramentas/retomar.py','--dados',dados,modo];
const [codigo, lista] = await Promise.all([run(['cat','ferramentas/coletar.js']),run([python,...cli])]);
const coletar = eval(codigo);
const resultado = await coletar({tools,jobs:JSON.parse(lista),dir,dados,dia,python,modo});
text(resultado.filter(r=>r.erro));
```

Acrescente `--piloto` ao comando `fila` para limitar o primeiro teste às linhas 4, 8, 30 e 32. Use primeiro o modo `busca`, depois `simples` e `pagina` para as observações incompletas. Cada modo reaproveita sua própria captura por distribuidor e MPN. Uma leitura interrompida deixa as demais capturas intactas. O coletor consolida os dados depois de cada lote de cinco tarefas. Se a sessão parar antes disso, execute

```bash
python ferramentas/checkpoint.py --dados cotacoes/2026-12-09 --cache .cache-cotacao/2026-12-09 --data 2026-12-09
```

## Preços, cobertura e equivalência

As faixas publicadas, saldo e embalagem são registrados por MPN e loja. O cálculo compara a quantidade necessária, mínimos, múltiplos e eventuais descontos que tornem mais barato comprar uma quantidade maior. Se o múltiplo de compra for desconhecido, usa apenas a quantidade pedida ou mínima expressamente tabelada. Um preço com saldo desconhecido pode aparecer nos detalhes. Apenas linhas que tenham saldo suficiente e MPN original ou substituto validado entram nos subtotais. A compra dos MOSFETs depende da rastreabilidade do lote.

Cada registro comercial informa a data da consulta e, quando publicada pela ferramenta de pesquisa, a idade da captura. Os preços do catálogo internacional são em USD. A conversão para reais é estimativa de mercadoria. Frete, tributos e câmbio de pagamento dependem do orçamento para o endereço de entrega. Compare os subtotais juntamente com o número de linhas atendidas.

Para inserir um substituto, acrescente em `candidatos.json` a linha da BOM, o MPN exato, estado, motivo e, para equivalência validada, as fichas do original e do candidato com a seção que sustenta a comparação. As linhas técnicas da lista-base estão na aba Componentes.
