class ChangeCalculator:
    @staticmethod
    def calculate_change(amount):
        cents = int(round(amount * 100))
        coins = {}

        for coin, value in [("quarters", 25), ("dimes", 10), ("nickels", 5)]:
            coins[coin], cents = divmod(cents, value)

        return coins
