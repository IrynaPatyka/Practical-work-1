import threading
import time

def run(thread_name="Потік"):
    print(f"\n[{thread_name}] запущено.")
    for i in range(1, 11):
        time.sleep(0.5)
        print(f"[{thread_name}] Підрахунок: {i}")
    print(f"[{thread_name}] завершено.")


print("Послідовний виклик")
run("Послідовний")

time.sleep(2)
print("\n Багатопотоковий виклик")
thread = threading.Thread(target=run, args=("Паралельний",))
thread.start()
thread.join()