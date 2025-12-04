# Ahmed Wael AbuZikry AbuZikry
# Section Number 7
#My code : 251356
from tkinter import *
from tkinter import messagebox
import webbrowser

def open_link():
    url = entry.get()
    if url:
        webbrowser.open(url)
    else:
        messagebox.showwarning("Warning", "Please enter a URL")

root = Tk()
root.title("Log in form")
root.geometry("600x600")
root.configure(bg="lightblue")

label = Label(root, text="Enter your name:", font=( "Helvetica",25),bg="green",fg="white")
label.pack(pady=10)

entry = Entry(root, width=50)
entry.pack(pady=20)

label = Label(root, text="Enter a department:", font=("Helvetica", 25),bg="green",fg="white")
label.pack(pady=10)

entry = Entry(root, width=50)
entry.pack(pady=20)

label = Label(root, text="Enter your password:", font=("Helvetica", 25),bg="green",fg="white")
label.pack(pady=10)

entry = Entry(root, width=50)
entry.pack(pady=10)

label = Label(root, text="Enter a website URL:", font=( "Helvetica",25),bg="green",fg="white")
label.pack(pady=10)

entry = Entry(root, width=50)
entry.pack(pady=20)

button = Button(root, text="Open Link", font=("Helvetica", 12, "bold"),
                fg="white", bg="green", padx=20, pady=10,
                command=open_link)
button.pack(pady=20)
root.mainloop()