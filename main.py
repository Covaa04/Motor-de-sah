import tkinter as tk
import time
import motor

LATURA = 70
CULOARE_DESCHIS = "#f0d9b5"
CULOARE_INCHIS = "#b58863"
CULOARE_SELECTAT = "#f6f669"
CULOARE_POSIBIL = "#9fd39f"
CULOARE_ULTIMA = "#cdd26a"

SIMBOLURI = {
    "wK": "♔", "wQ": "♕", "wR": "♖", "wB": "♗", "wN": "♘", "wP": "♙",
    "bK": "♚", "bQ": "♛", "bR": "♜", "bB": "♝", "bN": "♞", "bP": "♟"
}

stare = motor.stare_initiala()
selectat = None
destinatii = []
ultima_mutare = None
joc_terminat = False
asteapta_calculator = False


def deseneaza():
    canvas.delete("all")
    for i in range(8):
        for j in range(8):
            if (i + j) % 2 == 0:
                culoare = CULOARE_DESCHIS
            else:
                culoare = CULOARE_INCHIS
            if ultima_mutare is not None:
                if (ultima_mutare[0] == i and ultima_mutare[1] == j) or (ultima_mutare[2] == i and ultima_mutare[3] == j):
                    culoare = CULOARE_ULTIMA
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
    litere = "abcdefgh"
    for j in range(8):
        canvas.create_text(j * LATURA + LATURA - 8, 8 * LATURA - 8, text=litere[j], font=("Arial", 9))
    for i in range(8):
        canvas.create_text(6, i * LATURA + 9, text=str(8 - i), font=("Arial", 9))


def verifica_final():
    global joc_terminat
    if len(motor.mutari_legale(stare)) == 0:
        joc_terminat = True
        if motor.in_sah(stare, stare.randul):
            if stare.randul == "w":
                eticheta.config(text="Sah mat! A castigat calculatorul.")
            else:
                eticheta.config(text="Sah mat! Ai castigat!")
        else:
            eticheta.config(text="Pat! Remiza.")
        return True
    return False


def click(event):
    global selectat, destinatii, stare, ultima_mutare, asteapta_calculator
    if joc_terminat or asteapta_calculator or stare.randul != "w":
        return
    c = event.x // LATURA
    r = event.y // LATURA
    if r < 0 or r > 7 or c < 0 or c > 7:
        return

    if selectat is not None:
        for d in destinatii:
            if d[0] == r and d[1] == c:
                m = [selectat[0], selectat[1], r, c]
                stare = motor.face_mutare(stare, m)
                ultima_mutare = m
                selectat = None
                destinatii = []
                deseneaza()
                lista_mutari.insert(tk.END, "Tu: " + motor.text_mutare(m))
                if verifica_final():
                    return
                eticheta.config(text="Calculatorul se gandeste...")
                asteapta_calculator = True
                fereastra.after(50, mutare_calculator)
                return

    piesa = stare.tabla[r][c]
    if piesa != "--" and piesa[0] == "w":
        selectat = [r, c]
        destinatii = []
        for m in motor.mutari_legale(stare):
            if m[0] == r and m[1] == c:
                destinatii.append([m[2], m[3]])
    else:
        selectat = None
        destinatii = []
    deseneaza()


def mutare_calculator():
    global stare, ultima_mutare, asteapta_calculator
    adancime = int(nivel.get())
    inceput = time.time()
    m = motor.alege_mutare(stare, adancime)
    durata = time.time() - inceput
    stare = motor.face_mutare(stare, m)
    ultima_mutare = m
    asteapta_calculator = False
    deseneaza()
    lista_mutari.insert(tk.END, "PC: " + motor.text_mutare(m))
    lista_mutari.see(tk.END)
    if verifica_final():
        return
    text = "Calculatorul a mutat " + motor.text_mutare(m)
    text = text + " (" + str(motor.noduri_evaluate) + " pozitii, " + str(round(durata, 2)) + " s)"
    if motor.in_sah(stare, "w"):
        text = text + " - SAH!"
    eticheta.config(text=text)


def joc_nou():
    global stare, selectat, destinatii, ultima_mutare, joc_terminat, asteapta_calculator
    stare = motor.stare_initiala()
    selectat = None
    destinatii = []
    ultima_mutare = None
    joc_terminat = False
    asteapta_calculator = False
    lista_mutari.delete(0, tk.END)
    eticheta.config(text="Joci cu albele. Muta o piesa.")
    deseneaza()


fereastra = tk.Tk()
fereastra.title("Sah - Minimax cu retezare alfa-beta")
fereastra.resizable(False, False)

canvas = tk.Canvas(fereastra, width=8 * LATURA, height=8 * LATURA)
canvas.grid(row=0, column=0, rowspan=4, padx=10, pady=10)
canvas.bind("<Button-1>", click)

panou = tk.Frame(fereastra)
panou.grid(row=0, column=1, sticky="n", padx=10, pady=10)

tk.Label(panou, text="Adancime cautare:").pack(anchor="w")
nivel = tk.StringVar(value="3")
tk.OptionMenu(panou, nivel, "2", "3", "4").pack(anchor="w")
tk.Button(panou, text="Joc nou", command=joc_nou, width=15).pack(anchor="w", pady=10)
tk.Label(panou, text="Mutari:").pack(anchor="w")
lista_mutari = tk.Listbox(panou, width=22, height=20)
lista_mutari.pack(anchor="w")

eticheta = tk.Label(fereastra, text="Joci cu albele. Muta o piesa.", font=("Arial", 11))
eticheta.grid(row=4, column=0, columnspan=2, pady=5)

deseneaza()
fereastra.mainloop()
