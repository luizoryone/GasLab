"""Núcleo sem dependências externas. Todas as quantias internas são centavos."""
from dataclasses import dataclass,asdict
from normas import D,sha,canon
import re,json
EDICAO='fd5712ad5fa440cf57fbe4b71dc31c1214595d2c90def29f3f1cd77cba3efc27'
@dataclass(frozen=True)
class Fatos:
    mes:str
    anterior:int
    atual:int
    consumo:int
    cobrado:str

@dataclass(frozen=True)
class Regras:
    # N02, N03 e N04 transcritas e revisadas para a edição acima.
    faixas:tuple=((10,300),(20,400),(None,500))
    fixa:int=800
    tolerancia:int=1

def verificar(raiz=D):
    dados=(raiz/'edicao.json').read_bytes()
    if sha(dados)!=EDICAO: raise ValueError('Revisar edição')
    ed=json.loads(dados)
    for chave,v in ed.items():
        arquivo=(raiz/'normas'/(chave+'.pdf')).read_bytes()
        if sha(arquivo)!=v['arquivo'] or sha(canon(v['corpo']))!=v['embeddedHash']:
            raise ValueError('Revisar fonte '+chave)
    return ed

def validar(f):
    if type(f.mes)!=str or not re.fullmatch('2026-(0[1-9]|1[012])',f.mes):
        raise ValueError('Competência sem cobertura')
    if any(type(v)!=int or v<0 for v in (f.anterior,f.atual,f.consumo)) or f.atual-f.anterior!=f.consumo:
        raise ValueError('Revise leituras e consumo')
    if type(f.cobrado)!=str or not re.fullmatch(r'[0-9]+\.[0-9]{2}',f.cobrado):
        raise ValueError('Use reais como 106.00')
    return int(f.cobrado.replace('.',''))

def auditar(f,*,confirmado=False):
    if confirmado is not True: raise ValueError('Confirme os cinco campos')
    fontes=verificar()
    cobrado=validar(f)
    regra=Regras()
    inicio=0
    parcelas=[]
    for teto,preco in regra.faixas:
        # Cada degrau recebe só o volume que lhe pertence.
        fim=f.consumo if teto is None else min(f.consumo,teto)
        volume=max(0,fim-inicio)
        parcelas.append(dict(volume=volume,preco=preco,subtotal=volume*preco))
        inicio=fim
    esperado=sum(p['subtotal'] for p in parcelas)+regra.fixa
    delta=cobrado-esperado
    status='CONFERE' if abs(delta)<=regra.tolerancia else 'DIVERGE'
    registro=dict(fatos=asdict(f),parcelas=parcelas,fixa=regra.fixa,esperado=esperado,
                  delta=delta,status=status,edicao=EDICAO,motor='1.0',
                  fontes={k:v['arquivo'] for k,v in fontes.items()})
    return dict(registro=registro,embeddedHash=sha(canon(registro)))

def conferir(laudo):
    # Reexecutar detecta também um resultado falso com resumo recalculado.
    return laudo==auditar(Fatos(**laudo['registro']['fatos']),confirmado=True)

def reais(c):
    return ('-' if c<0 else '')+f'R$ {abs(c)//100},{abs(c)%100:02d}'

def explicar(laudo):
    if not conferir(laudo): raise ValueError('Registro inconsistente')
    r=laudo['registro']
    return (f"{r['status']} | {r['fatos']['consumo']} m³ (N01) | "+
            ' + '.join(reais(p['subtotal']) for p in r['parcelas'])+
            f" (N02) + {reais(r['fixa'])} (N03) = {reais(r['esperado'])}. "+
            f"Cobrado menos esperado = {reais(r['delta'])} (N04).")

exemplo=Fatos('2026-11',120,145,25,'106.00')
if __name__=='__main__':
    import sys
    f=exemplo
    if len(sys.argv)>1:
        from leitura import ler
        texto,campos=ler(sys.argv[1])
        print(texto,campos)
        print('Compare com a imagem. Enter mantém o valor exibido. Corrija se precisar.')
        for chave in Fatos.__annotations__:
            valor=input(f'{chave} [{campos.get(chave,"")}] ').strip() or str(campos.get(chave,''))
            campos[chave]=int(valor) if chave in ('anterior','atual','consumo') else valor.replace(',','.')
        f=Fatos(**campos)
        print(f)
        if input('Todos os campos conferidos? Digite SIM para calcular. ')!='SIM': sys.exit('Revisão pendente')
    laudo=auditar(f,confirmado=True)
    print(explicar(laudo))
    (D/'saida/laudo.json').write_text(json.dumps(laudo,indent=2),encoding='utf8')
