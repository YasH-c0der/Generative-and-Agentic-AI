def ChaiError(Exception): pass

def price_check(chai):
    price = {
    "masala": 20,
    "elaichi": 40,
    "ginger": 30,
}
    if chai not in price:
        raise ChaiError("Chai not supported")
    print(f"Preparing {chai}...")

price_check("masala")