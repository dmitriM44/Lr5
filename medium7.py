import tkinter as tk

def exit_app():
    root.quit()

root = tk.Tk()
root.title("Task 3")
window_width = 300
window_height = 200
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)
root.geometry(f"{window_width}x{window_height}+{x}+{y}")
menubar = tk.Menu(root)

file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="Exit", command=exit_app)

menubar.add_cascade(label="File", menu=file_menu)
root.config(menu=menubar)

label = tk.Label(root, text="Окно с меню File → Exit")
label.pack()

root.mainloop()