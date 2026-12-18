# ===============================================================
# Name        : Ankush Nath Sharma
# Roll Number : RU-25-11809
# Section     : 3F
# Unit        : 3
# Question No : 3.1
# Title       : Banking System using OOP (BankAccount class)
# ===============================================================
"""BankAccount with a private balance (__balance), protected account number
(_account_no), transaction history, class variables, @classmethod, @staticmethod
and an interactive CLI menu."""

from datetime import datetime


class InsufficientFundsError(Exception):
    """Raised when a withdrawal/transfer would overdraw the account."""


class BankAccount:
    total_accounts = 0       # class variable
    interest_rate = 4.0      # class variable (% per annum)

    def __init__(self, holder_name, initial_deposit=0.0):
        BankAccount.total_accounts += 1
        self._account_no = str(1000000000 + BankAccount.total_accounts)  # protected
        self.holder_name = holder_name
        self.__balance = 0.0                                              # private
        self._transactions = []
        if initial_deposit > 0:
            self.deposit(initial_deposit, note="Opening deposit")

    # ---------- read-only access ----------
    @property
    def account_no(self):
        return self._account_no

    def get_balance(self):
        return self.__balance

    # ---------- internal helpers ----------
    def _record(self, kind, amount, note=""):
        self._transactions.append({
            "time": datetime.now().strftime("%d-%b-%Y %H:%M:%S"),
            "type": kind, "amount": amount, "balance": self.__balance, "note": note,
        })

    @staticmethod
    def _check_amount(amount):
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Amount must be a positive number.")

    # ---------- operations ----------
    def deposit(self, amount, note="Cash deposit"):
        self._check_amount(amount)
        self.__balance += amount
        self._record("DEPOSIT", amount, note)

    def withdraw(self, amount, note="Cash withdrawal"):
        self._check_amount(amount)
        if amount > self.__balance:  # overdraft protection
            raise InsufficientFundsError(
                f"Overdraft protection: balance Rs. {self.__balance:.2f} is less than Rs. {amount:.2f}.")
        self.__balance -= amount
        self._record("WITHDRAW", amount, note)

    def transfer(self, target, amount):
        if not isinstance(target, BankAccount):
            raise TypeError("Target must be a BankAccount.")
        if target is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount, note=f"Transfer to {target.account_no}")
        target.deposit(amount, note=f"Transfer from {self.account_no}")

    def apply_monthly_interest(self):
        interest = round(self.__balance * BankAccount.interest_rate / 1200, 2)
        if interest > 0:
            self.__balance += interest
            self._record("INTEREST", interest, f"Monthly interest @ {BankAccount.interest_rate}% p.a.")
        return interest

    def print_statement(self):
        print(f"\nStatement for {self.holder_name} (A/C {self.account_no})")
        print("-" * 86)
        if not self._transactions:
            print("No transactions yet.")
        for t in self._transactions:
            print(f"{t['time']}  {t['type']:<9}{t['amount']:>10.2f}  bal={t['balance']:>10.2f}  {t['note']}")
        print("-" * 86)
        print(f"Current balance: Rs. {self.__balance:.2f}")

    # ---------- class / static methods ----------
    @classmethod
    def update_interest_rate(cls, new_rate):
        if not 0 <= new_rate <= 20:
            raise ValueError("Interest rate must be between 0 and 20 percent.")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_no(account_no):
        """A valid account number is exactly 10 digits."""
        return isinstance(account_no, str) and account_no.isdigit() and len(account_no) == 10

    def __str__(self):
        return f"{self.holder_name} | A/C {self.account_no} | Balance Rs. {self.__balance:.2f}"


# ================= CLI =================
def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Please enter a valid number.")


def find_account(accounts, prompt="Enter account number: "):
    number = input(prompt).strip()
    if not BankAccount.validate_account_no(number):
        raise ValueError("Invalid account number format (must be 10 digits).")
    if number not in accounts:
        raise KeyError(f"Account {number} not found.")
    return accounts[number]


def main():
    accounts = {}
    print("Welcome to Python National Bank")
    while True:
        print(f"\n1.Create account 2.Deposit 3.Withdraw 4.Transfer 5.Balance 6.Statement "
              f"7.Apply interest 8.Change interest rate 9.Bank summary 0.Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                name = input("Account holder name: ").strip()
                if not name:
                    raise ValueError("Name cannot be empty.")
                opening = read_amount("Opening deposit (0 for none): ")
                if opening < 0:
                    raise ValueError("Opening deposit cannot be negative.")
                acct = BankAccount(name, opening)
                accounts[acct.account_no] = acct
                print(f"  Account created! Number: {acct.account_no}")
            elif choice == "2":
                acct = find_account(accounts)
                acct.deposit(read_amount("Amount: "))
                print(f"  Deposited. {acct}")
            elif choice == "3":
                acct = find_account(accounts)
                acct.withdraw(read_amount("Amount: "))
                print(f"  Withdrawn. {acct}")
            elif choice == "4":
                src = find_account(accounts, "From account: ")
                dst = find_account(accounts, "To account  : ")
                src.transfer(dst, read_amount("Amount: "))
                print(f"  Transfer done.\n  {src}\n  {dst}")
            elif choice == "5":
                print("  " + str(find_account(accounts)))
            elif choice == "6":
                find_account(accounts).print_statement()
            elif choice == "7":
                acct = find_account(accounts)
                print(f"  Interest credited: Rs. {acct.apply_monthly_interest():.2f}")
            elif choice == "8":
                BankAccount.update_interest_rate(read_amount("New interest rate (%): "))
                print(f"  Interest rate is now {BankAccount.interest_rate}%")
            elif choice == "9":
                print(f"  Total accounts: {BankAccount.total_accounts} | "
                      f"Interest rate: {BankAccount.interest_rate}%")
            elif choice == "0":
                print("Thank you for banking with us!")
                break
            else:
                print("  [!] Invalid choice.")
        except (ValueError, KeyError, InsufficientFundsError, TypeError) as err:
            print(f"  [Error] {err.args[0] if err.args else err}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Goodbye!")
