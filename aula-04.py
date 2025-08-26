import matplotlib.pyplot as plt
from fontTools.misc.cython import returns
from matplotlib.patches import Circle

#matriz = [[1,2,3],[5,6,7],[9,10,11],[13,14,15]] #4/3
#plt.imshow(matriz,'cool')
#plt.colorbar()
#plt.show()

'''matriz = [[1,2,3],[5,6,7],[9,10,11],[13,14,15]]
print(matriz[0])
print(type(matriz[0]))
print(matriz[0][1])
print(matriz[1][0])
print(matriz[3][1])

matriz = [[1,2,3],[5,6,7],[9,10,11],[13,14,15]]
for i in range(len(matriz)):
    for j in range(len(matriz[0])):
        print(f" matriz[{i}] [{j}] = {matriz [i][j]}")'''

def cria_matriz(linhas,colunas):
    matriz = []
    for i in range(linhas):
        lista = []
        for j in range(colunas):
            lista.append(0)
        matriz.append(lista)
    return matriz
def mostra_matriz(matriz):
    for linha in matriz:
        print(linha)
    return

def plot_matriz(matriz):
    plt.imshow(matriz,'hot')
    plt.colorbar()
    plt.show()

diagonal = cria_matriz(10, 10)
for i in range(len(diagonal)):
    for j in range(len(diagonal[0])):
        if i == j:
            diagonal[i][i] = 1

for i in range(len(diagonal)): #mais eficiente
    j = i
    diagonal[i][i] = 1
plot_matriz(diagonal)

contra_diagonal = cria_matriz(10,10)
for i in range(len(contra_diagonal)):
    for j in range(len(contra_diagonal[0])):
        if i+j == len(contra_diagonal) - 1:
            diagonal[i][j] = 1
plot_matriz(contra_diagonal)

xadrez = cria_matriz(8,8)
for i in range(len(xadrez)):
    for j in range(len(xadrez[0])):
        if i%2 == j%2:
            xadrez[i][j] = 0
        else:
            xadrez[i][j] = 1
plot_matriz(xadrez)



circulo = cria_matriz(1000,1000)
raio = len(circulo)/2
for i in range(len(circulo)):
    for j in range(len(circulo[0])):
        if (i-raio)**2 + (j-raio)**2 <= raio**2:
            circulo[i][j] = 1
        else:
            circulo[i][j]= 0
plot_matriz(circulo,)

