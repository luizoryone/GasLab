"""Execute depois de avaliar.py. Nenhum dado de fatura é enviado."""
import sys,json,time
from busca import responder,local
from motor import D
def comparar(modelo,grupo):
    perguntas=json.loads((D/'saida/perguntas.json').read_text(encoding='utf8'))
    linhas=[]
    for x in perguntas:
        if x['grupo']!=grupo: continue
        q=x['q']
        for nome,funcao in [('extrato',None),('modelo',lambda q,o:local(q,o,modelo))]:
            inicio=time.perf_counter()
            resposta=responder(q,funcao)
            campos=resposta.split(' | ')
            linhas.append(dict(pergunta=q,alvo=x['alvo'],metodo=nome,resposta=resposta,
                acerto=campos[1][:3]==x['alvo'],reserva=campos[0].startswith('RESERVA'),
                revisao=campos[0]=='REVISAR',ms=round(1000*(time.perf_counter()-inicio))))
    for nome in ('extrato','modelo'):
        lote=[l for l in linhas if l['metodo']==nome]
        print(nome,len(lote),{k:sum(l[k] for l in lote) for k in ('acerto','reserva','revisao','ms')})
    (D/'saida'/('local_'+grupo+'.json')).write_text(json.dumps(dict(modelo=modelo,linhas=linhas),ensure_ascii=False,indent=2),encoding='utf8')
if __name__=='__main__':
    if len(sys.argv)!=3 or sys.argv[2] not in ('validacao','teste'): sys.exit('Informe modelo e grupo validacao ou teste')
    comparar(*sys.argv[1:])
