from pydantic import BaseModel
class Studente(BaseModel):
    nome: str
    cognome: str
    email: str
    indirizzo_laurea: str

    def getnome(self):
        return self.nome
    def getcognome(self):
        return self.cognome
    def getemail(self):
        return self.email
    def getindirizzo_laurea(self):
        return self.indirizzo_laurea
