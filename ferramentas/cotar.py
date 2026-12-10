"""Gera filas e um Excel de cotação a partir de observações públicas dos distribuidores."""
import argparse
import json
import re
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from urllib.parse import quote, urlparse
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'bom/Pazi88_M50TU_Rev2.3_Cotacao_BR_sem_modulo_VR_v1.xlsx'
LOJAS = {'DigiKey':('digikey.com','digikey.com.br'), 'Mouser':('mouser.com',), 'LCSC':('lcsc.com',)}
PILOTO = {4, 8, 30, 32}
CHAVES = {'DigiKey':'https://www.digikey.com/en/products/result?keywords=',
          'Mouser':'https://www.mouser.com/c/?q=', 'LCSC':'https://www.lcsc.com/search?q='}

def itens():
    wb = load_workbook(BASE, read_only=True, data_only=True)
    linhas = list(wb['Componentes'].values)[4:]
    wb.close()
    return {r[0]:r for r in linhas}

def ler(path, default):
    return json.loads(path.read_text()) if path.exists() else default

def ler_ofertas(dados):
    revisao = ler(dados/'revisao_manual.json', {})
    return {loja: ler(dados/(loja+'.json'), {}) | revisao.get(loja, {}) for loja in LOJAS}

def dominio_loja(host, loja):
    return any(host==x or host.endswith('.'+x) for x in LOJAS[loja])

def fila(base, candidatos, piloto):
    jobs = []
    for n,r in base.items():
        if piloto and n not in PILOTO:
            continue
        for mpn in [r[6]]+[x['mpn'] for x in candidatos if x['linha']==n]:
            for loja in LOJAS:
                jobs.append(dict(linha=n,mpn=mpn,loja=loja))
    return jobs

def custo(qtd, dado):
    """Menor desembolso com oferta, mínimo e múltiplo confirmados, incluindo faixas."""
    minimo, multiplo = dado.get('minimo'), dado.get('multiplo')
    tiers = dado.get('faixas', [])
    if not minimo or not tiers:
        return None
    if not all(isinstance(x,int) and x>0 for x in (minimo,multiplo or 1,qtd)):
        raise ValueError('Quantidade, mínimo ou múltiplo inválidos')
    precos = sorted((int(n),Decimal(str(v))) for n,v in tiers)
    if any(n<=0 or not v.is_finite() or v<=0 for n,v in precos):
        raise ValueError('Faixa de preço inválida')
    possiveis = []
    for limite in {qtd, *(n for n,_ in precos)}:
        if multiplo:
            comprar = ((max(minimo,qtd,limite)+multiplo-1)//multiplo)*multiplo
        elif limite == max(qtd,minimo) and any(n==limite for n,_ in precos):
            comprar = limite  # quantidade expressamente tabelada
        else:
            continue
        saldo = dado.get('estoque')
        if saldo is not None and comprar>saldo:
            continue
        validos = [v for n,v in precos if n<=comprar]
        if validos:
            preco = validos[-1]
            total = (preco*comprar).quantize(Decimal('.01'), rounding=ROUND_HALF_UP)
            possiveis.append((total,comprar,preco))
    return min(possiveis) if possiveis else None

def validar(d, loja):
    host = (urlparse(d['url']).hostname or '').lower()
    if not dominio_loja(host, loja):
        raise ValueError(f'Fonte fora do distribuidor: {host}')
    date.fromisoformat(d['consulta'])
    if d.get('faixas') and d.get('moeda') not in ('USD','BRL'):
        raise ValueError('Moeda ausente ou não suportada')
    if d.get('estoque') is not None and (type(d['estoque']) is not int or d['estoque']<0):
        raise ValueError('Saldo inválido')

def gerar(base, candidatos, ofertas, destino):
    wb=load_workbook(BASE)
    del wb['Proposta da loja']
    resumo=wb.create_sheet('Resumo',0)
    detalhe=wb.create_sheet('Consultas',1)
    alt=wb.create_sheet('Compatibilidade',2)
    selecao=wb.create_sheet('Seleção por linha',1)
    selecao.append(['Linha BOM','Posições','Necessidade','MPN da BOM','USD: distribuidor','MPN ofertado','Código na loja','Quantidade de compra','Subtotal USD','Situação','Fonte pública'])
    resumo.append(['Distribuidor','Moeda','Linhas atendidas','Unidades da BOM atendidas','Subtotal parcial de mercadorias','Base de comparação'])
    detalhe.append(['Linha BOM','Posições','Necessidade','MPN original','Distribuidor','MPN consultado','Tipo','Validação técnica','Código na loja','Embalagem','Ciclo de vida publicado','Estoque publicado','Mínimo','Múltiplo','Quantidade de compra','Moeda','Preço unitário','Subtotal','Situação da consulta','Faixas (quantidade / preço)','Consulta em','Idade da captura informada','Fonte pública','Observação','Fabricante'])
    alt.append(['Linha BOM','MPN do projeto','MPN alternativo','Validação','Comparação técnica e condições','Ficha do original','Ficha do candidato','Seção / tabela'])
    mapa={(x['linha'],x['mpn']):x for x in candidatos}
    for (n,mpn),c in mapa.items():
        if c['estado']=='Validada' and not all(c.get(k) for k in ('original','ficha','secao','motivo')):
            raise ValueError('Datasheets e conclusão obrigatórios')
        alt.append([n,base[n][6],mpn,c['estado'],c['motivo'],c.get('original'),c.get('ficha'),c.get('secao')])
    selecionadas={}
    melhores_usd={}
    for job in fila(base,candidatos,False):
        n,loja,mpn=job['linha'],job['loja'],job['mpn']
        r=base[n]
        d=ofertas.get(loja,{}).get(mpn,{})
        candidato=mapa.get((n,mpn))
        status_t=candidato['estado'] if candidato else 'Original'
        if n==25: status_t='Procedência a validar'
        if d: validar(d,loja)
        conta=custo(r[1],d)
        obs=d.get('nota','')
        if conta and d.get('estoque') is not None and status_t in ('Original','Validada'):
            k=loja,d['moeda'],n
            selecionadas[k]=min(selecionadas.get(k,conta[0]),conta[0])
            if d['moeda']=='USD' and (n not in melhores_usd or conta < melhores_usd[n][0]):
                melhores_usd[n]=(conta,loja,d.get('mpn_ofertado',mpn),d)
        status=d.get('situacao','Consulta pendente')
        if conta: status='Preço e saldo publicados' if d.get('estoque') is not None else 'Preço publicado, saldo a confirmar'
        detalhe.append([n,r[7],r[1],r[6],loja,d.get('mpn_ofertado',mpn),'Alternativa' if candidato else 'Original',status_t,d.get('sku'),d.get('embalagem'),d.get('ciclo'),d.get('estoque'),d.get('minimo'),d.get('multiplo'),conta[1] if conta else None,d.get('moeda'),float(conta[2]) if conta else None,float(conta[0]) if conta else None,status,'  |  '.join(f'{q} / {v}' for q,v in d.get('faixas',[])),d.get('consulta'),d.get('captura'),d.get('url',CHAVES[loja]+quote(mpn,safe='')),obs,d.get('fabricante')])
    for loja in LOJAS:
        for moeda in sorted({k[1] for k in selecionadas if k[0]==loja} or {'USD'}):
            linhas={k[2]:v for k,v in selecionadas.items() if k[:2]==(loja,moeda)}
            resumo.append([loja,moeda,len(linhas),sum(base[n][1] for n in linhas),float(sum(linhas.values())) if linhas else None,'Menor desembolso por linha com saldo e preço publicados. Frete e tributos para o Brasil a apurar.'])
    resumo.append(['Menor por linha','USD',len(melhores_usd),sum(base[n][1] for n in melhores_usd),
                   float(sum(c[0][0] for c in melhores_usd.values())), 'Combina lojas e usa preços de catálogo. Frete, tributos, prazo e saldo no fechamento a confirmar.'])
    resumo.append(['Escopo',None,len(base),sum(r[1] for r in base.values()),None,'BOM de cotação BR v1. Condicionador VR cotado à parte.'])
    for n,r in base.items():
        linha=[n,r[7],r[1],r[6]]
        if n in melhores_usd:
            conta,loja,mpn,d=melhores_usd[n]
            selecao.append(linha+[loja,mpn,d.get('sku'),conta[1],float(conta[0]),'Preço e saldo publicados na captura',d['url']])
        else:
            motivo='Compra bloqueada até comprovar procedência do lote' if n==25 else 'Oferta em USD com saldo suficiente a confirmar'
            selecao.append(linha+[None]*5+[motivo])
    for sh,widths in [(resumo,[22,12,17,22,24,72]),(selecao,[12,30,14,28,17,28,25,17,17,43,40]),(detalhe,[12,28,14,28,15,28,15,22,28,22,18,18,12,12,17,12,17,17,34,60,18,23,40,64,27]),(alt,[12,27,27,18,78,40,40,42])]:
        sh.freeze_panes='C2'; sh.auto_filter.ref=sh.dimensions
        sh.sheet_view.showGridLines=False
        for i,v in enumerate(widths,1): sh.column_dimensions[get_column_letter(i)].width=v
        for row in sh:
            for c in row:
                c.alignment=Alignment(vertical='center',wrap_text=True)
                if c.row==1:
                    c.fill=PatternFill('solid',fgColor='174B52'); c.font=Font(color='FFFFFF',bold=True)
                elif isinstance(c.value,str) and c.value.startswith('https://'):
                    c.hyperlink=c.value; c.style='Hyperlink'
            sh.row_dimensions[row[0].row].height=46 if sh!=alt else 76
    wb.active=0
    if destino.exists(): raise FileExistsError('Escolha um novo nome para preservar a versão anterior')
    wb.save(destino)
    wb.close()
    check=load_workbook(destino,read_only=True); assert check['Consultas'].max_row==len(fila(base,candidatos,False))+1; check.close()

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('acao',choices=('fila','excel'))
    ap.add_argument('--dados',type=Path,required=True)
    ap.add_argument('--piloto',action='store_true')
    ap.add_argument('--saida',type=Path)
    args=ap.parse_args()
    base=itens(); candidatos=ler(args.dados/'candidatos.json',[])
    if args.acao=='fila':
        print(json.dumps(fila(base,candidatos,args.piloto),ensure_ascii=False))
    elif args.saida:
        gerar(base,candidatos,ler_ofertas(args.dados),args.saida)
    else: ap.error('--saida é necessário para excel')

if __name__=='__main__': main()
