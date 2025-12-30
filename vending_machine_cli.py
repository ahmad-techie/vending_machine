class VendingMachineCLI:
    def __init__(self, machine):
        self.machine = machine

    def display_items(self):
        for product in self.machine.inventory.values():
            status = "SOLD OUT" if product.is_sold_out else f"${product.price:.2f}"
            print(f"{product.slot} | {product.name} | {status} | Qty: {product.quantity}")