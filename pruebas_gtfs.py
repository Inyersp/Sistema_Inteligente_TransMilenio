
import unittest

from busqueda_gtfs import buscar_ruta
from conocimiento_gtfs import estaciones, ruta_valida


def obtener_id_estacion(nombre):
    for estacion_id, nombre_estacion in estaciones.items():
        if nombre_estacion.strip().lower() == nombre.lower():
            return estacion_id
    return None


class PruebasSistemaTransMilenio(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.portal_norte = obtener_id_estacion(
            "Portal Norte - Unicervantes"
        )
        cls.calle_100 = obtener_id_estacion(
            "Calle 100 - Marketmedios"
        )

    def test_estaciones_principales_existen(self):
        self.assertIsNotNone(self.portal_norte)
        self.assertIsNotNone(self.calle_100)

    def test_buscar_ruta(self):
        ruta = buscar_ruta(self.portal_norte, self.calle_100)
        self.assertIsNotNone(ruta)

    def test_origen_correcto(self):
        ruta = buscar_ruta(self.portal_norte, self.calle_100)
        self.assertEqual(ruta[0], self.portal_norte)

    def test_destino_correcto(self):
        ruta = buscar_ruta(self.portal_norte, self.calle_100)
        self.assertEqual(ruta[-1], self.calle_100)

    def test_ruta_valida(self):
        ruta = buscar_ruta(self.portal_norte, self.calle_100)
        self.assertTrue(ruta_valida(ruta))

    def test_estacion_inexistente(self):
        ruta = buscar_ruta(
            "ESTACION_INEXISTENTE",
            self.calle_100
        )
        self.assertIsNone(ruta)

    def test_estacion_sin_conexiones(self):
        estaciones_aisladas = [
            estacion_id
            for estacion_id in estaciones
            if estacion_id not in __import__(
                "conocimiento_gtfs"
            ).conexiones
        ]

        self.assertTrue(estaciones_aisladas)

        ruta = buscar_ruta(
            estaciones_aisladas[0],
            self.portal_norte
        )

        self.assertIsNone(ruta)


if __name__ == "__main__":
    unittest.main(verbosity=2)
