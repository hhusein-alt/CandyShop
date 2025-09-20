from cake import Cake
from buyer import Buyer
from seller import Seller
import random


cake1 = Cake("Chocolate Delight", "Medium", ["flour", "sugar",  "cocoa powder", "eggs", "butter"], 20.0, 10)
cake2 = Cake("Vanilla Dream", "Large", ["flour", "sugar", "vanilla extract", "eggs", "butter"], 25.0)
cake3 = Cake("Red Velvet", "Small", ["flour", "sugar", "cocoa powder", "eggs", "butter", "red food coloring"], 15.0, 5)     


seller = Seller("Leyla", [cake1, cake2, cake3])     
buyer = Buyer("Adolf", 30.0)  

print(buyer.greeting())
print(seller.greet_customer())
print(buyer.ask_how_are_you())

print(seller.answer_how_are_you())
print(buyer.answer_how_are_you())   
print(seller.react_to_answer())
print(buyer.ask_recommendation())
print(seller.recommend_cake())
print(seller.show_all_cakes())
chosen_cake = random.choice([cake1, cake2, cake3])
print(buyer.decide_to_buy(chosen_cake))
print(seller.ask_payment_method())
payment_method = random.choice(seller.payment_methods)
print(buyer.choose_payment_method(payment_method))
print(seller.process_payment())
print(seller.process_payment())
print(buyer.money_usd)
print(f"{buyer.name}: Remaining balance: ${buyer.money_usd:.2f}")
print(f"Thank you for visiting the Cake Shop! Have a sweet day!")
