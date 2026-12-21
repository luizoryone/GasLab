"""Publicação manual de uma edição didática. Não execute para 'consertar' uma falha de integridade."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
def sha(b): return hashlib.sha256(b).hexdigest()
def canon(obj): return json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
dados=[
('Medição e vigência','Como determinar o volume consumido?',
['A classe residencial usa as leituras inteiras do medidor em metros cúbicos (m³).','O consumo é a leitura atual menos a leitura anterior. Exija igualdade com o volume declarado.','A competência vai de janeiro a dezembro de 2026. Leituras negativas, regressão ou dados incompatíveis exigem revisão.'],
'Medidor anterior em 120 e atual em 145. A diferença é 25 m³. Se a fatura informar 24 m³, interrompa a análise.'),
('Faixas progressivas','Quanto custa cada parte do consumo?',
['A primeira faixa cobre os primeiros 10 m³ a R$ 3,00 por m³.','A segunda faixa cobre somente o excedente de 10 até 20 m³ a R$ 4,00 por m³.','A terceira faixa cobra R$ 5,00 por m³ apenas sobre a parcela acima de 20 m³. Some as parcelas.'],
'Para 25 m³, distribua 10, 10 e 5 m³. As parcelas são R$ 30,00, R$ 40,00 e R$ 25,00. O subtotal é R$ 95,00.'),
('Parcela fixa e total','O que se soma à parte variável?',
['Some uma tarifa fixa de disponibilidade de R$ 8,00 por mês, inclusive com consumo zero.','O valor esperado é a soma das faixas e da parcela fixa. Não há imposto, desconto, multa ou juros nesta simulação.','Calcule em centavos inteiros. O valor cobrado é não negativo e tem duas casas decimais.'],
'Com subtotal de R$ 95,00 e disponibilidade de R$ 8,00, o total esperado é R$ 103,00. Sem consumo, permanece R$ 8,00.'),
('Conferência e revisão','Quando sinalizar uma divergência?',
['Calcule a diferença assinada subtraindo o total esperado do cobrado. Sinal positivo indica cobrança a maior.','A tolerância é de um centavo, inclusive. Até esse limite em módulo, registre CONFERE. Acima, registre DIVERGE.','Sem confirmação dos campos, com regra ausente ou fora da vigência, suspenda o cálculo para revisão humana.'],
'Com R$ 106,00 cobrados e R$ 103,00 esperados, há R$ 3,00 a maior. Com R$ 103,01, registre CONFERE e preserve a diferença.')]
def publicar():
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.lib.utils import simpleSplit
    manifesto={}
    for i,(titulo,pergunta,itens,exemplo) in enumerate(dados,1):
        nome=f'N0{i}'
        corpo=dict(id=nome,titulo=titulo,pergunta=pergunta,itens=itens,exemplo=exemplo)
        h=sha(canon(corpo))
        p=D/'normas'/(nome+'.pdf')
        c=Canvas(str(p),pagesize=(595,842),invariant=1)
        c.setTitle(titulo)
        c.setSubject('embeddedHash='+h)
        def bloco(x,y,t,tam=12,cor='#15364A',b=False,w=475):
            f='Helvetica-Bold' if b else 'Helvetica'
            c.setFillColor(cor); c.setFont(f,tam)
            for linha in simpleSplit(t,f,tam,w):
                c.drawString(x,y,linha); y-=tam*1.42
            return y
        c.setFillColor('#123347'); c.rect(0,660,595,182,fill=1,stroke=0)
        bloco(44,791,'GÁS LAB    /    CADERNO DE REGRAS                                     '+nome+'    ·    1 / 1',11,'#78E4D0',True,520)
        bloco(44,737,titulo,29,'#ffffff',True,520)
        bloco(44,695,'RESIDENCIAL     /     JAN A DEZ 2026     /     EDIÇÃO DIDÁTICA 01',11,'#ffffff')
        bloco(44,607,pergunta,18,b=True,w=510)
        for j,item in enumerate(itens):
            y=553-91*j
            bloco(44,y,f'{i}.{j+1}',14,'#00756B',True)
            assert bloco(90,y,item,13,w=451)>y-89
        c.setFillColor('#E5F5F0'); c.roundRect(40,154,515,127,12,fill=1,stroke=0)
        bloco(58,251,'EXEMPLO RESOLVIDO',10,'#006860',True)
        assert bloco(58,222,exemplo,13)>155
        bloco(44,110,'Simulação fictícia de gás canalizado  /  Sem validade comercial ou regulatória',11,b=True,w=520)
        bloco(44,73,'embeddedHash  /  SHA-256 do conteúdo estruturado',9)
        bloco(44,53,h,9)
        c.save()
        manifesto[nome]=dict(corpo=corpo,embeddedHash=h,arquivo=sha(p.read_bytes()))
    (D/'edicao.json').write_text(json.dumps(manifesto,ensure_ascii=False,indent=2),encoding='utf8')
    print('Referência para revisão manual em motor.py',sha((D/'edicao.json').read_bytes()))
if __name__=='__main__': publicar()
