class Buyer:
    def __init__(self, name , money_usd):
        self.name = name
        self.money_usd = money_usd

    def greeting(self):
        return f"{self.name}: Hi! I'm looking for a delicious cake today."
    
    def ask_how_are_you(self):
        return f"{self.name}: How are you today?"
    
    def answer_how_are_you(self):
        return f"{self.name}: I'm doing well, thank you! I'm excited to pick out a cake."
    
    def ask_recommendation(self):
        return f"{self.name}: Could you recommend a cake for me?"
    
    def decide_to_buy(self, cake):
        price = cake.get_discounted_price()
        if self.money_usd >= price:
            self.money_usd -= price
            return f"{self.name}: I would like to buy the {cake.cake_name} for ${price:.2f}. Remaining balance: ${self.money_usd:.2f}"
        else:
            return f"{self.name}: I don't have enough money to buy the {cake.cake_name}."

    
    
    def choose_payment_method(self, method):
        return f"{self.name}: I would like to pay with {method}."