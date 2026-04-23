import unittest
import asyncio
import os
import sys
from src.entorno import Entorno

class TestEntorno(unittest.TestCase):
    def setUp(self):
        self.entorno = Entorno(sys.argv[0])

    def test_properties_exist(self):
        """Verifica que todas las propiedades requeridas existan."""
        self.assertTrue(hasattr(self.entorno, 'sistema'))
        self.assertTrue(hasattr(self.entorno, 'id_so'))
        self.assertTrue(hasattr(self.entorno, 'host'))
        self.assertTrue(hasattr(self.entorno, 'aplicacion'))
        self.assertTrue(hasattr(self.entorno, 'nombre'))
        self.assertTrue(hasattr(self.entorno, 'width'))
        self.assertTrue(hasattr(self.entorno, 'height'))

    def test_platform_mapping(self):
        """Verifica que el mapeo de plataforma sea coherente con el SO actual."""
        if sys.platform == "win32":
            self.assertEqual(self.entorno.id_so, 1)
            self.assertEqual(self.entorno.sistema, "Windows")
        elif sys.platform.startswith("linux"):
            # Podría ser Linux o ChromeOS, pero al menos no debe ser Windows
            self.assertIn(self.entorno.id_so, [2, 3])

    def test_sid_formats(self):
        """Verifica los formatos de sid() y sidc()."""
        sid = self.entorno.sid()
        sidc = self.entorno.sidc()
        self.assertTrue(sid.startswith("*"))
        self.assertEqual(len(sid), 11) # *YYMMDDHHmm = 1 + 10 = 11
        self.assertTrue(sidc.startswith("*"))
        self.assertEqual(len(sidc), 13) # *YYMMDDHHmmss = 1 + 12 = 13

    def test_async_methods(self):
        """Prueba los métodos asíncronos."""
        async def run_async_tests():
            wmic_available = await self.entorno.check_wmic()
            if sys.platform == "win32":
                self.assertIsInstance(wmic_available, bool)
            
            # El serial depende del hardware, verificamos que retorne un string (o None si falla pero manejado)
            serial = await self.entorno.get_serial()
            self.assertIsInstance(serial, (str, type(None)))

        asyncio.run(run_async_tests())

if __name__ == "__main__":
    unittest.main()
