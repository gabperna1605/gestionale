import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Contatore")
root.geometry("400x350")
root.configure(bg="white")

contatore = tk.IntVar(value=0)

def incrementa():
    nuovo_valore = contatore.get() + 1
    scrivi_output(nuovo_valore)
    contatore.set(nuovo_valore)
    if nuovo_valore == 10:
        messagebox.showinfo( "Hai raggiunto il numero 10!")

def decrementa():
    if contatore.get() > 0:
        contatore.set(contatore.get() - 1)
        scrivi_output(contatore.get())

def reset():
    contatore.set(0)
    scrivi_output(contatore.get())

def scrivi_output(contatore):
  file = open("output.txt", "w")
  file.write(str(contatore))
  file.close()

def leggi_output():
    contenuto=0
    with open ("output.txt", "r") as file:
        contenuto=file.read()
    return contenuto

contatore.set(leggi_output())
titolo = ttk.Label(root,text="Contatore",font=("Arial", 22, "bold") )
titolo.grid(row=0, column=0, columnspan=2, pady=25)

numero = ttk.Label(root,textvariable=contatore,font=("Arial", 45, "bold"),foreground="purple" )
numero.grid(row=1, column=0, columnspan=2, pady=20)

btn_piu = ttk.Button(root,text="+1",command=incrementa )
btn_piu.grid(row=2, column=0, padx=10, pady=15)

btn_meno = ttk.Button(root,text="-1",command=decrementa )
btn_meno.grid(row=2, column=1, padx=10, pady=15)

btn_reset = ttk.Button(root,text="RESET",command=reset )
btn_reset.grid(row=2, column=2, padx=10, pady=15)


root.mainloop()


