class Product:
    
    MAX_QUANTITY = 5

    def __init__(self, slot, name, price, product_type):
        self.slot = slot
        self.name = name
        self.price = price
        self.product_type = product_type
        self.quantity = Product.MAX_QUANTITY

    @property
    def is_sold_out(self):
        return self.quantity == 0

    def dispense_message(self):
        messages = {
            "Chip": "Crunch Crunch, Yum!",
            "Candy": "Munch Munch, Yum!",
            "Drink": "Glug Glug, Yum!",
            "Gum": "Chew Chew, Yum!"
        }
        return messages.get(self.product_type, "")
