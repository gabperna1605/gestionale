from dao import inserisci_studente, leggi_studenti,modifica_studente, elimina_studente
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from studente import Studente

app = FastAPI()

@app.get("/students")
def get_students():
    return leggi_studenti()

@app.post("/student")
def create_student(studente: Studente):
    return inserisci_studente(
        studente.nome,
        studente.cognome,
        studente.email,
        studente.indirizzo_laurea
    )

@app.put("/student/{matricola}")
def update_student(matricola: int, studente: Studente):
    risultato = modifica_studente(matricola, studente.nome, studente.cognome, studente.email, studente.indirizzo_laurea)
    if risultato == 0:
        raise HTTPException(
            status_code=404,
            detail="Studente non trovato"
        )
    return {"message": "Studente modificato con successo"}

@app.delete("/student/{matricola}")
def delete_student(matricola: int):
    risultato = elimina_studente(matricola)
    if risultato == 0:
        raise HTTPException(
            status_code=404,
            detail="Studente non trovato"
        )
    return {"message": "Studente eliminato con successo"}
