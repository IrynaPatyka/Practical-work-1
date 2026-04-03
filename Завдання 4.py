import threading
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from queue import Queue

class ImageApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Threading Image Processor")
        self.root.geometry("600x700")

      
        self.original_image = None
        self.tk_image = None

       
        self.load_queue = Queue()
        self.rotate_queue = Queue()

     
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Завантажити", command=self.add_load_task).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Поворот", command=self.add_rotate_task).pack(side=tk.LEFT, padx=5)

        self.canvas = tk.Label(root, text="Зображення не вибрано", bg="gray")
        self.canvas.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        # --- 2 ПОТОКИ ---
        self.load_thread = threading.Thread(target=self.load_worker, daemon=True)
        self.rotate_thread = threading.Thread(target=self.rotate_worker, daemon=True)

        self.load_thread.start()
        self.rotate_thread.start()

    # --- КНОПКИ ДОДАЮТЬ ЗАДАЧІ В ЧЕРГУ ---
    def add_load_task(self):
        path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.png *.jpeg *.bmp")]
        )
        if path:
            self.load_queue.put(path)

    def add_rotate_task(self):
        self.rotate_queue.put(True)

    # --- ПОТІК 1: ЗАВАНТАЖЕННЯ ---
    def load_worker(self):
        while True:
            path = self.load_queue.get()  # чекає задачу
            try:
                img = Image.open(path)
                img.thumbnail((500, 500))
                self.original_image = img
                self.display_image()
            except Exception as e:
                print("Помилка:", e)

    # --- ПОТІК 2: ПОВОРОТ ---
    def rotate_worker(self):
        while True:
            self.rotate_queue.get()  # чекає сигнал
            if self.original_image:
                self.original_image = self.original_image.rotate(90, expand=True)
                self.display_image()


    def display_image(self):
        self.root.after(0, self.update_canvas)

    def update_canvas(self):
        if self.original_image:
            self.tk_image = ImageTk.PhotoImage(self.original_image)
            self.canvas.config(image=self.tk_image, text="")
            self.canvas.image = self.tk_image  # важливо!

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageApp(root)
    root.mainloop()