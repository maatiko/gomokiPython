tabuleiro = []

class Gamao:
    def __init__(self, jogador : int):
        self.jogador = jogador
        self.jogador1 = False
        self.jogador2 = False

    def jogador_1_ou_2(self):
        if self.jogador == 1:
            self.jogador1 = True
        else:
            self.jogador2 = True
class Tabuleiro:
    def __init__(self):
        self.tabuleiro = []
 
    def criar_tabuleiro(self):
        for linha in range(19):
            nova_linha = []
            for coluna in range(19):
                nova_linha.append(".")
            self.tabuleiro.append(nova_linha)

    def apresentar_tabuleiro(self):
        for linha in self.tabuleiro:
            for elemento in linha:
                print(elemento, end=" ") 
            print()

    def botar_peca(self,jogador, x ,y ):
        if self.tabuleiro[x][y] == ".":
            if jogador == 1:
                peca = "X"
            else:
                peca = "O"
    
            self.tabuleiro[x][y] = peca


def jogar():
    oponente = input("Insira [1] para jogar contra o computador." \
    "Insira [2] contra um segundo jogador. ")

    
t1 = Tabuleiro()
t1.criar_tabuleiro()
t1.botar_peca(1, 3, 5)
t1.apresentar_tabuleiro()