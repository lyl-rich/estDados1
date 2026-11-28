from lista_ligada.no import No

class ListaLigada:

    def __init__(self):
        self._primeiro: No = None
        self._ultimo: No = None
        self._tamanho = 0

    def enfileirar(self, item):
        """ Adiciona no fim da lista """

        novo_no = No(item)
        if self.vazia():
            self._primeiro = self._ultimo = novo_no
        else:
            self._ultimo.proximo = novo_no
            self._ultimo = novo_no
        self._tamanho += 1


    def desenfileirar(self):
        """ Remove o primeiro item da lista e o retorna """

        if self.vazia():
            return None
        
        item_removido = self._primeiro.item
        self._primeiro = self._primeiro.proximo
        
        if self.vazia():
            self._ultimo = None

        self._tamanho -= 1

        return item_removido


    def vazia(self):
        return self._tamanho == 0

    def tamanho(self):
        return self._tamanho