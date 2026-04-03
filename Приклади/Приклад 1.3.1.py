import threading
import time

def count(x):
    """Функція, яку буде виконувати окремий потік"""
    for i in range(1, 11):
        n = int(x)
        print(f"\tДругий потік: {i * n}")
        time.sleep(0.4)

def main():
    number = 4
    my_thread = threading.Thread(target=count, args=(number,))

    my_thread.start()
    
    for i in range(1, 11):
        print(f"Головний потік: {1 * i}")
        time.sleep(0.3)

if __name__ == "__main__":
    main()