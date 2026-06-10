menu = [
    "khana vada pav",
    "chai",
    "coffee",
    "khana roti",
    "coffee",
    "chai"
]

khana = [khana for khana in menu if "khana" not in khana]
print(f"khane wala ite: {khana}")

unique_items = {item for item in menu}
print(f"uniques itemns set: {unique_items}")