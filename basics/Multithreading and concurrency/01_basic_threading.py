import threading
import time

def take_order():
    for i in range(1,4):
        print(f"Taking order: {i}")
        time.sleep(2)

def brew_chai():
    for i in range(1,4):
        print(f"brewing: {i}")
        time.sleep(6)

order_thread = threading.Thread(target=take_order)
brew_thread = threading.Thread(target=brew_chai)

order_thread.start()
brew_thread.start()

order_thread.join()
brew_thread.join()