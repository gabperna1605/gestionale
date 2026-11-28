import tkinter as tk
from tkinter import messagebox, PhotoImage, ttk

PADDING_X = 10
PADDING_Y = 10

root = tk.Tk()
root.geometry("300x400")
root.title("Calcolatore IMC")

def addWidget(element, row, column):
    element.grid(row=row, column=column, padx=PADDING_X, pady=PADDING_Y)

def apri_finestra():
    p = float(peso.get())
    a = float(altezza.get())
    
    imc = p / (a ** 2)
    
    if imc < 18.5:
        risultato = "Sottopeso"
    elif imc < 25:
        risultato = "Normopeso"
    elif imc < 30:
        risultato = "Sovrappeso"
    else:
        risultato = "Obesità"
        
    nuova = tk.Toplevel(root)
    nuova.title("Risultato IMC")
    nuova.geometry("300x400")
    
    addWidget(tk.Label(nuova, text=f"Il tuo IMC è: {imc:.2f}"), 0, 0)
    addWidget(tk.Label(nuova, text=f"Condizione: {risultato}"), 1, 0)
    addWidget(tk.Button(nuova, text="chiudi", command=nuova.destroy), 2, 0)

# Inserimento componenti nella finestra principale
addWidget(tk.Label(root, text="Peso (kg):"), 0, 0)
peso = tk.Entry(root)
addWidget(peso, 0, 1)

addWidget(tk.Label(root, text="Altezza (m):"), 1, 0)
altezza = tk.Entry(root)
addWidget(altezza, 1, 1)

addWidget(tk.Button(root, text="Calcola", command=apri_finestra), 2, 0)

root.mainloop()
