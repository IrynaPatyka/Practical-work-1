import threading
import time

class MyThread:
    def __init__(self):
        self.count = 0

    def run(self, x):
        print(f"Thread {x} is started.")
        
        while True:
            time.sleep((2 + 5 * x) / 1000.0)
            
            print(f"Thread-{x} - {self.count}")
            self.count += 1
            
            if self.count > 10:
                break
                
        print(f"Thread {x} is finished.")

def main():
    n = 3  
    print("\t\tMain start")

    mt_objects = [MyThread() for _ in range(n)]
    
    threads = []
    for i in range(n):
        t = threading.Thread(target=mt_objects[i].run, args=(i,))
        threads.append(t)


    for t in threads:
        t.start()

    for i in range(20):
        print("\t\tMain")
        time.sleep(0.007)

    for t in threads:
        t.join()

    print("\t\tMain end")
    input("Натисніть Enter...")

if __name__ == "__main__":
    main()
