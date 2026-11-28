import pytest
from avaliacao.labirinto import *

def test_cria_labirinto():
    lab = cria()
    assert len(lab) == 15               #tem 15 linhas?
    assert len(lab[0]) == 15            #15 colunas?
    assert lab[1][1] == Marca.LIVRE     #entrada livre
    assert lab[13][14] == Marca.LIVRE   #saída 
    assert lab[0][0] == Marca.PAREDE    #borda de parede


def test_labirinto_com_saida():
    P = Marca.PAREDE
    L = Marca.LIVRE
    
    #matriz "manualmente"
    lab = [
        [P, P, P, P],
        [P, L, L, P],
        [P, P, L, L],
        [P, P, P, P]
    ]
    assert sai(lab) == True


def test_labirinto_sem_saida():
    P = Marca.PAREDE
    L = Marca.LIVRE
    
    lab = [
        [P, P, P, P],
        [P, L, P, P],
        [P, P, P, L],
        [P, P, P, P]
    ]
    assert sai(lab) == False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])