from multiprocessing import Process
import time

def work():
    print(f"Started the count process..")
    count = 0
    for _ in range(100_000_000):
        count += 1
    print(f"Finished the count process...")

if __name__ == "__main__":

    start = time.time()

    p1 = Process(target=work)
    p2 = Process(target=work)

    p1.start()
    p2.start()
    p1.join()
    p2.join()
    end = time.time()

    print(f"finished all the work {end-start:.2f}")