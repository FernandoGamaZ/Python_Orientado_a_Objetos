class Pilhas:

    def __init__(self, item):
        self.item = item
        self.pilha = []

    
    def push(self, item):
        if item in self.pilha:
            print(f"Item {item} já existe na pilha.")
        else:
            print(f"Adicionando item {item} à pilha.")
        self.pilha.append(item)
     

    def pop(self):
        if not self.pilha:
            print("Pilha vazia.")
        else:
            print(f"Removendo item {self.pilha} da pilha. ")
            self.pilha.pop()
        

Pilha = Pilhas(item=None)
Pilha.push(5)
Pilha.push(10)
Pilha.push(20)
print(Pilha.pilha)
Pilha.pop()
print(Pilha.pilha)
Pilha.pop()
print(Pilha.pilha)
Pilha.pop()
print(Pilha.pilha)

