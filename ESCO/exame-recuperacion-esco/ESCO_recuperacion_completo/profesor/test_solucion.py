import unittest
from copy import deepcopy
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from solucion import *

class PruebasExamen(unittest.TestCase):
    def test_tarifas(self):
        for servicio, destino, tarifa in [("EXPRESS","NACIONAL",2.5), ("EXPRESS","INTERNACIONAL",4), ("ESTANDAR","NACIONAL",1.5), ("ESTANDAR","INTERNACIONAL",2.5)]:
            with self.subTest(servicio=servicio, destino=destino):
                self.assertEqual(calcular_tarifa(servicio,destino),tarifa)
        self.assertIsNone(calcular_tarifa("OTRO","NACIONAL"))

    def test_coste(self):
        self.assertAlmostEqual(calcular_coste_envio("EXPRESS","NACIONAL",25,"EMPRESA"),58.4375)
        self.assertAlmostEqual(calcular_coste_envio("ESTANDAR","NACIONAL",20,"PARTICULAR"),30)
        self.assertAlmostEqual(calcular_coste_envio("ESTANDAR","NACIONAL",21,"PARTICULAR"),34.65)
        self.assertAlmostEqual(calcular_coste_envio("EXPRESS","NACIONAL",10,"PREMIUM"),21.25)
        self.assertIsNone(calcular_coste_envio("EXPRESS","OTRO",10,"PREMIUM"))

    def test_auditoria(self):
        original = deepcopy(REGISTROS_ENVIOS)
        v,d,r = auditar_envios(REGISTROS_ENVIOS)
        self.assertEqual([e['id_envio'] for e in v], ['ENV-101','ENV-103','ENV-104','ENV-105','ENV-106','ENV-107'])
        self.assertEqual(d, {'NACIONAL','INTERNACIONAL'})
        self.assertEqual(r, {'ENV-103':25,'ENV-105':18,'ENV-106':25})
        self.assertEqual(REGISTROS_ENVIOS, original)
        self.assertEqual(auditar_envios([]), ([],set(),{}))
        self.assertEqual(auditar_envios([dict(v[0],distancia_km=0),dict(v[0],peso_kg=0)])[0], [])

    def test_busqueda(self):
        v = auditar_envios(REGISTROS_ENVIOS)[0]
        self.assertEqual(buscar_primer_pendiente(v),'ENV-104')
        self.assertIsNone(buscar_primer_pendiente([]))
        self.assertIsNone(buscar_primer_pendiente([dict(v[2],distancia_km=200)]))
        self.assertEqual(buscar_primer_pendiente([dict(v[2],id_envio='A'),dict(v[2],id_envio='B')]),'A')

    def test_informe(self):
        v = auditar_envios(REGISTROS_ENVIOS)[0]
        original = deepcopy(v)
        informe = generar_informe_envios('Informe',*v,centro='Lugo',responsable='Ana')
        for t in ['Informe','Número de envíos: 6','98.50','16.42','centro: Lugo','responsable: Ana']:
            self.assertIn(t,informe)
        self.assertIn('Peso medio: 0.00',generar_informe_envios('Vacío'))
        self.assertEqual(v,original)

    def test_transformacion(self):
        v = auditar_envios(REGISTROS_ENVIOS)[0]
        original = deepcopy(v)
        g,o = analizar_envios(v)
        self.assertEqual(g,[12500,25000,8000,18000,25000,10000])
        self.assertEqual([e['id_envio'] for e in o],['ENV-103','ENV-104','ENV-107','ENV-106','ENV-101','ENV-105'])
        self.assertEqual(v,original)
        self.assertEqual(analizar_envios([]),([],[]))

    def test_recursividad(self):
        for estructura, minimo, esperado in [(ALMACEN,20,4),(ALMACEN,45,1),(ALMACEN,46,0),([],20,0),(20,20,1),([[],[20,[19,21]]],20,2)]:
            with self.subTest(estructura=estructura,minimo=minimo):
                self.assertEqual(contar_mercancias_pesadas(estructura,minimo),esperado)

    def test_excepciones(self):
        self.assertTrue(issubclass(DatosInvalidosError,SmartLogisticsError))
        self.assertTrue(issubclass(EnvioFueraDeRangoError,SmartLogisticsError))
        self.assertIsInstance(procesar_registro_individual(LOTE_REGISTROS[0]),float)
        for indice,causa in [(1,ValueError),(3,KeyError),(4,TypeError)]:
            with self.assertRaises(DatosInvalidosError) as ctx:
                procesar_registro_individual(LOTE_REGISTROS[indice])
            self.assertIsInstance(ctx.exception.__cause__,causa)
        for indice in [2,5]:
            with self.assertRaises(EnvioFueraDeRangoError):
                procesar_registro_individual(LOTE_REGISTROS[indice])

    def test_lote(self):
        salida=StringIO()
        with redirect_stdout(salida):
            self.assertEqual(procesar_lote_envios(LOTE_REGISTROS),(2,32.5))
            self.assertEqual(procesar_lote_envios([]),(0,0.0))
        self.assertEqual(salida.getvalue().count('Procesamiento del registro finalizado.'),7)
        with patch('solucion.procesar_registro_individual',side_effect=SmartLogisticsError('prueba')):
            with redirect_stdout(StringIO()):
                self.assertEqual(procesar_lote_envios([{}]),(0,0.0))

if __name__ == '__main__':
    unittest.main(verbosity=2)
