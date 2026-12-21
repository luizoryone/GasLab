from pathlib import Path
import unittest,tempfile,shutil
from dataclasses import replace,FrozenInstanceError
from motor import *
from busca import responder,EmbedderHash,local
from leitura import extrair
from unittest.mock import patch
class Laboratorio(unittest.TestCase):
    def test_fronteiras(self):
        for q,total in [(0,800),(9,3500),(10,3800),(11,4200),(20,7800),(21,8300),(25,10300)]:
            f=replace(exemplo,atual=120+q,consumo=q)
            self.assertEqual(auditar(f,confirmado=True)['registro']['esperado'],total)
    def test_centavos(self):
        for valor,delta in [('102.98',-2),('102.99',-1),('103.00',0),('103.01',1),('103.02',2)]:
            r=auditar(replace(exemplo,cobrado=valor),confirmado=True)['registro']
            self.assertEqual((r['delta'],r['status']),(delta,'CONFERE' if abs(delta)<=1 else 'DIVERGE'))
    def test_invalido(self):
        for k,v in [('mes','2025-01'),('mes','2026-13'),('atual',119),('consumo',True),('anterior',-1),('cobrado','1.234')]:
            with self.assertRaises(ValueError): auditar(replace(exemplo,**{k:v}),confirmado=True)
    def test_revisao(self):
        with self.assertRaises(ValueError): auditar(exemplo)
    def test_congelado(self):
        with self.assertRaises(FrozenInstanceError): exemplo.consumo=0
    def test_fonte(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            shutil.copytree(D/'normas',p/'normas')
            shutil.copy(D/'edicao.json',p)
            (p/'normas/N03.pdf').write_bytes(b'x')
            with self.assertRaises(ValueError): verificar(p)
    def test_laudo(self):
        a=auditar(exemplo,confirmado=True)
        self.assertTrue(conferir(a))
        a['registro']['esperado']=0
        a['embeddedHash']=sha(canon(a['registro']))
        self.assertFalse(conferir(a))
    def test_leitura(self):
        self.assertEqual(extrair('ATUAL 20\nATUAL 30\nCOBRADO 8,00'),{'cobrado':'8.00'})
    def test_vetor(self):
        self.assertEqual(EmbedderHash('Medição'),EmbedderHash('medicao'))
        self.assertAlmostEqual(sum(x*x for x in EmbedderHash('parcela fixa')),1)
    def test_auditor(self):
        for p in [{'fonte':'N99'},{'fonte':'N04.2','total':0},None]:
            self.assertTrue(responder('tolerância',lambda q,o:p).startswith('RESERVA'))
    def test_abstencao(self):
        self.assertTrue(responder('xyzzy',mes='2027-01').startswith('REVISAR'))
        self.assertTrue(responder('tolerância',lambda q,o:{'fonte':'REVER'}).startswith('REVISAR'))
    def test_local_simulado(self):
        with patch('http.client.HTTPConnection') as c:
            r=c.return_value.getresponse.return_value
            r.status=200
            r.read.return_value=json.dumps({'response':json.dumps({'fonte':'N04.2'})}).encode()
            self.assertIn('SELEÇÃO VALIDADA',responder('tolerância',lambda q,o:local(q,o,'teste')))
if __name__=='__main__': unittest.main()
