import tkinter as tk
import threading
import time
import random

class ThreadingApp:
    def __init__(self, root):   
        self.root = root
        self.root.title("Python Threading Lab")
        self.root.geometry("400x400")

        self.label = tk.Label(root, text="Головний потік: 0", font=("Arial", 12))
        self.label.pack(pady=10)

        self.listbox = tk.Listbox(root, width=40)
        self.listbox.pack(pady=10)

        self.btn = tk.Button(root, text="Запустити розрахунки", command=self.start_tasks)
        self.btn.pack(pady=10)

    def start_tasks(self):
        for i in range(1, 4):
            t = threading.Thread(target=self.background_work, args=(i,), daemon=True)
            t.start()

    def background_work(self, thread_id):
        for i in range(1, 6):
            time.sleep(random.uniform(0.5, 1.5))
            result = f"Потік {thread_id}: крок {i}"
            
            self.root.after(0, self.update_ui, result)

    def update_ui(self, message):
        self.listbox.insert(tk.END, message)
        self.listbox.see(tk.END)
        self.label.config(text=f"Останнє оновлення: {message}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ThreadingApp(root)
    root.mainloop()