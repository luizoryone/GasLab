"""Leitura experimental. Nenhuma saída é confirmada automaticamente."""
import re,subprocess,os,json,statistics,time
from pathlib import Path

D=Path(__file__).resolve().parent
os.environ.setdefault('OMP_THREAD_LIMIT','1')

def ler(imagem,modo=6):
    import fitz
    with fitz.open(imagem) as doc:
        if len(doc)!=1: raise ValueError('Use uma página')
        texto=doc[0].get_text()
        if not texto.strip():
            dados=doc[0].get_pixmap(matrix=fitz.Matrix(2,2)).tobytes('png')
            texto=subprocess.run(['tesseract','stdin','stdout','-l','eng','--psm',str(modo)],input=dados,capture_output=True,check=True).stdout.decode()
    return texto,extrair(texto)
def extrair(texto):
    # Um campo duplicado ou ausente impede o preenchimento completo.
    saida={}
    for nome,padrao in [('mes',r'[0-9]{4}-[0-9]{2}'),('anterior',r'[0-9]+'),('atual',r'[0-9]+'),('consumo',r'[0-9]+'),('cobrado',r'[0-9]+[.,][0-9]{2}')]:
        achados=re.findall(r'(?im)^[ \t]*'+nome+r'\s+('+padrao+r')[ \t]*$',texto)
        if len(achados)==1:
            valor=achados[0].replace(',','.')
            saida[nome]=valor if nome in ('mes','cobrado') else int(valor)
    return saida
def avaliar():
    registros=[]
    for linha in (D/'base/rotulos.jsonl').read_text().splitlines():
        x=json.loads(linha)
        for modo in [6,11]:
            inicio=time.perf_counter()
            bruto,proposta=ler(D/'base'/x['arquivo'],modo)
            acertos=sum(proposta.get(k)==v for k,v in x['fatos'].items())
            registros.append(dict(arquivo=x['arquivo'],grupo=x['grupo'],modo=modo,ms=round((time.perf_counter()-inicio)*1000),acertos=acertos,bruto=bruto,proposta=proposta))
    (D/'saida/leituras.json').write_text(json.dumps(registros,indent=2),encoding='utf8')
    for grupo in ['treino','validacao','teste']:
        for modo in [6,11]:
            linha=[r for r in registros if r['grupo']==grupo and r['modo']==modo]
            print(grupo,modo,len(linha),sum(r['acertos'] for r in linha),sum(r['acertos']==5 for r in linha),statistics.median(r['ms'] for r in linha))
if __name__=='__main__': avaliar()
