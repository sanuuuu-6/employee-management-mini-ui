import tkinter as tk

root = tk.Tk()
root.title("My First Application")
root.geometry("800x500")

hello_label = tk.Label(
    root,
    text="Hello World",
    font=("Arial", 20)
)
hello_label.pack(pady=50)

def say_hello():
    hello_label.config(
        text="Welcome to Employee Management!"
    )

hello_button = tk.Button(
    root,
    text="Click Me",
    command=say_hello
)
hello_button.pack()

def say_hi():
    print("Hi,Sann!")

hi_button = tk.Button(
    root,
    text="Enter",
    command=say_hi
)
hi_button.pack()

root.mainloop()