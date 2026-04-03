import threading
import time
import tkinter as tk

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Multi-thread GUI")
        self.root.geometry("450x350") 

        
        self.label1 = tk.Label(root, text="0", font=("Arial", 18))
        self.label1.pack(pady=10)

        self.listbox1 = tk.Listbox(root, font=("Arial", 12), height=10)
        self.listbox1.pack(pady=10, fill=tk.BOTH, expand=True)

        self.btn = tk.Button(
            root,
            text="Запустити потоки",
            font=("Arial", 14, "bold"),
            height=2,
            command=self.button_click
        )
        self.btn.pack(pady=10)

        self.form_load()

    def form_load(self):
        for i in range(2):
            t = threading.Thread(target=self.dosomething, args=(i * 100,))
            t.start()

    def button_click(self):
        count_threads = 4
        for p in range(count_threads):
            t = threading.Thread(target=self.dosomething, args=(p * 100,))
            t.start()

    def dosomething(self, data):
        i = int(data)
        for j in range(3):
            self.root.after(0, self.update_ui, i)
            time.sleep(0.3)
            i += 1

    def update_ui(self, value):
        self.label1.config(text=str(value))
        self.listbox1.insert(tk.END, value)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()