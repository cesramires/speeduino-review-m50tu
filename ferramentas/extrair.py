"""Extrai dados da oferta do próprio MPN em capturas textuais do coletor."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from cotar import CHAVES, LOJAS, custo, dominio_loja, fila, itens, ler

def numero(texto, padrao):
    m=re.search(padrao,texto,re.I)
    return int(m[1].replace(',','')) if m else None

def campo(texto,padrao):
    m=re.search(padrao,texto,re.I)
    return m[1].strip() if m else None

def codigos(mpn):
    if re.fullmatch(r'430[0-9]{2}-[0-9]{4}',mpn):
        return [mpn,mpn.replace('-',''),'0'+mpn.replace('-','')]
    return [mpn,'LR1F680R'] if mpn=='1622545-1' else [mpn]

def marcas(nome):
    if 'Freescale' in nome:
        return [r'STMicroelectronics',r'\bST\b',r'Freescale',r'\bNXP\b']
    aliases = {'STMicroelectronics':[r'STMicroelectronics',r'\bST\b'],
               'onsemi':[r'onsemi',r'ON Semiconductor',r'Fairchild'],
               'MCC':[r'\bMCC\b',r'Micro Commercial'], 'Lite-On':[r'Lite[- ]?On'],
               'KYOCERA':[r'KYOCERA',r'\bAVX\b'], 'TE':[r'TE Connectivity',r'Neohm',r'Holsworthy'],
               'Texas':[r'Texas Instruments',r'\bTI\b'], 'TDK':[r'\bTDK\b',r'EPCOS']}
    nome=nome.split()[0]
    return aliases.get(nome,[re.escape(nome)])

def idade_dias(idade):
    if not idade: return 10**6
    if idade=='today': return 0
    if idade=='yesterday': return 1
    m=re.match(r'(last|\d+) (hour|day|week|month|year)',idade)
    if not m: return 10**6
    return (1 if m[1]=='last' else int(m[1]))*{'hour':1/24,'day':1,'week':7,'month':30,'year':365}[m[2]]

def selecionar(fontes, qtd):
    def ordem(o):
        saldo=o.get('estoque')
        return (saldo is not None, -idade_dias(o.get('captura')), saldo==0,
                bool(custo(qtd,o)), bool(o.get('faixas')), len(o.get('faixas',[])),
                bool(o.get('sku')), bool(o.get('embalagem')))
    oferta=max(fontes,key=ordem).copy()
    if len({o['estoque'] for o in fontes if o.get('estoque') is not None})>1:
        oferta['nota']='Saldos divergentes nas capturas. Adotado o mais recente com saldo explícito. Em empate de idade prevalece o saldo zero.'
    return oferta

def extrair(bloco,mpn,loja, fabricantes=()):
    cab,_,corpo=bloco.strip().partition('\n')
    url=campo(cab,r'\((https?://.+)\)\s*$')
    if not url or not dominio_loja(urlsplit(url).hostname or '', loja):
        return None
    exact=r'(?<![\w./-])'+'(?:'+'|'.join(map(re.escape,codigos(mpn)))+')'+r'(?![\w/-]|\.[A-Za-z0-9])'
    titulo=cab.split(' (http')[0]
    ident=re.search(exact,titulo,re.I)
    # Não confundir itens recomendados e tabelas de outros produtos.
    pr=unquote(urlsplit(url).path)
    produto=bool(ident and re.search(r'/products/detail/|/productdetail/|/product-detail/|/product-image/|/product/',pr,re.I))
    if produto and fabricantes and not any(re.search(x,titulo,re.I) for x in fabricantes):
        return None
    if not produto and (loja!='Mouser' or '/c/' not in pr.lower()): return None
    idade=campo(corpo,r'Crawled:\s*([^;\n]+)')
    corpo=re.sub(r'(?m)^L\d+: ?', '', corpo)
    corpo=re.sub(r'【\d+†([^】]+)】',r'\1',corpo)
    # A linha de metadados do buscador contém excertos concatenados.
    meta,_,raw=corpo.partition('\n')
    if not raw.strip(): raw=meta
    estoque=None; pares=[]; sku=None; pacote=None; minimo=None; mult=None; ciclo=None
    if loja=='DigiKey':
        if not produto: return None
        sku=campo(raw,r'(?m)^DigiKey Part Number\s*\|\s*([^\n|]+)')
        ciclo=campo(raw,r'Part Status\s*(Active|Obsolete|Not For New Designs|Discontinued at Digi-Key|Last Time Buy)')
        estoque=numero(raw,r'(?m)^(?:#+ )?In-Stock:\s*([0-9,]+)')
        if re.search(exact+r' is out of stock',corpo,re.I): estoque=0
        tabela=re.search(r'All prices are in USD\s*\n+([^\n]+)\s*\n+Quantity\s*\|\s*Unit Price\s*\|\s*Ext Price\s*\n[- |]+\n((?:[\d,]+\s*\|\s*\$[\d,.]+\s*\|[^\n]+\n?)+)',raw)
        if tabela:
            pacote=tabela[1].strip()
            pares=re.findall(r'(?m)^([\d,]+)\s*\|\s*\$([\d,.]+)',tabela[2])
        if sku:
            if ' - ' in sku:
                sku=next((m[1] for m in re.finditer(r'([\w./+-]+-ND) - (.+?)(?=[\w./+-]+-ND - |$)',sku)
                          if pacote and m[2].strip()==pacote),None)
            elif not re.fullmatch(r'[\w./+-]+-ND',sku):
                sku=None
    elif loja=='LCSC':
        if not produto: return None
        sku=campo(pr,r'(C\d+)(?:\.html)?/?$') or campo(raw,r'(?:LCSC Part #|Product:)[\s|]*(C\d+)')
        estoque=numero(raw,r'(?<![\w-])In[- ]Stock:\s*([0-9,]+)')
        if estoque is None: estoque=numero(raw,r'([0-9,]+) units currently in stock')
        if estoque is None and re.search(r'(?im)^Out of Stock\b',raw): estoque=0
        pacote=campo(raw,r'Standard Packaging\s*[:：]?\s*([^\n|]+)')
        tabela=re.search(r'Qty\s*\|\s*Unit Price[^\n]*\|\s*Total Amount\s*\n[- |]+\n((?:[\d,]+\+?\s*\|\s*\$\s*[\d.]+\s*\|[^\n]+\n?)+)',raw,re.I)
        if tabela: pares=re.findall(r'(?m)^([\d,]+)\+?\s*\|\s*\$\s*([\d.]+)',tabela[1])
        minimo=numero(raw,r'Minimum:\s*([\d,]+)')
        mult=numero(raw,r'(?:Order Multiple|Multiples of|Multiple)\s*[:：]?\s*([\d,]+)')
    else:
        if not produto:
            # Isolar a linha expressamente atribuída ao MPN no catálogo da Mouser.
            matches=list(re.finditer(r'^\s*\*\s+'+exact+r'\s*\n\s*\*\s+([^\n]+)',raw,re.M|re.I))
            segmentos=[]
            for m in matches:
                if fabricantes and not any(re.search(x,m[1],re.I) for x in fabricantes): continue
                seg=re.split(r'\[Input\]\[Input\]|\n\s*\* [^\n]+\n\s*\* [^\n]+\n\s*\* 1:',raw[m.end():],maxsplit=1)[0]
                segmentos.append(seg)
            if not segmentos: return None
            raw=max(segmentos,key=lambda x:(bool(re.search(r'\[Button: 1\]\s*\$',x)),len(x)))
        else:
            raw=re.split(r'Similar Product|Compare Parts|Customers Also Bought|## Alternative Packaging',raw,flags=re.I)[0]
        estoque=numero(raw,r'(?:In Stock|Stock)\s*:\s*([\d,]+)') 
        if estoque is None: estoque=numero(raw,r'([\d,]+) In Stock\b')
        if estoque is None and re.search(r'(?im)^\s*(?:Out of Stock|Non-Stocked)',raw): estoque=0
        minimo=numero(raw,r'(?:Minimum|Min\.)\s*:\s*([\d,]+)')
        mult=numero(raw,r'(?:Multiples|Mult\.)\s*:\s*([\d,]+)')
        sku=campo(raw,r'Mouser\s*(?:Part )?#\s*:\s*(?:\[Input\]\s*)*([\w./-]+)')
        pacote=campo(raw,r'Packaging:\s*(?:\[Input\]\s*)?\|\s*([^|\n]+)')
        pares=re.findall(r'\[Button:\s*([\d,]+)\]\s*\$([\d,.]+)',raw)
        if not pares: pares=re.findall(r'(?m)^\s*([\d,]+)\s*:?\s*\|\s*\$([\d,.]+)',raw)
        if not pares: pares=re.findall(r'(?m)^\s*\*\s*([\d,]+):\s*\$([\d,.]+)',raw)
    if not produto and not pares: return None
    tiers={}
    for n,v in pares:
        qty=int(n.replace(',',''))
        if qty not in tiers: tiers[qty]=v.replace(',','')
    if tiers:
        minimo=minimo or min(tiers)
        if minimo==1 and min(tiers)==1: mult=mult or 1
    if pacote:
        pacote=pacote.replace('[Input]','').strip()
        if not pacote or len(pacote)>70: pacote=None
    return dict(url=url,estoque=estoque,faixas=sorted(tiers.items()),moeda='USD' if tiers else None,
                minimo=minimo,multiplo=mult,embalagem=pacote,sku=sku,ciclo=ciclo,captura=idade,
                situacao='Estoque publicado igual a zero' if estoque==0 else 'Página localizada, dados incompletos')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cache',type=Path,required=True); ap.add_argument('--dados',type=Path,required=True)
    ap.add_argument('--data',required=True); ap.add_argument('--piloto',action='store_true')
    a=ap.parse_args(); base=itens()
    candidatos=ler(a.dados/'candidatos.json',[])
    fabricantes={(c['linha'],c['mpn']):c.get('fabricante',base[c['linha']][5]) for c in candidatos}
    jobs=fila(base,candidatos,a.piloto)
    for loja in LOJAS:
        path=a.dados/(loja+'.json'); dados=ler(path,{})
        for job in jobs:
            if job['loja']!=loja: continue
            mpn=job['mpn']; slug=re.sub(r'[^A-Za-z0-9.-]','_',mpn)
            arquivos=sorted(a.cache.glob(loja+'_'+slug+'_*.txt'))
            if not arquivos: continue
            fontes=[]
            fabricante=fabricantes.get((job['linha'],mpn),base[job['linha']][5])
            for f in arquivos:
                for bloco in re.split(r'-{50,}\s*\n',f.read_text()):
                    oferta=extrair(bloco,mpn,loja,marcas(fabricante))
                    if oferta: fontes.append(oferta)
            if fontes:
                d=selecionar(fontes,base[job['linha']][1])
                d['fabricante']=fabricante
            else:
                if dados.get(mpn,{}).get('fabricante') and not any(f.name.endswith('_busca.txt') for f in arquivos):
                    continue
                d=dict(situacao='MPN exato sem oferta identificada na consulta',url=CHAVES[loja]+quote(mpn,safe=''))
            d['consulta']=a.data
            dados[mpn]={k:v for k,v in d.items() if v is not None}
        tmp=path.with_suffix('.tmp'); tmp.write_text(json.dumps(dados,ensure_ascii=False,indent=2,sort_keys=True)+'\n'); tmp.replace(path)

if __name__=='__main__': main()
