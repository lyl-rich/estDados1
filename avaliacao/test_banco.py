import pytest
from avaliacao.banco import *

def test_transacao():
    """ Verifica se o sorteio devolve um dos 3 valores permitidos """
    
    t = transacao()
    assert t in [Transacao.SAQUE, Transacao.DEPOSITO, Transacao.PAGAMENTO]


def test_cliente_chegou():
    """ Verifica se a função devolve True ou False """
    
    resultado = cliente_chegou()
    assert resultado == True or resultado == False


def test_simulacao_completa():
    """ Roda a simulação e verifica se os resultados são números válidos (não negativos) """
    
    clientes, espera_media, tempo_extra = banco()
    assert clientes >= 0
    assert espera_media >= 0
    assert tempo_extra >= 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
