# ==========================
# LIBRARY OPERASI MATRIKS
# ==========================

def ordo(m):
    return len(m), len(m[0])


def tampilkan(data):

    if isinstance(data, (int, float, str)):
        print(data)
        return

    for baris in data:
        print(baris)


# ==========================
# OPERASI DASAR
# ==========================

def tambah(a, b):
    baris, kolom = ordo(a)

    hasil = []

    for i in range(baris):
        temp = []
        for j in range(kolom):
            temp.append(a[i][j] + b[i][j])
        hasil.append(temp)

    return hasil


def kurang(a, b):
    baris, kolom = ordo(a)

    hasil = []

    for i in range(baris):
        temp = []
        for j in range(kolom):
            temp.append(a[i][j] - b[i][j])
        hasil.append(temp)

    return hasil


def kali_skalar(m, k):
    hasil = []

    for i in range(len(m)):
        temp = []
        for j in range(len(m[0])):
            temp.append(m[i][j] * k)
        hasil.append(temp)

    return hasil


def transpose(m):
    hasil = []

    for j in range(len(m[0])):
        temp = []

        for i in range(len(m)):
            temp.append(m[i][j])

        hasil.append(temp)

    return hasil


def perkalian(a, b):

    if len(a[0]) != len(b):
        return "Perkalian tidak dapat dilakukan"

    hasil = []

    for i in range(len(a)):
        temp = []

        for j in range(len(b[0])):

            jumlah = 0

            for k in range(len(b)):
                jumlah += a[i][k] * b[k][j]

            temp.append(jumlah)

        hasil.append(temp)

    return hasil


# ==========================
# MATRIKS IDENTITAS
# ==========================

def identitas(n):

    hasil = []

    for i in range(n):
        temp = []

        for j in range(n):
            if i == j:
                temp.append(1)
            else:
                temp.append(0)

        hasil.append(temp)

    return hasil


# ==========================
# DETERMINAN
# ==========================

def determinan_2x2(m):

    return (m[0][0] * m[1][1]) - (m[0][1] * m[1][0])


def determinan_3x3(m):

    a = m[0][0]
    b = m[0][1]
    c = m[0][2]

    d = m[1][0]
    e = m[1][1]
    f = m[1][2]

    g = m[2][0]
    h = m[2][1]
    i = m[2][2]

    return (
        a*(e*i - f*h)
        - b*(d*i - f*g)
        + c*(d*h - e*g)
    )


# ==========================
# MINOR
# ==========================

def minor_3x3(m):
    n = len(m)
    hasil = []

    for i in range(n):
        baris_hasil = []

        for j in range(n):

            # Membentuk submatriks
            sub = []

            for r in range(n):
                if r == i:
                    continue

                temp = []

                for c in range(n):
                    if c == j:
                        continue

                    temp.append(m[r][c])

                sub.append(temp)

            # Determinan submatriks 2x2
            det = (sub[0][0] * sub[1][1]) - (sub[0][1] * sub[1][0])

            baris_hasil.append(det)

        hasil.append(baris_hasil)

    return hasil


# ==========================
# KOFAKTOR
# ==========================

def kofaktor_3x3(m):

    minor = minor_3x3(m)

    hasil = []

    for i in range(len(minor)):

        baris = []

        for j in range(len(minor[0])):

            baris.append(((-1) ** (i + j)) * minor[i][j])

        hasil.append(baris)

    return hasil


# ==========================
# ADJOIN
# ==========================

def adjoin_3x3(m):

    kof = kofaktor_3x3(m)

    hasil = []

    for j in range(len(kof)):
        hasil.append([])

        for i in range(len(kof)):
            hasil[j].append(kof[i][j])

    return hasil


# ==========================
# INVERS 2x2
# ==========================

def invers_2x2(m):

    det = determinan_2x2(m)

    if det == 0:
        return "Matriks tidak memiliki invers"

    hasil = [
        [m[1][1], -m[0][1]],
        [-m[1][0], m[0][0]]
    ]

    return kali_skalar(hasil, 1/det)


def invers_3x3(m):

    det = determinan_3x3(m)

    if det == 0:
        return "Matriks tidak memiliki invers"

    adj = adjoin_3x3(m)

    hasil = []

    for i in range(len(adj)):

        baris = []

        for j in range(len(adj[0])):

            baris.append(adj[i][j] / det)

        hasil.append(baris)

    return hasil
    