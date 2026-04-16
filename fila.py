class Fila:
    def __init__(self, numero):
        self.numero  = numero
        self.fila = []
    
    def enfileirar(self, numero):
        if numero in self.fila:
            print(f"O número {numero} já está na fila.")
        else:
            print(f"Enfileirando número {numero}.")
            self.fila.append(numero)

    def desenfileirar(self):
        if not self.fila:
            print("fila vazia.")
        else:
            numero_removido = self.fila.pop(0)
            print(f"Desenfileirando número {numero_removido}.")
            
    def __str__(self):
        return (f"Fila: {self.fila}")


    
f = Fila(numero=None)
f.enfileirar(1)
f.enfileirar(4)
f.enfileirar(5)
print(f)
f.desenfileirar()
print(f)
f.desenfileirar()
print(f)
f.desenfileirar()
print(f)
f.desenfileirar()
print(f)