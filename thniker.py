
import tkinter as tk

def invia():
    nome_val = nome.get()
    email_val = email.get()
    print("Nome:", nome_val)
    print("Email:", email_val)

root = tk.Tk()
root.title("Form con grid")

tk.Label(root, text="Nome").grid(row=0, column=0, sticky="w", padx=5, pady=5)
nome = tk.Entry(root)
nome.grid(row=0, column=1, padx=5, pady=5)

tk.Label(root, text="Email").grid(row=1, column=0, sticky="w", padx=5, pady=5)
email = tk.Entry(root)
email.grid(row=1, column=1, padx=5, pady=5)

tk.Button(root, text="Invia", command=invia).grid(row=2, column=1, sticky="e", pady=10)

root.mainloop()

def popup():
        root.after(5000,endsession)
def endsession():
        root.destroy()
