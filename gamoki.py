tabuleiro = []

class Gamao:
    def _init_(self, jogador : int):
        self.jogador = jogador
        self.jogador1 = False
        self.jogador2 = False

    def jogador_1_ou_2(self):
        if self.jogador == 1:
            self.jogador1 = True
        else:
            self.jogador2 = True
  

def criar_tabuleiro():
    for linha in range(19):
        nova_linha = []
        for coluna in range(19):
            nova_linha.append(".")
        tabuleiro.append(nova_linha)
def apresentar_tabuleiro():
    for linha in tabuleiro:
        for elemento in linha:
            print(elemento, end=" ") 
        print()