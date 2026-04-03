import threading
import time
import tkinter as tk

class Class1:
    def __init__(self, form_instance):  
        self.f1 = form_instance

    def dosomething(self, data):
        i = int(data)
        self.f1.add_list_item_method(i)

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Threading")
        self.root.geometry("400x300")

        self.listbox1 = tk.Listbox(root, width=40, font=("Arial", 12))
        self.listbox1.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        self.btn = tk.Button(
            root,
            text="Старт",
            font=("Arial", 12, "bold"),
            command=self.button1_click
        )
        self.btn.pack(pady=10)

    def button1_click(self):
        cc = Class1(self)
        count_threads = 4
        
        threads = []
        for p in range(1, count_threads + 1):
            t = threading.Thread(target=cc.dosomething, args=(p * 100,))
            threads.append(t)
            t.start()

    def add_list_item_method(self, x):
        self.root.after(0, self._run_update_logic, x)

    def _run_update_logic(self, x):
        delay = (600 - x) / 1000.0 if (600 - x) > 0 else 0.1
        
        def task():
            for i in range(1, 6):
                item = f"MyListItem {x + i}"
                self.root.after(0, self.listbox1.insert, tk.END, item)
                self.root.after(0, self.listbox1.see, tk.END)
                
                time.sleep(delay)
        
        threading.Thread(target=task).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()