import threading
import time

class Counter:
    def __init__(self, x, y):
        self._x = x
        self._y = y

    def count(self):
        for i in range(1, 11):
            print(f"Другий потік: {i * self._x * self._y}")
            time.sleep(0.4)

def main():
    counter = Counter(5, 4)
    
    my_thread = threading.Thread(target=counter.count)
    
    my_thread.start()
    my_thread.join() 

if __name__ == "__main__":
    main()