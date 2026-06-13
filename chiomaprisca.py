# Base Class
class UserAccount:
    def __init__(self, username, balance=0):
        self.username = username
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"₦{amount} deposited successfully.")

    def display_balance(self):
        print(f"{self.username}'s Balance: ₦{self.balance}")


# Derived Class 1
class MobileWallet(UserAccount):
    def transfer(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"₦{amount} transferred successfully.")
        else:
            print("Insufficient funds!")


# Derived Class 2
class SavingsAccount(UserAccount):
    def add_interest(self):
        interest = self.balance * 0.05
        self.balance += interest
        print(f"Interest added: ₦{interest}")


# Testing Mobile Wallet
print("=== MOBILE WALLET ===")
wallet = MobileWallet("Chioma", 5000)
wallet.deposit(1000)
wallet.transfer(2000)
wallet.display_balance()

print("\n=== SAVINGS ACCOUNT ===")

# Testing Savings Account
savings = SavingsAccount("Chioma", 10000)
savings.add_interest()
savings.display_balance()
