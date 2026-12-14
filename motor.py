import time

VALOARE = {"P": 100, "N": 320, "B": 330, "R": 500, "Q": 900, "K": 0}

TABEL_PION = [
    [0, 0, 0, 0, 0, 0, 0, 0],
    [50, 50, 50, 50, 50, 50, 50, 50],
    [10, 10, 20, 30, 30, 20, 10, 10],
    [5, 5, 10, 25, 25, 10, 5, 5],
    [0, 0, 0, 20, 20, 0, 0, 0],
    [5, -5, -10, 0, 0, -10, -5, 5],
    [5, 10, 10, -20, -20, 10, 10, 5],
    [0, 0, 0, 0, 0, 0, 0, 0]
]

TABEL_CAL = [
    [-50, -40, -30, -30, -30, -30, -40, -50],
    [-40, -20, 0, 0, 0, 0, -20, -40],
    [-30, 0, 10, 15, 15, 10, 0, -30],
    [-30, 5, 15, 20, 20, 15, 5, -30],
    [-30, 0, 15, 20, 20, 15, 0, -30],
    [-30, 5, 10, 15, 15, 10, 5, -30],
    [-40, -20, 0, 5, 5, 0, -20, -40],
    [-50, -40, -30, -30, -30, -30, -40, -50]
]

TABEL_NEBUN = [
    [-20, -10, -10, -10, -10, -10, -10, -20],
    [-10, 0, 0, 0, 0, 0, 0, -10],
    [-10, 0, 5, 10, 10, 5, 0, -10],
    [-10, 5, 5, 10, 10, 5, 5, -10],
    [-10, 0, 10, 10, 10, 10, 0, -10],
    [-10, 10, 10, 10, 10, 10, 10, -10],
    [-10, 5, 0, 0, 0, 0, 5, -10],
    [-20, -10, -10, -10, -10, -10, -10, -20]
]

TABEL_TURN = [
    [0, 0, 0, 0, 0, 0, 0, 0],
    [5, 10, 10, 10, 10, 10, 10, 5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [0, 0, 0, 5, 5, 0, 0, 0]
]

TABEL_REGINA = [
    [-20, -10, -10, -5, -5, -10, -10, -20],
    [-10, 0, 0, 0, 0, 0, 0, -10],
    [-10, 0, 5, 5, 5, 5, 0, -10],
    [-5, 0, 5, 5, 5, 5, 0, -5],
    [0, 0, 5, 5, 5, 5, 0, -5],
    [-10, 5, 5, 5, 5, 5, 0, -10],
    [-10, 0, 5, 0, 0, 0, 0, -10],
    [-20, -10, -10, -5, -5, -10, -10, -20]
]

TABEL_REGE = [
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-20, -30, -30, -40, -40, -30, -30, -20],
    [-10, -20, -20, -20, -20, -20, -20, -10],
    [20, 20, 0, 0, 0, 0, 20, 20],
    [20, 30, 10, 0, 0, 10, 30, 20]
]

TABEL_REGE_FINAL = [
    [-50, -40, -30, -20, -20, -30, -40, -50],
    [-30, -20, -10, 0, 0, -10, -20, -30],
    [-30, -10, 20, 30, 30, 20, -10, -30],
    [-30, -10, 30, 40, 40, 30, -10, -30],
    [-30, -10, 30, 40, 40, 30, -10, -30],
    [-30, -10, 20, 30, 30, 20, -10, -30],
    [-30, -30, 0, 0, 0, 0, -30, -30],
    [-50, -30, -30, -30, -30, -30, -30, -50]
]

DIRECTII_CAL = [[-2, -1], [-2, 1], [-1, -2], [-1, 2], [1, -2], [1, 2], [2, -1], [2, 1]]
DIRECTII_REGE = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
DIRECTII_TURN = [[-1, 0], [1, 0], [0, -1], [0, 1]]
DIRECTII_NEBUN = [[-1, -1], [-1, 1], [1, -1], [1, 1]]

MAT = 100000
INFINIT = 10000000
EXACT = 0
MINIM = 1
MAXIM = 2

noduri = 0
adancime_atinsa = 0
valoare_gasita = 0
oprit = False
timp_limita = 0
tabela = {}
killer = []
istoric_cautare = {}


class Stare:
    def __init__(self):
        self.tabla = []
        for i in range(8):
            linie = []
            for j in range(8):
                linie.append("--")
            self.tabla.append(linie)
        self.randul = "w"
        self.rocada_alb_mica = True
        self.rocada_alb_mare = True
        self.rocada_negru_mica = True
        self.rocada_negru_mare = True
        self.en_passant = None
        self.semimutari = 0


def stare_initiala():
    s = Stare()
    ordine = ["R", "N", "B", "Q", "K", "B", "N", "R"]
    for j in range(8):
        s.tabla[0][j] = "b" + ordine[j]
        s.tabla[1][j] = "bP"
        s.tabla[6][j] = "wP"
        s.tabla[7][j] = "w" + ordine[j]
    return s


def copiaza_stare(s):
    n = Stare()
    for i in range(8):
        for j in range(8):
            n.tabla[i][j] = s.tabla[i][j]
    n.randul = s.randul
    n.rocada_alb_mica = s.rocada_alb_mica
    n.rocada_alb_mare = s.rocada_alb_mare
    n.rocada_negru_mica = s.rocada_negru_mica
    n.rocada_negru_mare = s.rocada_negru_mare
    n.en_passant = s.en_passant
    n.semimutari = s.semimutari
    return n


def cheie(s):
    text = s.randul
    for i in range(8):
        for j in range(8):
            text = text + s.tabla[i][j]
    if s.rocada_alb_mica:
        text = text + "K"
    if s.rocada_alb_mare:
        text = text + "Q"
    if s.rocada_negru_mica:
        text = text + "k"
    if s.rocada_negru_mare:
        text = text + "q"
    if s.en_passant is not None:
        r = s.en_passant[0]
        c = s.en_passant[1]
        if s.randul == "w":
            pion = "wP"
            rp = r + 1
        else:
            pion = "bP"
            rp = r - 1
        if (c > 0 and s.tabla[rp][c - 1] == pion) or (c < 7 and s.tabla[rp][c + 1] == pion):
            text = text + str(r) + str(c)
    return text


def adversar(culoare):
    if culoare == "w":
        return "b"
    return "w"


def pe_tabla(r, c):
    if r >= 0 and r < 8 and c >= 0 and c < 8:
        return True
    return False


def patrat_atacat(s, r, c, atacator):
    if atacator == "w":
        dr = 1
    else:
        dr = -1
    for dc in [-1, 1]:
        r2 = r + dr
        c2 = c + dc
        if pe_tabla(r2, c2) and s.tabla[r2][c2] == atacator + "P":
            return True
    for d in DIRECTII_CAL:
        r2 = r + d[0]
        c2 = c + d[1]
        if pe_tabla(r2, c2) and s.tabla[r2][c2] == atacator + "N":
            return True
    for d in DIRECTII_REGE:
        r2 = r + d[0]
        c2 = c + d[1]
        if pe_tabla(r2, c2) and s.tabla[r2][c2] == atacator + "K":
            return True
    for d in DIRECTII_TURN:
        r2 = r + d[0]
        c2 = c + d[1]
        while pe_tabla(r2, c2):
            p = s.tabla[r2][c2]
            if p != "--":
                if p == atacator + "R" or p == atacator + "Q":
                    return True
                break
            r2 = r2 + d[0]
            c2 = c2 + d[1]
    for d in DIRECTII_NEBUN:
        r2 = r + d[0]
        c2 = c + d[1]
        while pe_tabla(r2, c2):
            p = s.tabla[r2][c2]
            if p != "--":
                if p == atacator + "B" or p == atacator + "Q":
                    return True
                break
            r2 = r2 + d[0]
            c2 = c2 + d[1]
    return False


def gaseste_rege(s, culoare):
    for i in range(8):
        for j in range(8):
            if s.tabla[i][j] == culoare + "K":
                return [i, j]
    return None


def in_sah(s, culoare):
    poz = gaseste_rege(s, culoare)
    if poz is None:
        return True
    return patrat_atacat(s, poz[0], poz[1], adversar(culoare))


def adauga_mutare_pion(r, c, r2, c2, mutari):
    if r2 == 0 or r2 == 7:
        mutari.append([r, c, r2, c2, "Q"])
        mutari.append([r, c, r2, c2, "N"])
        mutari.append([r, c, r2, c2, "R"])
        mutari.append([r, c, r2, c2, "B"])
    else:
        mutari.append([r, c, r2, c2, ""])


def mutari_pion(s, r, c, culoare, mutari):
    if culoare == "w":
        dr = -1
        start = 6
    else:
        dr = 1
        start = 1
    r2 = r + dr
    if pe_tabla(r2, c) and s.tabla[r2][c] == "--":
        adauga_mutare_pion(r, c, r2, c, mutari)
        if r == start and s.tabla[r + 2 * dr][c] == "--":
            mutari.append([r, c, r + 2 * dr, c, ""])
    for dc in [-1, 1]:
        c2 = c + dc
        if pe_tabla(r2, c2):
            p = s.tabla[r2][c2]
            if p != "--" and p[0] != culoare:
                adauga_mutare_pion(r, c, r2, c2, mutari)
            elif s.en_passant is not None and s.en_passant[0] == r2 and s.en_passant[1] == c2:
                mutari.append([r, c, r2, c2, ""])


def mutari_salt(s, r, c, culoare, directii, mutari):
    for d in directii:
        r2 = r + d[0]
        c2 = c + d[1]
        if pe_tabla(r2, c2):
            p = s.tabla[r2][c2]
            if p == "--" or p[0] != culoare:
                mutari.append([r, c, r2, c2, ""])


def mutari_glisare(s, r, c, culoare, directii, mutari):
    for d in directii:
        r2 = r + d[0]
        c2 = c + d[1]
        while pe_tabla(r2, c2):
            p = s.tabla[r2][c2]
            if p == "--":
                mutari.append([r, c, r2, c2, ""])
            else:
                if p[0] != culoare:
                    mutari.append([r, c, r2, c2, ""])
                break
            r2 = r2 + d[0]
            c2 = c2 + d[1]


def mutari_rocada(s, r, c, culoare, mutari):
    if culoare == "w":
        mica = s.rocada_alb_mica
        mare = s.rocada_alb_mare
        linie = 7
    else:
        mica = s.rocada_negru_mica
        mare = s.rocada_negru_mare
        linie = 0
    if r != linie or c != 4:
        return
    adv = adversar(culoare)
    if mica and s.tabla[linie][7] == culoare + "R":
        if s.tabla[linie][5] == "--" and s.tabla[linie][6] == "--":
            if not patrat_atacat(s, linie, 4, adv) and not patrat_atacat(s, linie, 5, adv) and not patrat_atacat(s, linie, 6, adv):
                mutari.append([linie, 4, linie, 6, ""])
    if mare and s.tabla[linie][0] == culoare + "R":
        if s.tabla[linie][1] == "--" and s.tabla[linie][2] == "--" and s.tabla[linie][3] == "--":
            if not patrat_atacat(s, linie, 4, adv) and not patrat_atacat(s, linie, 3, adv) and not patrat_atacat(s, linie, 2, adv):
                mutari.append([linie, 4, linie, 2, ""])


def mutari_posibile(s):
    mutari = []
    culoare = s.randul
    for i in range(8):
        for j in range(8):
            p = s.tabla[i][j]
            if p == "--" or p[0] != culoare:
                continue
            tip = p[1]
            if tip == "P":
                mutari_pion(s, i, j, culoare, mutari)
            elif tip == "N":
                mutari_salt(s, i, j, culoare, DIRECTII_CAL, mutari)
            elif tip == "B":
                mutari_glisare(s, i, j, culoare, DIRECTII_NEBUN, mutari)
            elif tip == "R":
                mutari_glisare(s, i, j, culoare, DIRECTII_TURN, mutari)
            elif tip == "Q":
                mutari_glisare(s, i, j, culoare, DIRECTII_TURN, mutari)
                mutari_glisare(s, i, j, culoare, DIRECTII_NEBUN, mutari)
            elif tip == "K":
                mutari_salt(s, i, j, culoare, DIRECTII_REGE, mutari)
                mutari_rocada(s, i, j, culoare, mutari)
    return mutari


def face_mutare(s, m):
    n = copiaza_stare(s)
    r1 = m[0]
    c1 = m[1]
    r2 = m[2]
    c2 = m[3]
    piesa = n.tabla[r1][c1]
    capturata = n.tabla[r2][c2]
    n.tabla[r2][c2] = piesa
    n.tabla[r1][c1] = "--"
    n.en_passant = None

    if piesa[1] == "P" or capturata != "--":
        n.semimutari = 0
    else:
        n.semimutari = s.semimutari + 1

    if piesa[1] == "P":
        if s.en_passant is not None and r2 == s.en_passant[0] and c2 == s.en_passant[1] and c1 != c2:
            n.tabla[r1][c2] = "--"
        if r2 - r1 == 2 or r1 - r2 == 2:
            n.en_passant = [(r1 + r2) // 2, c1]
        if r2 == 0 or r2 == 7:
            if len(m) > 4 and m[4] != "":
                n.tabla[r2][c2] = piesa[0] + m[4]
            else:
                n.tabla[r2][c2] = piesa[0] + "Q"

    if piesa[1] == "K":
        if c2 - c1 == 2:
            n.tabla[r1][5] = n.tabla[r1][7]
            n.tabla[r1][7] = "--"
        if c1 - c2 == 2:
            n.tabla[r1][3] = n.tabla[r1][0]
            n.tabla[r1][0] = "--"
        if piesa[0] == "w":
            n.rocada_alb_mica = False
            n.rocada_alb_mare = False
        else:
            n.rocada_negru_mica = False
            n.rocada_negru_mare = False

    if (r1 == 7 and c1 == 7) or (r2 == 7 and c2 == 7):
        n.rocada_alb_mica = False
    if (r1 == 7 and c1 == 0) or (r2 == 7 and c2 == 0):
        n.rocada_alb_mare = False
    if (r1 == 0 and c1 == 7) or (r2 == 0 and c2 == 7):
        n.rocada_negru_mica = False
    if (r1 == 0 and c1 == 0) or (r2 == 0 and c2 == 0):
        n.rocada_negru_mare = False

    n.randul = adversar(s.randul)
    return n


def mutari_legale(s):
    rezultat = []
    toate = mutari_posibile(s)
    for m in toate:
        n = face_mutare(s, m)
        if not in_sah(n, s.randul):
            rezultat.append(m)
    return rezultat


def material_insuficient(s):
    nr_usoare = 0
    nr_cai = 0
    culori_nebuni = []
    for i in range(8):
        for j in range(8):
            p = s.tabla[i][j]
            if p == "--" or p[1] == "K":
                continue
            if p[1] == "P" or p[1] == "R" or p[1] == "Q":
                return False
            nr_usoare = nr_usoare + 1
            if p[1] == "N":
                nr_cai = nr_cai + 1
            else:
                culori_nebuni.append((i + j) % 2)
    if nr_usoare <= 1:
        return True
    if nr_cai == 0:
        for k in range(len(culori_nebuni)):
            if culori_nebuni[k] != culori_nebuni[0]:
                return False
        return True
    return False


def are_piese(s, culoare):
    for i in range(8):
        for j in range(8):
            p = s.tabla[i][j]
            if p != "--" and p[0] == culoare and p[1] != "P" and p[1] != "K":
                return True
    return False


def este_captura(s, m):
    if s.tabla[m[2]][m[3]] != "--":
        return True
    if s.tabla[m[0]][m[1]][1] == "P" and m[1] != m[3]:
        return True
    return False


def aceeasi_mutare(a, b):
    if a is None or b is None:
        return False
    if a[0] == b[0] and a[1] == b[1] and a[2] == b[2] and a[3] == b[3] and a[4] == b[4]:
        return True
    return False


def valoare_captura(s, m):
    victima = s.tabla[m[2]][m[3]]
    atacator = s.tabla[m[0]][m[1]]
    if victima == "--":
        return 1000 - VALOARE[atacator[1]] // 100
    return VALOARE[victima[1]] * 10 - VALOARE[atacator[1]] // 100


def ordoneaza_mutari(s, mutari, mutare_buna, ply):
    prima = []
    capturi = []
    valori = []
    promovari = []
    ucigase = []
    altele = []
    for m in mutari:
        if aceeasi_mutare(m, mutare_buna):
            prima.append(m)
        elif este_captura(s, m):
            v = valoare_captura(s, m)
            k = 0
            while k < len(valori) and valori[k] >= v:
                k = k + 1
            capturi.insert(k, m)
            valori.insert(k, v)
        elif m[4] == "Q":
            promovari.append(m)
        elif ply < len(killer) and (aceeasi_mutare(m, killer[ply][0]) or aceeasi_mutare(m, killer[ply][1])):
            ucigase.append(m)
        else:
            altele.append(m)
    return prima + capturi + promovari + ucigase + altele


def adauga_killer(s, m, ply):
    if este_captura(s, m) or ply >= len(killer):
        return
    if aceeasi_mutare(m, killer[ply][0]):
        return
    killer[ply][1] = killer[ply][0]
    killer[ply][0] = m


def tabel_pentru(tip):
    if tip == "P":
        return TABEL_PION
    if tip == "N":
        return TABEL_CAL
    if tip == "B":
        return TABEL_NEBUN
    if tip == "R":
        return TABEL_TURN
    return TABEL_REGINA


def scut_pioni(s, culoare, r, c):
    if culoare == "w":
        dr = -1
    else:
        dr = 1
    scor = 0
    for dc in [-1, 0, 1]:
        c2 = c + dc
        if c2 < 0 or c2 > 7:
            continue
        if pe_tabla(r + dr, c2) and s.tabla[r + dr][c2] == culoare + "P":
            scor = scor + 15
        elif pe_tabla(r + 2 * dr, c2) and s.tabla[r + 2 * dr][c2] == culoare + "P":
            scor = scor + 8
        else:
            scor = scor - 15
        pion_pe_coloana = False
        for i in range(8):
            if s.tabla[i][c2] == culoare + "P":
                pion_pe_coloana = True
        if not pion_pe_coloana:
            scor = scor - 20
    return scor


def distanta(r1, c1, r2, c2):
    dr = r1 - r2
    dc = c1 - c2
    if dr < 0:
        dr = -dr
    if dc < 0:
        dc = -dc
    if dr > dc:
        return dr
    return dc


def evaluare(s, calculator):
    rege_alb = None
    rege_negru = None
    material = 0
    nebuni_alb = 0
    nebuni_negru = 0
    for i in range(8):
        for j in range(8):
            p = s.tabla[i][j]
            if p == "--":
                continue
            if p == "wK":
                rege_alb = [i, j]
            elif p == "bK":
                rege_negru = [i, j]
            elif p[1] != "P":
                material = material + VALOARE[p[1]]
                if p == "wB":
                    nebuni_alb = nebuni_alb + 1
                if p == "bB":
                    nebuni_negru = nebuni_negru + 1
    if rege_alb is None or rege_negru is None:
        return 0
    final = material <= 2600

    scor_alb = 0
    scor_negru = 0
    pericol_alb = 0
    pericol_negru = 0
    for i in range(8):
        for j in range(8):
            p = s.tabla[i][j]
            if p == "--" or p[1] == "K":
                continue
            tabel = tabel_pentru(p[1])
            if p[0] == "w":
                scor_alb = scor_alb + VALOARE[p[1]] + tabel[i][j]
                if not final and p[1] != "P" and distanta(i, j, rege_negru[0], rege_negru[1]) <= 2:
                    if p[1] == "Q":
                        pericol_negru = pericol_negru + 20
                    else:
                        pericol_negru = pericol_negru + 10
            else:
                scor_negru = scor_negru + VALOARE[p[1]] + tabel[7 - i][j]
                if not final and p[1] != "P" and distanta(i, j, rege_alb[0], rege_alb[1]) <= 2:
                    if p[1] == "Q":
                        pericol_alb = pericol_alb + 20
                    else:
                        pericol_alb = pericol_alb + 10

    if nebuni_alb >= 2:
        scor_alb = scor_alb + 30
    if nebuni_negru >= 2:
        scor_negru = scor_negru + 30

    if final:
        scor_alb = scor_alb + TABEL_REGE_FINAL[rege_alb[0]][rege_alb[1]]
        scor_negru = scor_negru + TABEL_REGE_FINAL[7 - rege_negru[0]][rege_negru[1]]
        diferenta = scor_alb - scor_negru
        apropiere = 14 - distanta(rege_alb[0], rege_alb[1], rege_negru[0], rege_negru[1]) * 2
        if diferenta > 300:
            scor_alb = scor_alb + distanta_centru(rege_negru[0], rege_negru[1]) * 10 + apropiere * 4
        if diferenta < -300:
            scor_negru = scor_negru + distanta_centru(rege_alb[0], rege_alb[1]) * 10 + apropiere * 4
    else:
        scor_alb = scor_alb + TABEL_REGE[rege_alb[0]][rege_alb[1]]
        scor_negru = scor_negru + TABEL_REGE[7 - rege_negru[0]][rege_negru[1]]
        scor_alb = scor_alb + scut_pioni(s, "w", rege_alb[0], rege_alb[1]) - pericol_alb
        scor_negru = scor_negru + scut_pioni(s, "b", rege_negru[0], rege_negru[1]) - pericol_negru

    if calculator == "w":
        return scor_alb - scor_negru
    return scor_negru - scor_alb


def distanta_centru(r, c):
    if r < 4:
        dr = 3 - r
    else:
        dr = r - 4
    if c < 4:
        dc = 3 - c
    else:
        dc = c - 4
    return dr + dc


def numara_nod():
    global noduri, oprit
    noduri = noduri + 1
    if noduri % 500 == 0 and time.time() > timp_limita:
        oprit = True


def scor_mat(e_max, ply):
    if e_max:
        return -MAT + ply
    return MAT - ply


def cautare_capturi(s, alfa, beta, e_max, calculator, nivel, ply):
    numara_nod()
    if oprit:
        return 0

    if nivel > 0 and in_sah(s, s.randul):
        if e_max:
            cea_mai_buna = -INFINIT
        else:
            cea_mai_buna = INFINIT
        are_mutari = False
        for m in ordoneaza_mutari(s, mutari_posibile(s), None, ply):
            n = face_mutare(s, m)
            if in_sah(n, s.randul):
                continue
            are_mutari = True
            v = cautare_capturi(n, alfa, beta, not e_max, calculator, nivel - 1, ply + 1)
            if e_max:
                if v > cea_mai_buna:
                    cea_mai_buna = v
                if v > alfa:
                    alfa = v
            else:
                if v < cea_mai_buna:
                    cea_mai_buna = v
                if v < beta:
                    beta = v
            if alfa >= beta:
                break
        if not are_mutari:
            return scor_mat(e_max, ply)
        return cea_mai_buna

    valoare = evaluare(s, calculator)
    if nivel == 0:
        return valoare
    if e_max:
        if valoare >= beta:
            return valoare
        if valoare > alfa:
            alfa = valoare
    else:
        if valoare <= alfa:
            return valoare
        if valoare < beta:
            beta = valoare
    mutari = ordoneaza_mutari(s, mutari_posibile(s), None, ply)
    for m in mutari:
        if not este_captura(s, m) and m[4] != "Q":
            continue
        n = face_mutare(s, m)
        if in_sah(n, s.randul):
            continue
        v = cautare_capturi(n, alfa, beta, not e_max, calculator, nivel - 1, ply + 1)
        if e_max:
            if v > valoare:
                valoare = v
            if v > alfa:
                alfa = v
        else:
            if v < valoare:
                valoare = v
            if v < beta:
                beta = v
        if alfa >= beta:
            break
    return valoare


def minimax(s, adancime, alfa, beta, e_max, calculator, ply, permite_null):
    numara_nod()
    if oprit:
        return 0
    if s.semimutari >= 100 or material_insuficient(s):
        return 0
    k = cheie(s)
    if k in istoric_cautare and istoric_cautare[k] > 0:
        return 0
    if k in istoric_cautare:
        istoric_cautare[k] = istoric_cautare[k] + 1
    else:
        istoric_cautare[k] = 1
    v = cauta(s, k, adancime, alfa, beta, e_max, calculator, ply, permite_null)
    istoric_cautare[k] = istoric_cautare[k] - 1
    return v


def cauta(s, k, adancime, alfa, beta, e_max, calculator, ply, permite_null):
    if adancime <= 0:
        return cautare_capturi(s, alfa, beta, e_max, calculator, 6, ply)

    mutare_tt = None
    if k in tabela:
        intrare = tabela[k]
        mutare_tt = intrare[3]
        if intrare[0] >= adancime and intrare[1] > -MAT + 1000 and intrare[1] < MAT - 1000:
            if intrare[2] == EXACT:
                return intrare[1]
            if intrare[2] == MINIM and intrare[1] >= beta:
                return intrare[1]
            if intrare[2] == MAXIM and intrare[1] <= alfa:
                return intrare[1]

    sah = in_sah(s, s.randul)

    if permite_null and not sah and adancime >= 3 and are_piese(s, s.randul):
        n = copiaza_stare(s)
        n.randul = adversar(s.randul)
        n.en_passant = None
        if e_max:
            v = minimax(n, adancime - 3, beta - 1, beta, False, calculator, ply + 1, False)
            if oprit:
                return 0
            if v >= beta:
                return beta
        else:
            v = minimax(n, adancime - 3, alfa, alfa + 1, True, calculator, ply + 1, False)
            if oprit:
                return 0
            if v <= alfa:
                return alfa

    alfa_initial = alfa
    beta_initial = beta
    mutari = ordoneaza_mutari(s, mutari_posibile(s), mutare_tt, ply)
    are_mutari = False
    mutare_buna = None

    if e_max:
        cea_mai_buna = -INFINIT
        for m in mutari:
            n = face_mutare(s, m)
            if in_sah(n, s.randul):
                continue
            are_mutari = True
            v = minimax(n, adancime - 1, alfa, beta, False, calculator, ply + 1, True)
            if oprit:
                return 0
            if v > cea_mai_buna:
                cea_mai_buna = v
                mutare_buna = m
            if v > alfa:
                alfa = v
            if alfa >= beta:
                adauga_killer(s, m, ply)
                break
    else:
        cea_mai_buna = INFINIT
        for m in mutari:
            n = face_mutare(s, m)
            if in_sah(n, s.randul):
                continue
            are_mutari = True
            v = minimax(n, adancime - 1, alfa, beta, True, calculator, ply + 1, True)
            if oprit:
                return 0
            if v < cea_mai_buna:
                cea_mai_buna = v
                mutare_buna = m
            if v < beta:
                beta = v
            if alfa >= beta:
                adauga_killer(s, m, ply)
                break

    if not are_mutari:
        if sah:
            return scor_mat(e_max, ply)
        return 0

    if cea_mai_buna <= alfa_initial:
        tip = MAXIM
    elif cea_mai_buna >= beta_initial:
        tip = MINIM
    else:
        tip = EXACT
    tabela[k] = [adancime, cea_mai_buna, tip, mutare_buna]
    return cea_mai_buna


def alege_mutare(s, adancime_maxima, secunde, istoric):
    global noduri, oprit, timp_limita, tabela, killer, istoric_cautare, adancime_atinsa, valoare_gasita
    noduri = 0
    oprit = False
    adancime_atinsa = 0
    valoare_gasita = 0
    inceput = time.time()
    timp_limita = inceput + secunde
    tabela = {}
    killer = []
    for i in range(100):
        killer.append([None, None])
    istoric_cautare = {}
    for k in istoric:
        if k in istoric_cautare:
            istoric_cautare[k] = istoric_cautare[k] + 1
        else:
            istoric_cautare[k] = 1

    calculator = s.randul
    legale = mutari_legale(s)
    if len(legale) == 0:
        return None
    if len(legale) == 1:
        return legale[0]

    mutare_finala = ordoneaza_mutari(s, legale, None, 0)[0]
    for adancime in range(1, adancime_maxima + 1):
        mutari = ordoneaza_mutari(s, legale, mutare_finala, 0)
        alfa = -INFINIT
        beta = INFINIT
        cea_mai_buna = None
        cea_mai_buna_valoare = -INFINIT
        for m in mutari:
            n = face_mutare(s, m)
            v = minimax(n, adancime - 1, alfa, beta, False, calculator, 1, True)
            if oprit:
                break
            if v > cea_mai_buna_valoare:
                cea_mai_buna_valoare = v
                cea_mai_buna = m
            if v > alfa:
                alfa = v
        if cea_mai_buna is not None:
            mutare_finala = cea_mai_buna
        if oprit:
            break
        adancime_atinsa = adancime
        valoare_gasita = cea_mai_buna_valoare
        if cea_mai_buna_valoare >= MAT - 1000:
            break
        if time.time() - inceput > secunde / 2:
            break
    return mutare_finala


def opreste_cautarea():
    global oprit
    oprit = True


def nume_patrat(r, c):
    litere = "abcdefgh"
    return litere[c] + str(8 - r)


def text_mutare(s, m):
    piesa = s.tabla[m[0]][m[1]]
    if piesa[1] == "K" and m[3] - m[1] == 2:
        return "O-O"
    if piesa[1] == "K" and m[1] - m[3] == 2:
        return "O-O-O"
    text = nume_patrat(m[0], m[1]) + "-" + nume_patrat(m[2], m[3])
    if m[4] != "":
        text = text + "=" + m[4]
    return text
