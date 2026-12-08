import unittest
from unittest import mock

import my_calendar


class MonthTextTests(unittest.TestCase):
    def test_leap_february(self):
        text = my_calendar.month_text(2024, 2)
        self.assertIn("February 2024", text)
        self.assertIn("29", text)

    def test_rejects_bad_month(self):
        with self.assertRaises(ValueError):
            my_calendar.month_text(2024, 13)


class MainTests(unittest.TestCase):
    def run_main(self, argv):
        with mock.patch("builtins.print") as printed:
            code = my_calendar.main(argv)
        return code, " ".join(str(call.args[0]) for call in printed.call_args_list)

    def test_explicit_month(self):
        code, output = self.run_main(["2023", "12"])
        self.assertEqual(code, 0)
        self.assertIn("December 2023", output)

    def test_defaults_to_current_month(self):
        code, _output = self.run_main([])
        self.assertEqual(code, 0)

    def test_bad_input_is_reported(self):
        self.assertEqual(self.run_main(["2024", "0"])[0], 2)
        self.assertEqual(self.run_main(["soon", "2"])[0], 2)
        self.assertEqual(self.run_main(["2024"])[0], 2)


if __name__ == "__main__":
    unittest.main()
