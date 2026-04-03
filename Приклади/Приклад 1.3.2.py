import threading

class Counter:
    def __init__ (self):
        self.x = 0
        self.y = 0

def count_function(obj):
    for i in range(1, 11):
        print(f"Другий потік: {i * obj.x * obj.y}")

def main():
    counter = Counter()
    counter.x = 4
    counter.y = 5
    
    my_thread = threading.Thread(target=count_function, args=(counter,))
    
    my_thread.start()
    my_thread.join()

if __name__ == "__main__":
    main()