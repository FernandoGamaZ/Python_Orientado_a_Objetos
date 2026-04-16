class Chamada_Consultorio:
    def __init__ (self, nome):
        self.nome = nome
        self.lista = []

    def pacientes(self, nome):
        if nome in self.lista:
            print(f"O/A {nome} já está na lista")
        else:
            self.lista.append(nome)
            print(f"{nome} foi adicionado para ser chamado")
    
    def chamada(self):
        if not self.lista:
            print("O nome não está na lista")
        else:
            nome_chamado = self.lista.pop(0)
            print(f"Chamando {nome_chamado} para consulta!")

    def __str__(self):
        return (f"Chamada do Consultório: {self.lista}")
    
    
c= Chamada_Consultorio(nome=None)

c.pacientes("Fernando")
c.pacientes("Levi")
c.pacientes("Kayo")
print(c)
c.chamada()
print(c)
c.chamada()
print(c)


    