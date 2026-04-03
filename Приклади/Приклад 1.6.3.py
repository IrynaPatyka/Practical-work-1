import threading
import time
import tkinter as tk

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Background Counter")
        self.root.geometry("300x200")


        self.lb = tk.Label(self.root, text="0", font=("Arial", 24))
        self.lb.pack(pady=20)


        self.btn = tk.Button(self.root, text="Старт", font=("Arial", 14, "bold"), command=self.start_count)
        self.btn.pack(pady=10)

        self.work_thread = None

    def start_count(self):
        if self.work_thread is None or not self.work_thread.is_alive():
            self.work_thread = threading.Thread(target=self.work, daemon=True)
            self.work_thread.start()

    def work(self):
        counter = 0
        while True:
            counter += 1
            time.sleep(0.2)
            self.set_text(self.lb, str(counter))

    def set_text(self, control, text):
        self.root.after(0, lambda: control.config(text=text))

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()