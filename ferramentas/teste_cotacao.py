import unittest
from decimal import Decimal
from cotar import custo
from extrair import extrair

class TesteCotacao(unittest.TestCase):
    def test_desconto_com_excedente(self):
        dados=dict(minimo=1,multiplo=1,estoque=200,faixas=[[1,'0.10'],[10,'0.042'],[25,'0.031']])
        self.assertEqual(custo(21,dados)[:2],(Decimal('0.78'),25))
        dados['estoque']=22
        self.assertEqual(custo(21,dados)[:2],(Decimal('0.88'),21))
        dados['estoque']=20
        self.assertIsNone(custo(21,dados))

    def test_minimo_e_multiplo(self):
        d=dict(minimo=10,multiplo=5,faixas=[[10,'0.17']])
        self.assertEqual(custo(13,d)[:2],(Decimal('2.55'),15))
        del d['multiplo']
        self.assertIsNone(custo(13,d))
        self.assertEqual(custo(3,d)[:2],(Decimal('1.70'),10))

    def test_codigo_parecido_nao_serve(self):
        b='C317C103K5R5TA7301 KEMET (https://www.digikey.com/en/products/detail/kemet/C317C103K5R5TA7301/1)\nIn-Stock: 15'
        self.assertIsNone(extrair(b,'C317C103K5R5TA','DigiKey'))

    def test_estoque_zero(self):
        d=dict(estoque=0,minimo=1,multiplo=1,faixas=[[1,'0.50']])
        self.assertIsNone(custo(1,d))

if __name__=='__main__': unittest.main()
