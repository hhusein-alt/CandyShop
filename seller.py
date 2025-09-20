import random



random_greeting = {
    "greeting1": "Good afternoon! Welcome to our Cake Shop!",
    "greeting2": "Hello! Nice to see you. Are you ready to choose something sweet today?",
    "greeting3": "Welcome! We have fresh cakes just for you — would you like to take a look?",
    "greeting4": "Hi there! Welcome to the Cake Shop. By the way, we have some discounts today!",
}


random_how_are_you = {
    "hwy_1": "I'm doing well, thank you for asking! And how are you?",
    "hwy_2": "Great, thanks! It's always a good day when customers come in. How about you?",
    "hwy_3": "Busy, but happy — cakes don’t sell themselves! How are you doing?",
}

class Seller:
    def __init__(self, name, cakes_list, payment_methods=None ):
        self.name = name
        self.cakes_list = cakes_list
        self.payment_methods = payment_methods or ["cash", "credit card", "debit card", "mobile payment"]

    def greet_customer(self):
        return f"{self.name}:{random.choice(list(random_greeting.values()))}"

    def answer_how_are_you(self):
        return f"{self.name}:{random.choice(list(random_how_are_you.values()))}"
    
    def react_to_answer(self):
        return f"{self.name}: That's great to hear! Can I help you choose a cake today?"


    def recommend_cake(self):
        return f"{self.name}: I would recomend our special cake today: {random.choice(self.cakes_list)}"
    
    def show_all_cakes(self):
        return f"{self.name}: Here are all the cakes we have today:\n" + "\n".join(str(cake) for cake in self.cakes_list)
        
    def ask_payment_method(self):
        return f"{self.name}: We accept the following payment methods: {', '.join(self.payment_methods)}. How would you like to pay?"

    def process_payment(self):
        return f"{self.name}: Please provide your payment details to complete the purchase."