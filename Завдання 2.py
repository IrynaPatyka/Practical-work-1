import threading
import time

class SharedCounter:
    def __init__(self):
        self.value = 0
        self.lock = threading.Lock()

def worker(task_id, shared_obj):
    for _ in range(5):
        time.sleep(0.4)
        with shared_obj.lock:
            shared_obj.value += 1
            print(f"Потік-{task_id}: {shared_obj.value}")

counter = SharedCounter()

t1 = threading.Thread(target=worker, args=(1, counter))
t2 = threading.Thread(target=worker, args=(2, counter))

t1.start()
t2.start()

t1.join()
t2.join()

print(f"Фінальне значення спільного об'єкта: {counter.value}")