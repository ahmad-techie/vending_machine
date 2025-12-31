class VendingMachineCLI:
    def __init__(self, machine):
        self.machine = machine

    def display_items(self):
        for product in self.machine.inventory.values():
            status = "SOLD OUT" if product.is_sold_out else f"${product.price:.2f}"
            print(f"{product.slot} | {product.name} | {status} | Qty: {product.quantity}")
    
    def purchase_menu(self):
        while True:
            print(f"\nCurrent Money Provided: ${self.machine.balance:.2f}")
            print("(1) Feed Money")
            print("(2) Select Product")
            print("(3) Finish Transaction")

            choice = input("> ")

            if choice == "1":
                try:
                    amount = float(input("Enter whole dollar amount: "))
                    self.machine.feed_money(amount)
                except Exception as e:
                    print(e)

            elif choice == "2":
                self.display_items()
                slot = input("Enter product code: ").upper()
                try:
                    product = self.machine.purchase(slot)
                    print(f"Dispensed {product.name} for ${product.price:.2f}")
                    print(product.dispense_message())
                except Exception as e:
                    print(e)

            elif choice == "3":
                coins = self.machine.finish_transaction()
                print("Your change:", coins)
                break