from dataclasses import dataclass
class AccountNotFoundError(Exception):
    pass
class InsufficientFundsError(Exception):
    pass
@dataclass
class Account:
    id: int
    customer_name: str
    balance: float = 0.0
accounts: dict[int, Account] = {}
_next_id: int = 1
def create_account(customer_name: str) -> Account:
    global _next_id
    account = Account(
        id=_next_id,
        customer_name=customer_name,
        balance=0.0
    )
    accounts[_next_id] = account
    _next_id += 1

    return account
def _get_account(account_id: int) -> Account:
    if account_id not in accounts:
        raise AccountNotFoundError(
            f"Account {account_id} not found."
        )

    return accounts[account_id]
def deposit(account_id: int, amount: float) -> Account:
    if amount <= 0:
        raise ValueError(
            "Deposit amount must be greater than zero."
        )

    account = _get_account(account_id)
    account.balance += amount

    return account


def withdraw(account_id: int, amount: float) -> Account:
    if amount <= 0:
        raise ValueError(
            "Withdrawal amount must be greater than zero."
        )

    account = _get_account(account_id)

    if amount > account.balance:
        raise InsufficientFundsError(
            f"Cannot withdraw {amount:.2f}; "
            f"current balance is {account.balance:.2f}."
        )

    account.balance -= amount

    return account
def check_balance(account_id: int) -> float:
    return _get_account(account_id).balance
def close_account(account_id: int) -> None:
    _get_account(account_id)
    del accounts[account_id]


MENU = """
==== SecureBank CLI ====
1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. Close Account
6. List All Accounts
7. Exit
"""


def _prompt_account_id() -> int:
    return int(input("Account ID: ").strip())


def _prompt_amount() -> float:
    return float(input("Amount: ").strip())


def list_accounts() -> None:
    if not accounts:
        print("No accounts exist yet.")
        return

    print(f"{'ID':<6}{'Customer':<20}{'Balance':>12}")
    print("-" * 38)

    for acc in accounts.values():
        print(
            f"{acc.id:<6}"
            f"{acc.customer_name:<20}"
            f"{acc.balance:>12.2f}"
        )

def main() -> None:
    print("Welcome to SecureBank (Week 1 - In-Memory CLI)")

    while True:
        print(MENU)

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = input("Customer name: ").strip()

                if not name:
                    raise ValueError(
                        "Customer name cannot be empty."
                    )

                acc = create_account(name)

                print(
                    f"Created account #{acc.id} "
                    f"for {acc.customer_name}."
                )

            elif choice == "2":
                acc_id = _prompt_account_id()
                amt = _prompt_amount()

                acc = deposit(acc_id, amt)

                print(
                    f"Deposited {amt:.2f}. "
                    f"New balance: {acc.balance:.2f}"
                )

            elif choice == "3":
                acc_id = _prompt_account_id()
                amt = _prompt_amount()

                acc = withdraw(acc_id, amt)

                print(
                    f"Withdrew {amt:.2f}. "
                    f"New balance: {acc.balance:.2f}"
                )

            elif choice == "4":
                acc_id = _prompt_account_id()

                bal = check_balance(acc_id)

                print(
                    f"Balance for account {acc_id}: "
                    f"{bal:.2f}"
                )

            elif choice == "5":
                acc_id = _prompt_account_id()

                close_account(acc_id)

                print(f"Account {acc_id} closed.")

            elif choice == "6":
                list_accounts()

            elif choice == "7":
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Please pick 1-7.")

        except (
            AccountNotFoundError,
            InsufficientFundsError,
            ValueError
        ) as e:
            print(f"Error: {e}")

        except Exception as e:
            print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()