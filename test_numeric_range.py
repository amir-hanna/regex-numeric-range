import io
import re
import unittest
from contextlib import redirect_stdout

from regex_numeric_range_generator import generate_numeric_range_regex as generate
from regex_numeric_range_inverter import invert_range_pattern
import regex_numeric_range_tester as tester


class NumericRangeTests(unittest.TestCase):
    def check_range(self, low, high, values):
        pattern = generate(low, high)
        direct = re.compile(pattern)
        inverse = re.compile(invert_range_pattern(pattern))
        for value in values:
            inside = low <= value <= high
            if bool(direct.fullmatch(str(value))) != inside:
                self.fail((low, high, value, pattern))
            if bool(inverse.fullmatch(str(value))) == inside:
                self.fail((low, high, value, inverse.pattern))

    def test_small_ranges(self):
        for low in range(101):
            for high in range(low, 101):
                self.check_range(low, high, range(111))

    def test_larger_ranges(self):
        for bounds in [(37268, 81432), (198, 215), (999, 10001)]:
            self.check_range(*bounds, range(100002))

    def test_search(self):
        inverse = invert_range_pattern(generate(15, 23))
        self.assertEqual(re.findall(inverse, '14 15 18 23 24 150 123'), ['14', '24', '150', '123'])

    def test_invalid_bounds(self):
        for bounds in [(-1, 0), (10, 9)]:
            with self.assertRaises(ValueError):
                generate(*bounds)
        with self.assertRaises(TypeError):
            generate(1.5, 3)

    def test_summary(self):
        with redirect_stdout(io.StringIO()) as output:
            tester.test_range(generate(15, 23), 14, 24)
        self.assertIn("Matched count: 9", output.getvalue())
        self.assertIn("15 - 23", output.getvalue())
        self.assertIn("Rejected count: 2", output.getvalue())

    def test_interactive_scripts(self):
        import runpy
        from unittest.mock import patch

        for script, inputs, expected in [
            ("generator", ["15", "23"], "1[5-9]|2[0-3]"),
            ("tester", ["[0-3]", "0", "9"], "Matched count: 4"),
            ("inverter", ["15", "23", "10", "30"], "Matched count: 12"),
        ]:
            with patch("builtins.input", side_effect=inputs), redirect_stdout(io.StringIO()) as out:
                runpy.run_module("regex_numeric_range_" + script, run_name="__main__")
            self.assertIn(expected, out.getvalue())
