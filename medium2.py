import tkinter as tk

def show_text():
    text = entry.get()
    label_result.config(text=f"Вы ввели: {text}")

root = tk.Tk()
root.title("Task 1")
root.geometry("300x200")
entry = tk.Entry(root, width=30)
entry.pack()

button = tk.Button(root, text="Показать текст", command=show_text)
button.pack()

label_result = tk.Label(root, text="")
label_result.pack()

root.mainloop()