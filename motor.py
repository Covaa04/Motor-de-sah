DIRECTII_CAL = [[-2, -1], [-2, 1], [-1, -2], [-1, 2], [1, -2], [1, 2], [2, -1], [2, 1]]
DIRECTII_REGE = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
DIRECTII_TURN = [[-1, 0], [1, 0], [0, -1], [0, 1]]
DIRECTII_NEBUN = [[-1, -1], [-1, 1], [1, -1], [1, 1]]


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


def nume_patrat(r, c):
    litere = "abcdefgh"
    return litere[c] + str(8 - r)


def text_mutare(m):
    return nume_patrat(m[0], m[1]) + "-" + nume_patrat(m[2], m[3])
