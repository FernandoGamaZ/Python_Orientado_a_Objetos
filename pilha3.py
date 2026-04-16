class Desfazer_e_Refazer:
   def __init__(self):
    self.historico = []
    self.desfeitos  = []


   def adicionar(self, valor):
      self.historico.append(valor)
      self.desfeitos.clear() 
      return self.historico


   def desfazer(self):
      if not self.historico:
        print("Não há o que desfazer.")
        return None
      else:
        acao_desfeita = self.historico.pop()
        self.desfeitos.append(acao_desfeita) 
        return acao_desfeita

   def refazer(self):
      if not self.desfeitos:
        print("Não há o que refazer.")
        return
      acao = self.desfeitos.pop()
      self.historico.append(acao)
      print(f"Refeito: {acao}")

   def imprimir_historico(self):
      print(f"Histórico: {self.historico}")
      print(f"Desfeitos: {self.desfeitos}")



d = Desfazer_e_Refazer()
d.adicionar('ANDAR')
d.adicionar('CORRER')
d.adicionar('PULAR')
d.imprimir_historico()
d.desfazer()
d.imprimir_historico()
d.refazer()
d.imprimir_historico()
