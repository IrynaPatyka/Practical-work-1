import tkinter as tk
import random

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Dynamic UI")
        self.root.geometry("800x600")

   
        self.labels = [
            tk.Label(root, text="Label 1", fg="red"),
            tk.Label(root, text="Label 2", fg="green"),
            tk.Label(root, text="Label 3", fg="blue")
        ]
        
       
        self.entry_count = tk.Entry(root, font=("Arial", 12))
        self.entry_count.pack(pady=10)
        self.entry_count.insert(0, "1")

      
        tk.Button(root, text="Створити елементи", command=self.button1_click).pack(pady=5)
        tk.Button(root, text="Видалити елементи", command=self.button2_click).pack(pady=5)

    
        self.dynamic_listboxes = []

    def button1_click(self):
        try:
            x = int(self.entry_count.get())
            
            for i in range(x):
                color = f'#{random.randint(0,255):02x}{random.randint(0,255):02x}{random.randint(0,255):02x}'
                
                lb = tk.Listbox(self.root, bg=color)
                lb.place(x=20 + i*150, y=150, width=120, height=100)
                lb.insert(tk.END, f"ID: {i}")
                
                self.dynamic_listboxes.append(lb)

            for label in self.labels:
                label.pack()
                
        except ValueError:
            print("Введіть число!")

    def button2_click(self):
        try:
            x = int(self.entry_count.get())
            
            for _ in range(x):
                if self.dynamic_listboxes:
                    lb = self.dynamic_listboxes.pop()
                    lb.destroy()
            
            for label in self.labels:
                label.pack_forget()

        except Exception as e:
            print(f"Помилка: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()