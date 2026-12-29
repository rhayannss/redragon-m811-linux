"""Escolha do dispositivo: com cabo e receptor ligados, vale o cabo."""
import unittest

from m811.device import PID_WIRED, PID_WIRELESS, _prefer


class TestPreferencia(unittest.TestCase):
    def test_cabo_primeiro_mesmo_com_numero_maior(self):
        # caso real: receptor em hidraw1, cabo em hidraw6
        found = [("/dev/hidraw1", PID_WIRELESS), ("/dev/hidraw6", PID_WIRED)]
        self.assertEqual(_prefer(found), ("/dev/hidraw6", PID_WIRED))

    def test_so_receptor(self):
        self.assertEqual(_prefer([("/dev/hidraw1", PID_WIRELESS)]), ("/dev/hidraw1", PID_WIRELESS))

    def test_nada(self):
        self.assertIsNone(_prefer([]))


if __name__ == "__main__":
    unittest.main()
