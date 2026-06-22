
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
            self.tabuleiro[x - 1][y -1] = peca
            self.ultima_peca = ( x-1, y-1)
    def checar_vitoria(self):
       vitoria_coluna_X = []
       vitoria_coluna_0 = []
       for i in range(19):
            self.tabuleiro[i][self.ultima_peca[1]]
            if self.tabuleiro[i][self.ultima_peca[1]] == "X":
                vitoria_coluna_X.append(self.tabuleiro[i][self.ultima_peca[1]])
                if vitoria_coluna_X.count('X') == 5:
                    self.vitoria_X = True
                    print("O X Venceu!!")
            elif self.tabuleiro[i][self.ultima_peca[1]] != "X":
                vitoria_coluna_X = []
        


    
t1 = Tabuleiro()
t1.criar_tabuleiro()
t1.apresentar_tabuleiro()
print("#"*30)
t1.botar_peca(1, 3, 5)
t1.botar_peca(1, 4, 5)
t1.botar_peca(1, 10, 5)
t1.botar_peca(1, 6, 5)
t1.botar_peca(1, 7, 5)
t1.botar_peca(1, 8, 5)
t1.apresentar_tabuleiro()
t1.checar_vitoria()
print("#"*30)
def jogar():
    oponente = input("Insira [1] para jogar contra o computador." \
    "Insira [2] contra um segundo jogador. ")
    if oponente == 1:
        computador = True
    else:
        segundo_jogador = True
    while True:

        jogada_linha= int(input("Insira a linha que a peça sera jogada: "))
        jogada_coluna = int(input("Insira a coluna em que será jogada: "))

        if jogada_linha < 0 or jogada_linha > 19 or jogada_coluna < 0 or jogada_coluna > 19:
            print("Tente Novamente")
        else:
            t1.botar_peca(1, jogada_linha, jogada_coluna)
            t1.apresentar_tabuleiro()
        #if computador :
            #insira a inteligência artificial do bot
        if "." not in t1.tabuleiro:
            print("Empate!")
            break


