from vending_machine.logger import TransactionLogger
from vending_machine.change_calculator import ChangeCalculator

class VendingMachine:
    def __init__(self, inventory):
        self.inventory = inventory
        self.balance = 0.0
        self.sales = {}
        for product in inventory.values():
            self.sales[product.name] = 0


    def feed_money(self, amount):
        if amount <= 0 or amount % 1 != 0:
            raise ValueError("Money must be whole dollars")
        self.balance += amount
        TransactionLogger.log("FEED MONEY", amount, self.balance)

    def purchase(self, slot):
        if slot not in self.inventory:
            raise KeyError("Invalid product code")

        product = self.inventory[slot]

        if product.is_sold_out:
            raise RuntimeError(f"{product.name} is SOLD OUT")

        if self.balance < product.price:
            raise RuntimeError("Insufficient funds")

        product.quantity -= 1

        self.balance -= product.price
        self.sales[product.name] += 1

        TransactionLogger.log(
            f"{product.name} {product.slot}",
            product.price,
            self.balance
        )

        return product
    
    def finish_transaction(self):
        change = self.balance
        coins = ChangeCalculator.calculate_change(change)
        TransactionLogger.log("GIVE CHANGE", change, 0.0)
        self.balance = 0.0
        return coins