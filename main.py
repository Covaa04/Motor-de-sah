import tkinter as tk
import threading
import time
import motor

LATURA = 70
CULOARE_DESCHIS = "#f0d9b5"
CULOARE_INCHIS = "#b58863"
CULOARE_SELECTAT = "#f6f669"
CULOARE_POSIBIL = "#9fd39f"
CULOARE_ULTIMA = "#cdd26a"
CULOARE_SAH = "#e06060"

SIMBOLURI = {
    "wK": "♔", "wQ": "♕", "wR": "♖", "wB": "♗", "wN": "♘", "wP": "♙",
    "bK": "♚", "bQ": "♛", "bR": "♜", "bB": "♝", "bN": "♞", "bP": "♟"
}

stare = motor.stare_initiala()
istoric = [motor.cheie(stare)]
selectat = None
destinatii = []
ultima_mutare = None
joc_terminat = False
asteapta_calculator = False
rezultat_calculator = None
numar_joc = 0
inceput_cautare = 0
fir = None


def deseneaza():
    canvas.delete("all")
    rege_in_sah = None
    if motor.in_sah(stare, stare.randul):
        rege_in_sah = motor.gaseste_rege(stare, stare.randul)
    for i in range(8):
        for j in range(8):
            if (i + j) % 2 == 0:
                culoare = CULOARE_DESCHIS
            else:
                culoare = CULOARE_INCHIS
            if ultima_mutare is not None:
                if (ultima_mutare[0] == i and ultima_mutare[1] == j) or (ultima_mutare[2] == i and ultima_mutare[3] == j):
                    culoare = CULOARE_ULTIMA
            if rege_in_sah is not None and rege_in_sah[0] == i and rege_in_sah[1] == j:
                culoare = CULOARE_SAH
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


def numar_repetari():
    cheie_curenta = motor.cheie(stare)
    nr = 0
    for k in istoric:
        if k == cheie_curenta:
            nr = nr + 1
    return nr


def verifica_final():
    global joc_terminat
    mesaj = ""
    if len(motor.mutari_legale(stare)) == 0:
        if motor.in_sah(stare, stare.randul):
            if stare.randul == "w":
                mesaj = "Sah mat! A castigat calculatorul."
            else:
                mesaj = "Sah mat! Ai castigat!"
        else:
            mesaj = "Pat! Remiza."
    elif motor.material_insuficient(stare):
        mesaj = "Remiza - material insuficient pentru mat."
    elif stare.semimutari >= 100:
        mesaj = "Remiza - regula celor 50 de mutari."
    elif numar_repetari() >= 3:
        mesaj = "Remiza - aceeasi pozitie s-a repetat de 3 ori."
    if mesaj != "":
        joc_terminat = True
        eticheta.config(text=mesaj)
        lista_mutari.insert(tk.END, mesaj)
        lista_mutari.see(tk.END)
        return True
    return False


def alege_promovare():
    alegere = tk.StringVar(value="Q")
    dialog = tk.Toplevel(fereastra)
    dialog.title("Promovare")
    dialog.resizable(False, False)
    dialog.transient(fereastra)
    tk.Label(dialog, text="Alege piesa:").pack(pady=5)
    cadru = tk.Frame(dialog)
    cadru.pack(padx=10, pady=5)
    tipuri = ["Q", "R", "B", "N"]
    for i in range(4):
        buton = tk.Radiobutton(cadru, text=SIMBOLURI["w" + tipuri[i]], font=("Segoe UI Symbol", 28), variable=alegere, value=tipuri[i], indicatoron=0, width=2, command=dialog.destroy)
        buton.grid(row=0, column=i)
    dialog.grab_set()
    fereastra.wait_window(dialog)
    return alegere.get()


def aplica_mutare(m, cine):
    global stare, ultima_mutare
    text = motor.text_mutare(stare, m)
    stare = motor.face_mutare(stare, m)
    istoric.append(motor.cheie(stare))
    ultima_mutare = m
    if motor.in_sah(stare, stare.randul):
        text = text + "+"
    lista_mutari.insert(tk.END, cine + ": " + text)
    lista_mutari.see(tk.END)
    deseneaza()
    return text


def click(event):
    global selectat, destinatii, asteapta_calculator
    if joc_terminat or asteapta_calculator or stare.randul != "w":
        return
    c = event.x // LATURA
    r = event.y // LATURA
    if r < 0 or r > 7 or c < 0 or c > 7:
        return

    if selectat is not None:
        for d in destinatii:
            if d[0] == r and d[1] == c:
                promovare = ""
                if stare.tabla[selectat[0]][selectat[1]] == "wP" and r == 0:
                    promovare = alege_promovare()
                m = [selectat[0], selectat[1], r, c, promovare]
                selectat = None
                destinatii = []
                aplica_mutare(m, "Tu")
                if verifica_final():
                    return
                porneste_calculator()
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


def cauta_in_fundal(stare_copie, adancime, secunde, istoric_copie, id_joc):
    global rezultat_calculator
    m = motor.alege_mutare(stare_copie, adancime, secunde, istoric_copie)
    rezultat_calculator = [id_joc, m, motor.adancime_atinsa, motor.noduri, motor.valoare_gasita]


def porneste_calculator():
    global asteapta_calculator, rezultat_calculator, inceput_cautare, fir
    asteapta_calculator = True
    rezultat_calculator = None
    inceput_cautare = time.time()
    adancime = int(adancime_maxima.get())
    secunde = int(timp.get())
    eticheta.config(text="Calculatorul se gandeste...")
    copie_istoric = []
    for k in istoric:
        copie_istoric.append(k)
    fir = threading.Thread(target=cauta_in_fundal, args=(motor.copiaza_stare(stare), adancime, secunde, copie_istoric, numar_joc))
    fir.daemon = True
    fir.start()
    fereastra.after(100, verifica_calculator, numar_joc)


def verifica_calculator(id_joc):
    global asteapta_calculator
    if id_joc != numar_joc:
        return
    if rezultat_calculator is None:
        secunde_trecute = int(time.time() - inceput_cautare)
        eticheta.config(text="Calculatorul se gandeste... " + str(secunde_trecute) + " s")
        fereastra.after(100, verifica_calculator, id_joc)
        return
    asteapta_calculator = False
    m = rezultat_calculator[1]
    durata = time.time() - inceput_cautare
    text = aplica_mutare(m, "PC")
    if verifica_final():
        return
    mesaj = "Calculatorul a mutat " + text + "  |  adancime " + str(rezultat_calculator[2])
    mesaj = mesaj + ", " + str(rezultat_calculator[3]) + " pozitii, " + str(round(durata, 1)) + " s"
    if rezultat_calculator[4] >= motor.MAT - 1000:
        mesaj = mesaj + "  |  calculatorul vede mat!"
    eticheta.config(text=mesaj)


def joc_nou():
    global stare, istoric, selectat, destinatii, ultima_mutare, joc_terminat, asteapta_calculator, numar_joc, rezultat_calculator
    if asteapta_calculator and fir is not None:
        motor.opreste_cautarea()
        fir.join()
    rezultat_calculator = None
    numar_joc = numar_joc + 1
    stare = motor.stare_initiala()
    istoric = [motor.cheie(stare)]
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
canvas.grid(row=0, column=0, padx=10, pady=10)
canvas.bind("<Button-1>", click)

panou = tk.Frame(fereastra)
panou.grid(row=0, column=1, sticky="n", padx=10, pady=10)

tk.Label(panou, text="Adancime maxima (1-10):").pack(anchor="w")
adancime_maxima = tk.StringVar(value="5")
tk.Spinbox(panou, from_=1, to=10, width=5, textvariable=adancime_maxima, state="readonly").pack(anchor="w")

tk.Label(panou, text="Timp maxim pe mutare (s):").pack(anchor="w", pady=(10, 0))
timp = tk.StringVar(value="10")
tk.OptionMenu(panou, timp, "1", "3", "5", "10", "30", "60", "120", "300").pack(anchor="w")

tk.Button(panou, text="Joc nou", command=joc_nou, width=15).pack(anchor="w", pady=10)
tk.Label(panou, text="Mutari:").pack(anchor="w")
lista_mutari = tk.Listbox(panou, width=30, height=18)
lista_mutari.pack(anchor="w")

eticheta = tk.Label(fereastra, text="Joci cu albele. Muta o piesa.", font=("Arial", 11))
eticheta.grid(row=1, column=0, columnspan=2, pady=5)

deseneaza()
fereastra.mainloop()
