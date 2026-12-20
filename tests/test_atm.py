"""Exercise the original interactive program using scripted console input."""
import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "ATM without using file handling.py"


class ATMTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.atm_type = runpy.run_path(str(SCRIPT))["ATM"]

    def setUp(self):
        self.atm = self.atm_type()
        self.atm.Username = ["guest", "demo"]
        self.atm.Password = ["first", "sample"]
        self.atm.Pin = [1234, 6789]
        self.assertEqual(self.atm.balance, 2000)

    def session(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers) as prompt, redirect_stdout(output):
            self.atm.Login()
        self.assertEqual(prompt.call_count, len(answers))
        return output.getvalue()

    def test_unknown_username_ends_session(self):
        output = self.session("missing")
        self.assertIn("Invalid Username", output)
        self.assertNotIn("Withdraw", output)

    def test_three_wrong_passwords_do_not_open_menu(self):
        output = self.session("demo", "wrong", "wrong", "wrong")
        self.assertIn("Account blocked", output)
        self.assertNotIn("Withdraw", output)

    def test_retry_then_balance_and_exit(self):
        output = self.session("demo", "wrong", "sample", "3", "6789", "5")
        self.assertIn("2000", output)
        self.assertIn("THANK YOU", output)
        self.assertEqual(self.atm.current_index, 1)

    def test_deposit_then_withdrawal_in_one_session(self):
        output = self.session("demo", "sample", "2", "300", "6789", "1", "150", "6789", "5")
        self.assertEqual(self.atm.balance, 2150)
        self.assertIn("2300", output)
        self.assertIn("2150", output)

    def test_excess_withdrawal_preserves_balance(self):
        output = self.session("demo", "sample", "1", "2100", "6789", "5")
        self.assertIn("Insufficient Balance", output)
        self.assertEqual(self.atm.balance, 2000)

    def test_wrong_pin_for_deposit(self):
        output = self.session("demo", "sample", "2", "100", "1234", "5")
        self.assertIn("PIN is not valid", output)
        self.assertEqual(self.atm.balance, 2000)

    def test_wrong_pin_for_withdrawal(self):
        output = self.session("demo", "sample", "1", "100", "1234", "5")
        self.assertIn("Invalid Pin Number", output)
        self.assertEqual(self.atm.balance, 2000)

    def test_password_confirmation_retry_changes_only_selected_account(self):
        output = self.session("demo", "sample", "4", "6789", "sample",
                              "new", "typo", "revised", "revised", "5")
        self.assertIn("Password not matched", output)
        self.assertEqual(self.atm.Password, ["first", "revised"])

    def test_wrong_current_password_rejected(self):
        self.session("demo", "sample", "4", "6789", "wrong", "5")
        self.assertEqual(self.atm.Password, ["first", "sample"])

    def test_unknown_menu_choice_returns_to_menu(self):
        output = self.session("demo", "sample", "9", "5")
        self.assertIn("Invalid Option", output)
        self.assertIn("THANK YOU", output)


if __name__ == "__main__":
    unittest.main()
