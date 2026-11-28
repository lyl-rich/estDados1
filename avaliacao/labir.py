from pilhas.pilha import Pilha
from time import sleep
from enum import Enum
import random
import os


class Marca(Enum):
    Livre = " "
    Parede = "█"    #(ASCII 219)
    Visitado = "."
    Beco = "░"      #(ASCII 176)

def cria():
    n = 15
    labir = [[Marca.Livre for _ in range(n)] for _ in range(n)]


    for i in range(n):
        labir[0][i] = Marca.Parede      #cima
        labir[n-1][i] = Marca.Parede    #baixo
        labir[i][0] = Marca.Parede      #esquerda
        labir[i][n-1] = Marca.Parede    #direita

    for i in range(1, n - 1):
        for j in range(1, n - 1):
            if random.randrange(3) == 0:
                labir[i][j] = Marca.Parede
            else:
                labir[i][j] = Marca.Livre

    labir[1][1] = Marca.Livre           #spawn
    labir[n - 2][n - 1] = Marca.Livre   #saída
    
    return labir


def exibe(x, y, labir):
    os.system('cls' if os.name == 'nt' else 'clear')
    
    for i in range(len(labir)):
        linha = ""
        for j in range(len(labir)):
            if (i == x and j == y):
                linha += "☺"   #(ASCII 1)
            else:
                linha += labir[i][j].value
        print(linha)
    sleep(0.2)


def sai(labir):
    n = len(labir)
    i, j = 1, 1
    p = Pilha()
    
    while True:
        labir[i][j] = Marca.Visitado
        
        #rato verifica ao redor:
        if (labir[i][j + 1] == Marca.Livre):    #direita
            p.empilhar((i, j))
            j += 1
        elif (labir[i + 1][j] == Marca.Livre):  #baixo
            p.empilhar((i, j))
            i += 1
        elif (labir[i][j - 1] == Marca.Livre):  #esquerda
            p.empilhar((i, j))
            j -= 1
        elif (labir[i - 1][j] == Marca.Livre):  #cima
            p.empilhar((i, j))
            i -= 1
        elif (p.vazia()):
            return False
        else:
            labir[i][j] = Marca.Beco
            i, j = p.desempilhar()      #volta
            
        exibe(i, j, labir)
        
        if (i == (n - 2) and j == (n - 1)):     #achou saida (n-2, n-1)
            return True



while True:
    labirinto = cria()
    if (sai(labirinto)):
        print("\nSaída econtrada!")
    else:
        print("\nSem saída!")
        
    dnv = input("[press] - Continue\n[0] - Sair\n")
    if (dnv == '0'): break