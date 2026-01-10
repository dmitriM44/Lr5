import tkinter as tk

def show_selection(e):
    selected_indices = listbox.curselection()
    if selected_indices:
        selection = listbox.get(selected_indices[0])
        label_result.config(text=f"Выбран: {selection}")

root = tk.Tk()
root.title("Task 2")
window_width = 300
window_height = 200
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)
root.geometry(f"{window_width}x{window_height}+{x}+{y}")

listbox = tk.Listbox(root)
items = ["Да", "Скорее Да", "Не знаю", "Скорее Нет", "Нет"]
for item in items:
    listbox.insert(tk.END, item)
listbox.pack()
listbox.bind("<<ListboxSelect>>", show_selection)

label_result = tk.Label(root, text="")
label_result.pack()

root.mainloop()