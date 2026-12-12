import tkinter as tk
import motor

LATURA = 70
CULOARE_DESCHIS = "#f0d9b5"
CULOARE_INCHIS = "#b58863"
CULOARE_SELECTAT = "#f6f669"
CULOARE_POSIBIL = "#9fd39f"

SIMBOLURI = {
    "wK": "♔", "wQ": "♕", "wR": "♖", "wB": "♗", "wN": "♘", "wP": "♙",
    "bK": "♚", "bQ": "♛", "bR": "♜", "bB": "♝", "bN": "♞", "bP": "♟"
}

stare = motor.stare_initiala()
selectat = None
destinatii = []
joc_terminat = False


def deseneaza():
    canvas.delete("all")
    for i in range(8):
        for j in range(8):
            if (i + j) % 2 == 0:
                culoare = CULOARE_DESCHIS
            else:
                culoare = CULOARE_INCHIS
            if selectat is not None and selectat[0] == i and selectat[1] == j:
                culoare = CULOARE_SELECTAT
            for d in destinatii:
                if d[0] == i and d[1] == j:
                    culoare = CULOARE_POSIBIL
            x1 = j * LATURA
            y1 = i * LATURA
            canvas.create_rectangle(x1, y1, x1 + LATURA, y1 + LATURA, fill=culoare, outline="")
            piesa = stare.tabla[i][j]
            if piesa != "--":
                canvas.create_text(x1 + LATURA / 2, y1 + LATURA / 2, text=SIMBOLURI[piesa], font=("Segoe UI Symbol", 40), fill="black")


def nume_jucator(culoare):
    if culoare == "w":
        return "Albul"
    return "Negrul"


def verifica_final():
    global joc_terminat
    if len(motor.mutari_legale(stare)) == 0:
        joc_terminat = True
        if motor.in_sah(stare, stare.randul):
            eticheta.config(text="Sah mat! A castigat " + nume_jucator(motor.adversar(stare.randul)) + ".")
        else:
            eticheta.config(text="Pat! Remiza.")
        return True
    return False


def click(event):
    global selectat, destinatii, stare
    if joc_terminat:
        return
    c = event.x // LATURA
    r = event.y // LATURA
    if r < 0 or r > 7 or c < 0 or c > 7:
        return

    if selectat is not None:
        for d in destinatii:
            if d[0] == r and d[1] == c:
                m = [selectat[0], selectat[1], r, c]
                lista_mutari.insert(tk.END, nume_jucator(stare.randul) + ": " + motor.text_mutare(m))
                stare = motor.face_mutare(stare, m)
                selectat = None
                destinatii = []
                deseneaza()
                if verifica_final():
                    return
                text = "Muta " + nume_jucator(stare.randul)
                if motor.in_sah(stare, stare.randul):
                    text = text + " - SAH!"
                eticheta.config(text=text)
                return

    piesa = stare.tabla[r][c]
    if piesa != "--" and piesa[0] == stare.randul:
        selectat = [r, c]
        destinatii = []
        for m in motor.mutari_legale(stare):
            if m[0] == r and m[1] == c:
                destinatii.append([m[2], m[3]])
    else:
        selectat = None
        destinatii = []
    deseneaza()


def joc_nou():
    global stare, selectat, destinatii, joc_terminat
    stare = motor.stare_initiala()
    selectat = None
    destinatii = []
    joc_terminat = False
    lista_mutari.delete(0, tk.END)
    eticheta.config(text="Muta Albul")
    deseneaza()


fereastra = tk.Tk()
fereastra.title("Sah")
fereastra.resizable(False, False)

canvas = tk.Canvas(fereastra, width=8 * LATURA, height=8 * LATURA)
canvas.grid(row=0, column=0, padx=10, pady=10)
canvas.bind("<Button-1>", click)

panou = tk.Frame(fereastra)
panou.grid(row=0, column=1, sticky="n", padx=10, pady=10)
tk.Button(panou, text="Joc nou", command=joc_nou, width=15).pack(anchor="w", pady=10)
tk.Label(panou, text="Mutari:").pack(anchor="w")
lista_mutari = tk.Listbox(panou, width=22, height=20)
lista_mutari.pack(anchor="w")

eticheta = tk.Label(fereastra, text="Muta Albul", font=("Arial", 11))
eticheta.grid(row=1, column=0, columnspan=2, pady=5)

deseneaza()
fereastra.mainloop()
