"""Comparação pareada. A tarefa é escolher um documento entre quatro."""
import json,random,math,statistics
from motor import D,auditar,Fatos
from busca import buscar,indice,tokens
def comparar(a,b):
    # Indicadores booleanos de acerto sobre exatamente as mesmas perguntas.
    u=sum(x and not y for x,y in zip(a,b))
    v=sum(y and not x for x,y in zip(a,b))
    n=u+v
    p=min(1,2*sum(math.comb(n,i) for i in range(min(u,v)+1))/2**n)
    rng=random.Random(42)
    diferencas=[int(y)-int(x) for x,y in zip(a,b)]
    dist=sorted(sum(rng.choices(diferencas,k=len(a)))/len(a) for _ in range(10000))
    return dict(so_A=u,so_B=v,p=p,intervalo_B_menos_A=[dist[249],dist[9749]])

def metricas(y,p):
    classes=sorted(set(y))
    f=[]
    for k in classes:
        vp=sum(t==r==k for t,r in zip(y,p))
        f.append(2*vp/(y.count(k)+p.count(k)))
    observado=sum(t==r for t,r in zip(y,p))/len(y)
    acaso=sum(y.count(k)*p.count(k) for k in classes)/len(y)**2
    return dict(acertos=sum(t==r for t,r in zip(y,p)),macro_f1=round(statistics.mean(f),4),
                kappa=round((observado-acaso)/(1-acaso),4))

def executar():
    from sklearn.pipeline import make_pipeline
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    base=indice()
    dados=[]
    for i,linha in enumerate((D/'perguntas.txt').read_text(encoding='utf8').splitlines(),1):
        for j,q in enumerate(linha.split('|')):
            grupo='treino' if j<8 else 'validacao' if j<12 else 'teste'
            dados.append(dict(q=q,alvo=f'N0{i}',grupo=grupo))
    treino=[x for x in dados if x['grupo']=='treino']
    resultados={}
    for tipo in ['word','char_wb']:
        clf=make_pipeline(TfidfVectorizer(analyzer=tipo,ngram_range=(1,2) if tipo=='word' else (3,5),strip_accents='unicode'),LogisticRegression(max_iter=500))
        clf.fit([x['q'] for x in treino],[x['alvo'] for x in treino])
        for x in dados: x[tipo]=str(clf.predict([x['q']])[0])
    for x in dados:
        for modo in ['lexico','hash','hibrido']:
            lista=buscar(x['q'],modo,base)
            x[modo]=lista[0][1][:3] if lista else 'REVER'
    for grupo in ['validacao','teste']:
        lote=[x for x in dados if x['grupo']==grupo]
        y=[x['alvo'] for x in lote]
        resultados[grupo]={k:metricas(y,[x[k] for x in lote]) for k in ['lexico','hash','hibrido','word','char_wb']}
        resultados[grupo]['hash_vs_hibrido']=comparar(*[[x[k]==x['alvo'] for x in lote] for k in ['hash','hibrido']])
    (D/'saida/perguntas.json').write_text(json.dumps(dados,indent=2,ensure_ascii=False),encoding='utf8')
    faturas=[json.loads(l) for l in (D/'base/rotulos.jsonl').read_text().splitlines()]
    for x in faturas:
        r=auditar(Fatos(**x['fatos']),confirmado=True)['registro']
        for k in ['esperado','delta','status']:
            if r[k]!=x[k]: raise AssertionError((x,k))
    resultados['faturas_estruturadas']=len(faturas)
    s=json.dumps(resultados,indent=2)
    (D/'saida/metricas.json').write_text(s,encoding='utf8')
    print(s)
if __name__=='__main__': executar()
