import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("La mia app Tkinter")
root.geometry("500x450")

titolo = tk.Label(root, text="Rubrica", font=("Arial", 20, "bold"))
titolo.grid(row=0, column=0, columnspan=2, pady=15)

tabella = ttk.Treeview(
    root,
    columns=("nome", "telefono"),
    show="headings"
)

tabella.heading("nome", text="Nome")
tabella.heading("telefono", text="Telefono")

tabella.insert("", "end", values=("Ada", "333 204"))
tabella.insert("", "end", values=("Linus", "349 788"))
tabella.insert("", "end", values=("Grace", "328 105"))

tabella.grid(row=1, column=0, columnspan=2, padx=20, pady=10)

entry_nome = tk.Entry(root)
entry_nome.grid(row=2, column=0, padx=10, pady=5)

entry_telefono = tk.Entry(root)
entry_telefono.grid(row=2, column=1, padx=10, pady=5)

def selezione(event):
    righe = tabella.selection()

    if not righe:
        return

    valori = tabella.item(righe[0], "values")
    print (valori)
    entry_nome.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)

    entry_nome.insert(0, valori[0])
    entry_telefono.insert(0, valori[1])

tabella.bind("<<TreeviewSelect>>", selezione)

def aggiungi_contatto():
    nome = entry_nome.get()
    telefono = entry_telefono.get()

    if nome and telefono:
        tabella.insert("", "end", values=(nome, telefono))
        entry_nome.delete(0, tk.END)
        entry_telefono.delete(0, tk.END)

btn_aggiungi = tk.Button(
    root,
    text="Aggiungi contatto",
    command=aggiungi_contatto
)

btn_aggiungi.grid(row=3, column=0, columnspan=2, pady=10)

root.mainloop()
