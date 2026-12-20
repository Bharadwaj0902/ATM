"""In-memory ATM simulation. Use only the fictional accounts below."""


class ATM:
    def __init__(self):
        self.Username = ["demo", "guest"]
        self.Password = ["sample", "example"]
        self.Pin = [6789, 1234]
        self.current_index = 0
        self._balances = {}

    @property
    def balance(self):
        return self._balances.get(self.current_index, 2000)

    @balance.setter
    def balance(self, amount):
        self._balances[self.current_index] = amount

    def Login(self):
        username = input("Enter your Username : ").strip()
        if username not in self.Username:
            print("Invalid Username")
            return
        self.current_index = self.Username.index(username)
        for remaining in (2, 1, 0):
            if input("Enter your Password : ") == self.Password[self.current_index]:
                self.Option()
                return
            if remaining:
                print(f"Incorrect password. {remaining} attempts remaining.")
        print("Account blocked for this session.")

    def Option(self):
        actions = {"1": self.withdraw, "2": self.Deposit,
                   "3": self.Balance, "4": self.Change_password}
        while True:
            print("\n1 Withdraw   2 Deposit   3 Balance   4 Change Password   5 Exit")
            option = input("Enter your Option : ").strip()
            if option == "5":
                print("THANK YOU")
                return
            if option in actions:
                actions[option]()
            else:
                print("Invalid Option")

    def _valid_pin(self):
        return input("Enter your PIN : ").strip() == str(self.Pin[self.current_index])

    @staticmethod
    def _amount():
        try:
            value = int(input("Enter amount : "))
            if value > 0:
                return value
        except ValueError:
            pass
        print("Enter a positive whole amount.")
        return None

    def withdraw(self):
        amount = self._amount()
        if amount is None:
            return
        if not self._valid_pin():
            print("Invalid Pin Number")
        elif amount > self.balance:
            print("Insufficient Balance")
        else:
            print("Your Previous Balance :", self.balance)
            self.balance -= amount
            print("Your Balance is", self.balance)

    def Deposit(self):
        amount = self._amount()
        if amount is None:
            return
        if not self._valid_pin():
            print("PIN is not valid")
            return
        self.balance += amount
        print("Successfully Deposited. Your Balance is", self.balance)

    def Balance(self):
        if self._valid_pin():
            print("Your Balance is", self.balance)
        else:
            print("PIN is not valid")

    def Change_password(self):
        if not self._valid_pin():
            print("Invalid PIN")
            return
        if input("Current password : ") != self.Password[self.current_index]:
            print("Invalid Password")
            return
        while True:
            new = input("New password : ")
            confirm = input("Confirm new password : ")
            if new.strip() and new == confirm:
                self.Password[self.current_index] = new
                print("Password Changed Successfully")
                return
            print("Password not matched or empty. Try again.")


if __name__ == "__main__":
    ATM().Login()
