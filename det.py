matriz = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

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
    
print(determinante(matriz))