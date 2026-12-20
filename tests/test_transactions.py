import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "ATM without using file handling.py"


class TransactionTests(unittest.TestCase):
    def setUp(self):
        self.atm = runpy.run_path(str(SCRIPT))["ATM"]()

    def session(self, *values):
        output = io.StringIO()
        with patch("builtins.input", side_effect=values), redirect_stdout(output):
            self.atm.Login()
        return output.getvalue()

    def test_reject_invalid_amounts_without_requesting_pin(self):
        for choice in ("1", "2"):
            for amount in ("-100", "0", "abc", "1.5", ""):
                with self.subTest(choice=choice, amount=amount):
                    out = self.session("demo", "sample", choice, amount, "5")
                    self.assertIn("positive whole amount", out)
                    self.assertEqual(self.atm.balance, 2000)

    def test_withdraw_full_balance(self):
        self.session("demo", "sample", "1", "2000", "6789", "5")
        self.assertEqual(self.atm.balance, 0)

    def test_accounts_are_independent(self):
        self.session("demo", "sample", "2", "50", "6789", "5")
        self.session("guest", "example", "5")
        self.assertEqual(self.atm.balance, 2000)
        self.session("demo", "sample", "5")
        self.assertEqual(self.atm.balance, 2050)

    def test_invalid_pin_and_long_menu_loop(self):
        out = self.session("demo", "sample", "3", "oops", *(["x"] * 1100), "5")
        self.assertIn("PIN is not valid", out)
        self.assertEqual(out.count("Invalid Option"), 1100)
        self.assertIn("THANK YOU", out)
