# ATM Simulator

[![Tests](https://github.com/Bharadwaj0902/ATM/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Bharadwaj0902/ATM/actions/workflows/tests.yml)

A Python command-line simulation of an ATM session. Sign in with a demo account, make a deposit, withdraw funds, check the balance or change the demo password. The menu stays open until you choose **5** to exit.

## Demo preview

![Illustrated ATM demo: deposit 300, withdraw 150, and check the resulting balance of 2,150 units](./preview.svg)

This walkthrough uses fictional values and shows the same steps you can try below.

## Try a transaction

```sh
python "ATM without using file handling.py"
```

Use the fictional account `demo` with password `sample` and PIN `6789`. These values are public test data. Use only fictional inputs.

| Menu choice | Enter | Expected balance |
| --- | --- | ---: |
| 2. Deposit | 300, then the PIN | 2,300 |
| 1. Withdraw | 150, then the PIN | 2,150 |
| 3. Balance | The PIN | 2,150 |
| 5. Exit | No further input | Session ends |

## Transaction rules

- Each account starts with 2,000 whole units. Balances and password changes live in memory and reset when the program restarts.
- Three incorrect password attempts end the session. A wrong PIN leaves the balance unchanged.
- Deposits and withdrawals must be positive whole numbers. Withdrawing the entire balance is allowed. An overdrawn request returns to the menu.
- Changing a password requires the PIN, the current password and matching confirmation.

This is an educational console exercise. The demo credentials are stored in the script and input is visible on screen. There is no banking integration or persistent account storage.

## Run the tests

From the repository root, use Python 3.12 or 3.13. The suite uses only the standard library.

```sh
python -B -m unittest discover -s tests -v
```

[GitHub Actions](.github/workflows/tests.yml) runs the suite on both Python versions for pushes to `main` and pull requests.

[Session tests](tests/test_atm.py) simulate login, menu navigation, transactions and password changes. [Transaction tests](tests/test_transactions.py) cover invalid amounts, a full withdrawal, separate balances and a long sequence of invalid menu entries.
