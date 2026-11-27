
# ==========================================
# PRUEBAS AUTOMATICAS DEL SISTEMA
# ==========================================

import unittest
from busqueda import buscar_ruta


class PruebasTransMilenio(unittest.TestCase):

    # Prueba 1: ruta entre estaciones existentes
    def test_ruta_portal_norte_calle100(self):

        ruta = buscar_ruta("Portal Norte", "Calle 100")

        self.assertIsNotNone(ruta)
        self.assertEqual(ruta[0], "Portal Norte")
        self.assertEqual(ruta[-1], "Calle 100")
        self.assertEqual(len(ruta), 5)

    # Prueba 2: otra ruta valida
    def test_ruta_heroes_museo(self):

        ruta = buscar_ruta("Héroes", "Museo Nacional")

        self.assertIsNotNone(ruta)
        self.assertEqual(ruta[0], "Héroes")
        self.assertEqual(ruta[-1], "Museo Nacional")

    # Prueba 3: estacion inexistente
    def test_estacion_inexistente(self):

        ruta = buscar_ruta("Portal Norte", "Estacion XYZ")

        self.assertIsNone(ruta)

    # Prueba 4: origen inexistente
    def test_origen_inexistente(self):

        ruta = buscar_ruta("Estacion XYZ", "Museo Nacional")

        self.assertIsNone(ruta)

    # Prueba 5: origen y destino iguales
    def test_misma_estacion(self):

        ruta = buscar_ruta("Portal Norte", "Portal Norte")

        self.assertEqual(ruta, ["Portal Norte"])
    
    # Prueba 6: verificar una ruta valida
    def test_ruta_valida(self):

        from conocimiento import ruta_valida

        ruta = [
            "Portal Norte",
            "Toberin",
            "Calle 127"
        ]

        self.assertTrue(ruta_valida(ruta))


    # Prueba 7: verificar una ruta invalida
    def test_ruta_invalida(self):

        from conocimiento import ruta_valida

        ruta = [
            "Portal Norte",
            "Museo Nacional"
        ]

        self.assertFalse(ruta_valida(ruta))




if __name__ == "__main__":

    unittest.main(verbosity=2)
