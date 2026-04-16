class Impressao:

    def __init__(self, arquivo):
        self.ordem = []
        self.arquivo = arquivo

    
    def adicionando_arquivo(self, arquivo):
        self.ordem.append(arquivo)
        print(f"Arquivo {arquivo} adicionado com sucesso.")

    def imprimindo(self):
        if  not self.ordem:
            print("Nao existe arquivos para impressao")
        else:
            imprimir = self.ordem.pop(0)
            print(f"Arquivo {imprimir} impresso com sucesso.")
    
    def __str__(self):
        return (f"Arquivos para impressao: {self.ordem}")

imp = Impressao(arquivo=None)

imp.adicionando_arquivo("Santos.pdf")
imp.adicionando_arquivo("TungSahurGuilherme.pdf")
imp.adicionando_arquivo("AmoaAna.txt")
print(imp)
imp.imprimindo()
print(imp)
imp.imprimindo()
print(imp)
imp.imprimindo()
print(imp)
imp.imprimindo()
print(imp)