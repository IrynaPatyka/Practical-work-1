import threading

def main():
  
    current_thrd = threading.current_thread()
    
    
    print(f"Ім'я потоку: {current_thrd.name}")
    print(f"Чи живий: {current_thrd.is_alive()}")
    
  
    print(f"Чи є фоновим (daemon): {current_thrd.daemon}")
    
   
    try:
        current_thrd.daemon = True
        print(f"Статус daemon змінено на: {current_thrd.daemon}")
    except RuntimeError as e:
        print(f"Помилка: {e} (не можна змінювати статус головного потоку)")

    
    print(f"ID потоку: {current_thrd.ident}")


if __name__ == "__main__":
    main()