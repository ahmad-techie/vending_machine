from vending_machine.product import Product

class InventoryLoader:
    @staticmethod
    def load_inventory(file_path):
        inventory = {}
        with open(file_path, "r") as file:
            for line in file:
                slot, name, price, product_type = line.strip().split("|")
                inventory[slot] = Product(
                    slot, name, float(price), product_type
                )
        return inventory