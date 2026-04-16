class Navegacao:
    def __init__(self,paginas):
        self.paginas = paginas
        self.historico = []

    def visitas (self, paginas):
        self.historico.append(paginas)

    def ultima_visita(self):
        if not self.historico:
            print("Nenhuma página visitada.")
        else:
            print(f"Última página visitada: {self.historico[-1]}")

    def voltar(self):
        if not self.historico:
            print("Nenhuma página para voltar.")
        else:
            pagina_voltar = self.historico.pop()
            print(f"Voltando para a página: {pagina_voltar}")

    def __str__(self):
        return f"Histórico de navegação: {self.historico}"

    
barco = Navegacao(paginas=None)
barco.visitas("www.google.com")
barco.visitas("www.facebook.com")
barco.visitas("www.youtube.com")

print(barco)

barco.ultima_visita()
barco.voltar()
print(barco)
barco.voltar()
print(barco)
barco.voltar()
print(barco)
barco.voltar()
print(barco)