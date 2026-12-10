"""Consolida o cache da rodada sob trava e grava o estado recuperável no projeto."""
import argparse
import fcntl
import json
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone
from cotar import LOJAS, custo, fila, itens, ler, ler_ofertas

def salvar(dados, cache, dia):
    dados.mkdir(parents=True,exist_ok=True)
    cache.mkdir(parents=True,exist_ok=True)
    # A trava pertence ao diretório da rodada, mesmo se houver dois coletores.
    with (dados/'.checkpoint.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        subprocess.run([sys.executable,str(Path(__file__).with_name('extrair.py')),
                        '--dados',str(dados),'--cache',str(cache),'--data',dia],check=True)
        base=itens(); candidatos=ler(dados/'candidatos.json',[])
        jobs=fila(base,candidatos,False); resumo={}
        por_loja=ler_ofertas(dados)
        for loja in LOJAS:
            ofertas=por_loja[loja]
            lista=[j for j in jobs if j['loja']==loja]
            faltam=[j['mpn'] for j in lista if j['mpn'] not in ofertas]
            com_preco=sum(bool(custo(base[j['linha']][1],ofertas.get(j['mpn'],{}))
                               and ofertas[j['mpn']].get('estoque') is not None) for j in lista)
            resumo[loja]=dict(previstas=len(lista),consultadas=len(lista)-len(faltam),
                              com_preco_e_saldo=com_preco,sem_primeira_consulta=faltam)
        info=dict(atualizado_utc=datetime.now(timezone.utc).isoformat(timespec='seconds'),data_consulta=dia,
                  linhas=len(base),unidades=sum(r[1] for r in base.values()),candidatos=len(candidatos),lojas=resumo)
        tmp=dados/'progresso.tmp'; tmp.write_text(json.dumps(info,ensure_ascii=False,indent=2)+'\n')
        tmp.replace(dados/'progresso.json')
    return info

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dados',type=Path,required=True); ap.add_argument('--cache',type=Path,required=True); ap.add_argument('--data',required=True)
    a=ap.parse_args(); print(json.dumps(salvar(a.dados,a.cache,a.data),ensure_ascii=False))
