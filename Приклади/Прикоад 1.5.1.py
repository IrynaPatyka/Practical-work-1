import threading
import tkinter as tk
from dataclasses import dataclass

@dataclass
class Data:
    a: int
    b: int

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Threading GUI")
        self.root.geometry("400x300")

  
        font_style = ("Arial", 14)

     
        self.entry1 = tk.Entry(root, font=font_style)
        self.entry1.pack(pady=10)

    
        self.entry2 = tk.Entry(root, font=font_style)
        self.entry2.pack(pady=10)
        
     
        self.btn = tk.Button(
            root, 
            text="Розрахувати", 
            font=("Arial", 14, "bold"),
            height=2,
            command=self.button_click
        )
        self.btn.pack(pady=15)

        self.result_label = tk.Label(
            root, 
            text="Результат з'явиться тут",
            font=("Arial", 16)
        )
        self.result_label.pack(pady=20)

    def button_click(self):
        try:
            temp = Data(
                a=int(self.entry1.get()),
                b=int(self.entry2.get())
            )
           
            thread = threading.Thread(target=self.raschet, args=(temp,))
            thread.start()

        except ValueError:
            self.result_label.config(text="Введіть числа!")

    def raschet(self, input_data):
        res = input_data.a + input_data.b
        self.root.after(0, self.update_ui, res)

    def update_ui(self, result):
        self.result_label.config(text=f"Результат: {result}")

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()