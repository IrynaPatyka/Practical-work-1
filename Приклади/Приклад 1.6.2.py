import threading
import time
import tkinter as tk

class MyThread:
    def __init__(self, form_instance): 
        self.count = 0
        self.ff = form_instance 

    def run(self, x):
        n = int(x)
        self.ff.safe_add_item(f"Thread {n} is started.")
        
        while self.count <= 10:
            time.sleep(0.03)  
            
            result = self.count + n * 100
            self.ff.safe_add_item(f"{result}")
            
            self.count += 1
            
        self.ff.safe_add_item(f"Thread {n} is finished.")

class App:
    def __init__(self, root):  
        self.root = root
        self.root.title("Thread Control")
        self.root.geometry("600x400") 

        self.listbox1 = tk.Listbox(root, width=70, height=20, font=("Arial", 12))
        self.listbox1.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        self.btn = tk.Button(
            root, text="Старт", font=("Arial", 12, "bold"), 
            command=self.button1_click
        )
        self.btn.pack(pady=5)

    def button1_click(self):
        mt = MyThread(self)
        threads = []
        
        for i in range(3):
            t = threading.Thread(target=mt.run, args=(i,))
            threads.append(t)
        
        self.listbox1.insert(tk.END, f"main Count = {mt.count}")
        
    
        for i in range(3):
            threads[i].start()
            time.sleep(0.2) 

    
        for i in range(3):
            if not threads[i].is_alive():
                self.listbox1.insert(tk.END, f"main Count = {mt.count}")
            else:
                self.listbox1.insert(tk.END, f"potok {i} = Running")

    def safe_add_item(self, text):
        """Безпечне додавання тексту у ListBox із потоку"""
        self.root.after(0, lambda: self.listbox1.insert(tk.END, text))
        self.root.after(0, lambda: self.listbox1.see(tk.END))

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()