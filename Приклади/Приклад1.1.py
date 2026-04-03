import threading
import time

class MyThread:
    def __init__(self):
        self.count = 0

    def run(self):
        print("Новий потік запущено.")
        print("Підрахунок: ", end="", flush=True)

        while self.count <= 10:
            time.sleep(0.5)
            print(f"{self.count} ", end="", flush=True)
            self.count += 1

        print("\nНовий потік закінчено.")

if __name__ == "__main__":
    mt = MyThread()

    new_thread = threading.Thread(target=mt.run)

    print(f"\tГоловний потік підрахунок = {mt.count}")
    new_thread.start()


    for i in range(20, 31):
        time.sleep(0.5)
        print(f"\n\tГоловний потік = {i}")

    new_thread.join()

    print(f"\tГоловний потік підрахунок = {mt.count}")
    print("Натисніть Enter, щоб вийти...")
    input()