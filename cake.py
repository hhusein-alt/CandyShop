class Cake:
    def __init__(self, cake_name, size, ingredients_list, price_usd, discount_percent=0):
        self.cake_name = cake_name
        self.size = size
        self.ingredients_list = ingredients_list
        self.price_usd = price_usd
        self.discount_percent = discount_percent

    def get_discounted_price(self):
        return self.price_usd * (1 - self.discount_percent / 100)


    def __str__(self):
        if self.discount_percent > 0:
            discounted_price = self.get_discounted_price()
            return (f"{self.cake_name} ({self.size}) - Discounted Price: ${discounted_price:.2f}, "
                    f"Discount: {self.discount_percent}%")
        else:
            return f"{self.cake_name} ({self.size}) - Price: ${self.price_usd:.2f}"
