class Pilha:
    def __init__(self):
        self.itens = []

    def empilhar(self, valor):
        self.itens.append(valor)

    def desempilhar(self):
        if self.esta_vazia():
            raise Exception("Pilha vazia!")
        return self.itens.pop()

    def topo(self):
        if self.esta_vazia():
            raise Exception("Pilha vazia!")
        return self.itens[-1]

    def esta_vazia(self):
        return len(self.itens) == 0

    def __str__(self):
        return f"Pilha: {self.itens}"



p = Pilha()
p.empilhar(10)
p.empilhar(20)
p.empilhar(30)
print(p)


print("Topo:", p.topo())


p.desempilhar()
print("Novo topo:", p.topo())


while not p.esta_vazia():
    print("Removendo:", p.desempilhar())

if p.esta_vazia():
    print("A pilha está vazia!")