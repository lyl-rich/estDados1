from fila.fila import Fila
from arrays.lista import Lista
from enum import IntEnum
import random

class Transacao(IntEnum):
    SAQUE = 60
    DEPOSITO = 90
    PAGAMENTO = 120
    
def cliente_chegou():
    return random.randrange(30) == 0

def transacao():
    return random.choice([Transacao.SAQUE, Transacao.DEPOSITO, Transacao.PAGAMENTO])


def banco():
    fim = 14400
    fila = Fila()
    guiches = Lista(3)
    for _ in range(guiches.capacidade):
        guiches.adicionar(0)

    tempo = 0
    clientes = 0
    espera = 0.0

    while (tempo < fim or not fila.vazia()):
        if cliente_chegou() and tempo < fim:
            fila.enfileirar(tempo)      #guarda o o tempo que chegou (s)
            
        for i in range(guiches.capacidade):
            if (guiches.obter(i) == 0 and not fila.vazia()):
                hora_chegada = fila.desenfileirar()     #retorna o tempo que chegou (s)
                espera += (tempo - hora_chegada) / 60   #(agora - hr q chegou) / pra minuto
                guiches.alterar(i, transacao())         #ocupa c/ tempo q vai ficar
                clientes += 1


        for i in range(guiches.capacidade):
            if (guiches.obter(i) > 0):
                guiches.alterar(i, guiches.obter(i) - 1)

        tempo += 1

    espera_media = espera / clientes if (clientes > 0) else 0   #espera geral / p tds
    tempo_extra = (tempo - fim) / 60        #tempo gasto - fim teórico
    return clientes, espera_media, tempo_extra


if __name__ == "__main__":
    clientes, espera_media, tempo_extra = banco() 
    print(f"Total de clientes atendidos..: {clientes}")
    print(f"Tempo médio de espera na fila: {espera_media:.1f} min")
    print(f"Tempo extra de expediente....: {tempo_extra:.1f} min")