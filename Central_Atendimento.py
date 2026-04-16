class CentralAtendimento:
    def __init__(self):
        self.pilha = []

    def adicionar_chamada(self, id_chamada):
        self.pilha.append(id_chamada)
        print(f"Chamada {id_chamada} adicionada à pilha")

    def proxima_chamada(self):
        if self.pilha:
            print(f"Próxima chamada a ser atendida: {self.pilha[-1]}")
        else:
            print("Não há chamadas na pilha")

    def atender_chamada(self):
        if self.pilha:
            atendida = self.pilha.pop()
            print(f"Atendendo chamada {atendida}")
        else:
            print("Nenhuma chamada para atender")

    def verificar_pilha(self):
        if self.pilha:
            print("Ainda há chamadas na pilha:", self.pilha)
        else:
            print("A pilha está vazia")



central = CentralAtendimento()


central.adicionar_chamada(101)
central.adicionar_chamada(102)
central.adicionar_chamada(103)


central.proxima_chamada()


central.atender_chamada()


central.proxima_chamada()

central.verificar_pilha()

central.proxima_chamada()

central.atender_chamada()

central.verificar_pilha()

central.proxima_chamada()

central.atender_chamada()

central.verificar_pilha()