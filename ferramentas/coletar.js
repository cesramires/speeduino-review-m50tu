// Coletor para o ambiente functions.exec do Codex. A fila vem de cotar.py fila.
// Salva capturas em cache e permite retomar cada par distribuidor / MPN.
async ({tools, jobs, dir, modo='busca', dados, dia, python='python3'}) => {
  const quote = s => "'" + s.replaceAll("'", "'\\''") + "'";
  const domains = {DigiKey:'www.digikey.com',Mouser:'www.mouser.com',LCSC:'www.lcsc.com'};
  const out = [];
  for (let i=0;i<jobs.length;i+=5) {
    const batch = await Promise.allSettled(jobs.slice(i,i+5).map(async job => {
      const {loja,mpn} = job;
      const file = dir+'/'+loja+'_'+mpn.replace(/[^A-Za-z0-9.-]/g,'_')+'_'+modo+'.txt';
      const cached = await tools.exec_command({cmd:'test -s '+quote(file)});
      if(cached.exit_code===0) return {loja,mpn,cache:true};
      const domain=domains[loja];
      if(!domain) throw Error('Loja desconhecida');
      const q='"'+mpn+'" '+(loja==='Mouser'?'Minimum Multiples In Stock Unit Price $':loja==='LCSC'?'In Stock Pricing Quantity Unit Price $':'In-Stock All prices are in USD Quantity Unit Price');
      const simples=modo==='simples';
      const busca = simples || modo==='busca';
      const args=busca?{search_query:[{q:simples?((job.termos||mpn)+' '+(job.fabricante||'')+' '+loja):q,domains:[domain]}],response_length:'medium'}:
        {find:[{ref_id:job.url,pattern:loja==='DigiKey'?'All prices are in USD':loja==='Mouser'?'Unit Price':'Unit Price'}],response_length:'long'};
      const result=await tools.web__run(args);
      const body=typeof result==='string'?result:JSON.stringify(result);
      if(!body.trim() && !busca) throw Error('Resposta vazia');
      const exec=await tools.exec_command({cmd:'printf %s '+quote(body || 'Busca sem resultados')+' > '+quote(file+'.tmp')+' && mv '+quote(file+'.tmp')+' '+quote(file)});
      if(exec.exit_code!==0) throw Error(exec.output);
      return {loja,mpn,bytes:body.length};
    }));
    if(dados && dia) {
      const ck=await tools.exec_command({cmd:[python,'ferramentas/checkpoint.py','--dados',dados,'--cache',dir,'--data',dia].map(quote).join(' ')});
      if(ck.exit_code!==0) throw Error(ck.output);
    }
    out.push(...batch.map(v=>v.status==='fulfilled'?v.value:{erro:String(v.reason)}));
  }
  return out;
}
