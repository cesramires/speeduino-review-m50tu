"""Monta a fila de novas buscas ou de leitura de páginas com dados incompletos."""
import argparse
from pathlib import Path
import json
from cotar import itens, custo, fila, ler, ler_ofertas
from extrair import codigos

def tarefas(dados, modo):
    base=itens()
    candidatos=ler(dados/'candidatos.json',[])
    lojas=ler_ofertas(dados)
    for j in fila(base,candidatos,False):
        n,loja,m=j['linha'],j['loja'],j['mpn']; d=lojas[loja].get(m,{})
        if d.get('estoque')==0 or (custo(base[n][1],d) and d.get('estoque') is not None): continue
        if modo=='produto':
            if loja!='LCSC' or not d.get('sku'): continue
            j['url']='https://www.lcsc.com/product-detail/'+d['sku']+'.html'
        elif modo=='pagina':
            if d.get('sku') and loja=='LCSC':
                url='https://www.lcsc.com/product-image/'+d['sku']+'.html'
            elif d.get('url') and 'localizada' in d.get('situacao',''):
                url=d['url']
            else: continue
            j['url']=url
        else:
            c=next((x for x in candidatos if x['linha']==n and x['mpn']==m),{})
            j['fabricante']=c.get('fabricante',base[n][5]).split(' (')[0]
            j['termos']=codigos(m)[-1] if len(codigos(m))>1 else m
        yield j

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dados',type=Path,required=True)
    ap.add_argument('modo',choices=('pagina','simples','produto'))
    a=ap.parse_args(); print(json.dumps(list(tarefas(a.dados,a.modo))))
