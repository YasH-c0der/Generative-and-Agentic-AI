from multiprocessing import Process, Value, Lock
import threading


def crunching_numbers(i, count, lock):
    print(f"Started with the process P{i}")
    with lock:
        for _ in range(10**5):
            count.value += 1
    print(f"Completed the process: P{i} and the counter value is {count.value}")

if __name__ == "__main__":
    lock = Lock()
    count = Value('i',0)
    processes = [Process(target=crunching_numbers, args=(i, count, lock,  )) for i in range(5)]
    [p.start() for p in processes]
    [p.join() for p in processes]