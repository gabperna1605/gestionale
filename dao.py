from database import get_connection


def inserisci_studente(nome, cognome, email, indirizzo_laurea):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        sql = """
            INSERT INTO studente
            (nome, cognome, email, indirizzo_laurea)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(sql, (
            nome, cognome, email, indirizzo_laurea
        ))

        conn.commit()
        return cursor.lastrowid

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


def leggi_studenti():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM studente")
        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


def modifica_studente(matricola, nome, cognome, email, indirizzo_laurea):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        sql = """
            UPDATE studente
            SET nome = %s, cognome = %s, email = %s, indirizzo_laurea = %s
            WHERE matricola = %s
        """

        cursor.execute(sql, (
            nome, cognome, email, indirizzo_laurea, matricola
        ))
        conn.commit()

        return cursor.rowcount

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


def elimina_studente(matricola):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        sql = "DELETE FROM studente WHERE matricola = %s"

        cursor.execute(sql, (matricola,))
        conn.commit()

        return cursor.rowcount

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()
