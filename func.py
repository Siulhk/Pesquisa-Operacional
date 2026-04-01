import numpy as np

def determinante(a):
    n = len(a)

    if n<1:
        print("Erro")
        
    elif n==1:
        return a[0][0]
        
    elif n==2:
        return a[0][0] * a[1][1] - a[1][0] * a[0][1]
        
    else:
        det = 0

        for j1 in range(n):
            m = []
            for i in range(1,n):
                fileira = []
                for j in range(n):
                    if j!= j1:
                        fileira.append(a[i][j])
                m.append(fileira)
            cofator = (-1) ** j1
            det += cofator * a[0][j1] * determinante(m)
        return det
    

def cofator(a):
    n = len(a)
    b = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            c = []
            for i2 in range(n):
                if i2 == i:
                    continue
                linha = []
                for j2 in range(n):
                    if j2 == j:
                        continue
                    linha.append(a[i2][j2])
                c.append(linha)
            det = determinante(c)
            b[i][j] = ((-1)** (i + j + 2)) * det
    return b

def transpor(a):
    n = len(a)

    for i in range(1,n):
        for j in range(i):
            a[i][j], a[j][i] = a[j][i], a[i][j]

def lerM():
    matriz = np.loadtxt("matriz.txt")
    return matriz


    