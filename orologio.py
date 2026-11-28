import tkinter as tk
from time import strftime
 
def aggiorna_orologio():
    ora=strftime ("%H:%M:%S")
    etichetta.config(text=ora)
    root.after(1000,aggiorna_orologio)

root=tk.Tk()
root.title("orologio")
root.geometry("300x150")
etichetta=tk.Label(root,font=("Arial",25),fg="blue")
etichetta.grid(row=0,column=0)
aggiorna_orologio()
root.mainloop()
                  
