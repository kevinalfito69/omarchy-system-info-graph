import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('collect', Path(__file__).parents[1] / 'collect.py')
collect = importlib.util.module_from_spec(spec)
spec.loader.exec_module(collect)


class MetricsTest(unittest.TestCase):
    def setUp(self):
        self.previous = dict(time=10, total=100, idle=50, memoryTotal=1000,
                             memoryUsed=400, interface='eth0', rx=1000, tx=2000, signal=None)
        self.current = dict(self.previous, time=12, total=200, idle=70, rx=3048, tx=6096)

    def test_cpu_and_memory(self):
        result = collect.calculate(self.current, self.previous)
        self.assertEqual(result['cpu'], 80)
        self.assertEqual(result['ram'], 40)

    def test_rates_use_elapsed_time(self):
        result = collect.calculate(self.current, self.previous)
        self.assertEqual(result['rx'], 1024)
        self.assertEqual(result['tx'], 2048)

    def test_interface_change_discards_cross_device_delta(self):
        self.current['interface'] = 'wlan0'
        result = collect.calculate(self.current, self.previous)
        self.assertEqual((result['rx'], result['tx']), (0, 0))

    def test_reset_counters_never_produce_negative_rates(self):
        self.current.update(rx=0, tx=0)
        result = collect.calculate(self.current, self.previous)
        self.assertEqual((result['rx'], result['tx']), (0, 0))

    def test_unchanged_cpu_counters(self):
        result = collect.calculate(self.previous, self.previous)
        self.assertEqual(result['cpu'], 0)

    def test_unavailable_signal_is_not_fabricated(self):
        self.assertIsNone(collect.calculate(self.current, self.previous)['signal'])


if __name__ == '__main__':
    unittest.main()
