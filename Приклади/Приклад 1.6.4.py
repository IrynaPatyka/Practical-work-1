import threading
import time
import tkinter as tk

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Multiple Labels and Threads")
        self.root.geometry("650x200")

        self.n = 3
        self.lb = [] 

        
        for i in range(self.n + 1):
            label = tk.Label(root, text="0", font=("Arial", 14), borderwidth=2, relief="groove")
            label.place(x=i * 150 + 10, y=10, width=140, height=40)
            self.lb.append(label)

       
        for i in range(self.n):
            t = threading.Thread(target=self.work, args=(i,), daemon=True)
            t.start()

       
        mm = threading.Thread(target=self.main_work, daemon=True)
        mm.start()

    def work(self, num):
        """Метод для дочірніх потоків"""
        x = int(num)
        counter = 0
        while True:
            counter += 1
            time.sleep((1000 + 300 * x) / 1000.0)
            self.set_text(self.lb[x], str(counter))

    def main_work(self):
        """Метод для керуючого потоку"""
        main_counter = 0
        while True:
            main_counter += 1
            time.sleep(0.5)
            self.set_text(self.lb[self.n], f"Main: {main_counter}")

    def set_text(self, control, text):
        """Потокобезпечне оновлення тексту"""
        self.root.after(0, lambda: control.config(text=text))

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()