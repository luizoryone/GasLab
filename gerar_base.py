"""Gabarito independente do motor. Use somente dados artificiais."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
B=Path(__file__).resolve().parent/'base'
def fonte(nome,t):
    for s in [nome, 'C:/Windows/Fonts/'+('cour.ttf' if 'Mono' in nome else 'arial.ttf'),'/System/Library/Fonts/Supplemental/Arial.ttf']:
        try: return ImageFont.truetype(s,t)
        except OSError: pass
    raise RuntimeError('Instale DejaVu Sans e DejaVu Sans Mono.')
def gerar():
    linhas=[]
    for i in range(60):
        grupo='treino' if i<36 else 'validacao' if i<48 else 'teste'
        pasta=B/grupo
        pasta.mkdir(exist_ok=True)
        j=i%12
        q=[0,1,9,10,11,19,20,21,25,30,44,70][j]
        a=138+17*i
        # Oráculo por segmentos em centavos, independente do laço de faixas.
        bruto=800+(300*q if q<=10 else 3000+400*(q-10) if q<=20 else 7000+500*(q-20))
        delta=[0,1,-2,0,100,-1,2,0,300,-50,0,10][j]
        fatos=dict(mes=f'2026-{1+i//5:02}',anterior=a,atual=a+q,consumo=q,cobrado=f'{(bruto+delta)//100}.{(bruto+delta)%100:02}')
        codigo=f'G{i+1:03}'
        estilo=i//12
        im=Image.new('RGB',(1000,1000),'#fafafa')
        d=ImageDraw.Draw(im)
        d.rectangle((0,0,1000,150),'#113549')
        d.text((65,40),f'GAS LAB    /    {codigo}',font=fonte('DejaVuSans.ttf',48),fill='white')
        d.text((65,190),'FATURA RESIDENCIAL    |    SIMULACAO',font=fonte('DejaVuSans.ttf',32),fill='#124956')
        campos=list(fatos.items())
        if estilo%2: campos=campos[:1]+campos[3:]+campos[1:3]
        for k,(ch,v) in enumerate(campos):
            y=300+112*k
            d.line((65,y-20,920,y-20),fill='#b8d8d8',width=2)
            f=fonte('DejaVuSansMono.ttf' if estilo%2==0 else 'DejaVuSans.ttf',42)
            d.text((75,y),ch.upper(),font=f,fill='#142932')
            d.text((545 if estilo!=4 else 655,y),str(v).replace('.',','),font=f,fill='#142932')
        d.text((65,910),'Leituras e consumo em m3   /   Cobrado em reais',font=fonte('DejaVuSans.ttf',28),fill='#125451')
        efeito=['limpa','inclinada','reduzida'][j%3]
        if efeito=='inclinada': im=im.rotate(2.3,resample=Image.Resampling.BICUBIC,fillcolor='white')
        if efeito=='reduzida': im=im.resize((390,390)).filter(ImageFilter.GaussianBlur(.8))
        im.save(pasta/(codigo+'.png'))
        if j==0: im.convert('RGB').save(pasta/(codigo+'.pdf'),resolution=120)
        linhas.append(dict(arquivo=f'{grupo}/{codigo}.png',grupo=grupo,layout=estilo,efeito=efeito,fatos=fatos,esperado=bruto,delta=delta,status='CONFERE' if abs(delta)<=1 else 'DIVERGE'))
    (B/'rotulos.jsonl').write_text(''.join(json.dumps(x)+'\n' for x in linhas),encoding='utf8')
if __name__=='__main__': gerar()
