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

DIRECTII_CAL = [[-2, -1], [-2, 1], [-1, -2], [-1, 2], [1, -2], [1, 2], [2, -1], [2, 1]]
DIRECTII_REGE = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
DIRECTII_TURN = [[-1, 0], [1, 0], [0, -1], [0, 1]]
DIRECTII_NEBUN = [[-1, -1], [-1, 1], [1, -1], [1, 1]]

MAT = 100000
noduri_evaluate = 0


class Stare:
    def __init__(self):
        self.tabla = []
        for i in range(8):
            linie = []
            for j in range(8):
                linie.append("--")
            self.tabla.append(linie)
        self.randul = "w"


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
    return n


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


def mutari_pion(s, r, c, culoare, mutari):
    if culoare == "w":
        dr = -1
        start = 6
    else:
        dr = 1
        start = 1
    r2 = r + dr
    if pe_tabla(r2, c) and s.tabla[r2][c] == "--":
        mutari.append([r, c, r2, c])
        if r == start and s.tabla[r + 2 * dr][c] == "--":
            mutari.append([r, c, r + 2 * dr, c])
    for dc in [-1, 1]:
        c2 = c + dc
        if pe_tabla(r2, c2):
            p = s.tabla[r2][c2]
            if p != "--" and p[0] != culoare:
                mutari.append([r, c, r2, c2])


def mutari_salt(s, r, c, culoare, directii, mutari):
    for d in directii:
        r2 = r + d[0]
        c2 = c + d[1]
        if pe_tabla(r2, c2):
            p = s.tabla[r2][c2]
            if p == "--" or p[0] != culoare:
                mutari.append([r, c, r2, c2])


def mutari_glisare(s, r, c, culoare, directii, mutari):
    for d in directii:
        r2 = r + d[0]
        c2 = c + d[1]
        while pe_tabla(r2, c2):
            p = s.tabla[r2][c2]
            if p == "--":
                mutari.append([r, c, r2, c2])
            else:
                if p[0] != culoare:
                    mutari.append([r, c, r2, c2])
                break
            r2 = r2 + d[0]
            c2 = c2 + d[1]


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
    return mutari


def face_mutare(s, m):
    n = copiaza_stare(s)
    r1 = m[0]
    c1 = m[1]
    r2 = m[2]
    c2 = m[3]
    piesa = n.tabla[r1][c1]
    n.tabla[r2][c2] = piesa
    n.tabla[r1][c1] = "--"
    if piesa[1] == "P" and (r2 == 0 or r2 == 7):
        n.tabla[r2][c2] = piesa[0] + "Q"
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


def tabel_pentru(tip):
    if tip == "P":
        return TABEL_PION
    if tip == "N":
        return TABEL_CAL
    if tip == "B":
        return TABEL_NEBUN
    if tip == "R":
        return TABEL_TURN
    if tip == "Q":
        return TABEL_REGINA
    return TABEL_REGE


def evaluare(s, calculator):
    global noduri_evaluate
    noduri_evaluate = noduri_evaluate + 1
    scor_alb = 0
    scor_negru = 0
    for i in range(8):
        for j in range(8):
            p = s.tabla[i][j]
            if p == "--":
                continue
            tabel = tabel_pentru(p[1])
            if p[0] == "w":
                scor_alb = scor_alb + VALOARE[p[1]] + tabel[i][j]
            else:
                scor_negru = scor_negru + VALOARE[p[1]] + tabel[7 - i][j]
    if calculator == "w":
        return scor_alb - scor_negru
    return scor_negru - scor_alb


def minimax(s, adancime, e_max, calculator):
    if adancime == 0:
        return evaluare(s, calculator)

    mutari = mutari_legale(s)
    if len(mutari) == 0:
        if in_sah(s, s.randul):
            if e_max:
                return -MAT - adancime
            return MAT + adancime
        return 0

    if e_max:
        cea_mai_buna = -MAT * 10
        for m in mutari:
            v = minimax(face_mutare(s, m), adancime - 1, False, calculator)
            if v > cea_mai_buna:
                cea_mai_buna = v
    else:
        cea_mai_buna = MAT * 10
        for m in mutari:
            v = minimax(face_mutare(s, m), adancime - 1, True, calculator)
            if v < cea_mai_buna:
                cea_mai_buna = v
    return cea_mai_buna


def alege_mutare(s, adancime):
    global noduri_evaluate
    noduri_evaluate = 0
    calculator = s.randul
    mutari = mutari_legale(s)
    cea_mai_buna_mutare = None
    cea_mai_buna_valoare = -MAT * 10
    for m in mutari:
        v = minimax(face_mutare(s, m), adancime - 1, False, calculator)
        if v > cea_mai_buna_valoare or cea_mai_buna_mutare is None:
            cea_mai_buna_valoare = v
            cea_mai_buna_mutare = m
    return cea_mai_buna_mutare


def nume_patrat(r, c):
    litere = "abcdefgh"
    return litere[c] + str(8 - r)


def text_mutare(m):
    return nume_patrat(m[0], m[1]) + "-" + nume_patrat(m[2], m[3])
