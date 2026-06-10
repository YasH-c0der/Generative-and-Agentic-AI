def infinite_chai():
    count = 1
    order = yield
    while True:
        yield f"{count}: Preparing {order}"
        # order = yield
        count+=1

chai = infinite_chai()
next(chai)
print(chai.send("Masala Chai"))
print(chai.send("Ginger Chai"))
print(chai.send("Elaichi Chai"))
print(chai.send("Lemon Chai"))