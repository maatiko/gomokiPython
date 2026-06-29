class Tabuleiro:
    def __init__(self, tamanho = 19):
        self.tamanho = tamanho
        self.tabuleiro = []
        self.ponto_jogador1 = self.ponto_jogador2 = self.ponto_ia = self.empate = 0 
    
    def criar_tabuleiro(self):
        #Cria tabuleiro separado do init, para poder recomeçar a partida se desejado
        self.tabuleiro = []
        for linha in range(self.tamanho):
            nova_linha = []
            for coluna in range(self.tamanho):
                nova_linha.append(".")
            self.tabuleiro.append(nova_linha)

    def apresentar_tabuleiro(self):
        #Apresenta o tabuleiro, 
        #Cabeçalho
        print("  ", end="")
        for coluna in range(self.tamanho):
            print(f"{coluna:2}", end=" ")
        print()
        #Linhas
        for i, linha in enumerate(self.tabuleiro):
            print(f"{i:2}", end=" ")
            for elemento in linha:
                print(f"{elemento:2}", end=" ")
            print()

    def botar_peca(self,peca, linha,coluna ):
        #Colocar a peça do tabuleiro,
        if 0 <= linha < self.tamanho and 0 <= coluna < self.tamanho :
            if self.tabuleiro[linha][coluna] == ".":
                self.tabuleiro[linha ][coluna] = peca
                self.ultima_peca = ( linha , coluna )

    def checagem_vitoria(self, linha , coluna,peca_jogador):
        
        #checagem de vitória ocorre quando ocorre a repetição de 5 vezes de "X" ou "O"
        #retorna um booleano, True ou False
        #preciseu utilizar o "".join, pois nas checagem da linha funcionava sem, porém para o resto das checagens não estava funcionando
       
        vitoria = peca_jogador * 5

        #com a linha e coluna, consegui aplicar os conceitos de listas, no qual deixa bem tranquilo e legível,usando o for
        linha_jogada = "".join(self.tabuleiro[linha])
        if vitoria in linha_jogada:
            return True
        
        vertical_jogada = []
        for i in range(self.tamanho):
           vertical_jogada.append(self.tabuleiro[i][coluna])
        if vitoria in "".join(vertical_jogada):
            return True
        
         #já nas diagonais primárias e secundárias, é mais complexo, pois elas não tem tamanho constante definido
        #então nos dois eu utilizei um While, com a primeira parte ele volta para o "início do diagonal"
        #depois que chega nesse início, ele começa descer e armazenar os valores, que eu posso comparrar com a vitoria

        diagonal_primaria = []
        linha_diag_p = linha
        coluna_diag_p = coluna

        while linha_diag_p > 0 and coluna_diag_p > 0:
            linha_diag_p -= 1
            coluna_diag_p -= 1
        while linha_diag_p < self.tamanho and coluna_diag_p < self.tamanho:
            diagonal_primaria.append(self.tabuleiro[linha_diag_p][coluna_diag_p])
            linha_diag_p += 1
            coluna_diag_p += 1
        if vitoria in "".join(diagonal_primaria):
            return True
        
        
        diagonal_secundaria = []
        linha_diag_s = linha
        coluna_diag_s = coluna
        while linha_diag_s > 0 and coluna_diag_s < self.tamanho - 1:
            linha_diag_s -= 1
            coluna_diag_s += 1
        while linha_diag_s < self.tamanho and coluna_diag_s >= 0:
            diagonal_secundaria.append(self.tabuleiro[linha_diag_s][coluna_diag_s])
            linha_diag_s += 1
            coluna_diag_s -= 1
        if vitoria in "".join(diagonal_secundaria):
            return True
        
        return False

class IAGomoku :

    def __init__(self, peca_ia = "O", peca_jogador ='X'):
        self.peca_ia = peca_ia
        self.peca_jogador = peca_jogador

    def escolher_jogada(self, tabuleiro):

        #1 checagem : "se eu ganhasse ?" 
        #analisa se existe uma jogada na qual garante a vitória da IA, checando o tabuleiro inteiro
        for i in range(tabuleiro.tamanho):
            for j in range(tabuleiro.tamanho):
                if tabuleiro.tabuleiro[i][j] == ".":
                    tabuleiro.tabuleiro[i][j] = self.peca_ia
                    if tabuleiro.checagem_vitoria(i , j , self.peca_ia):
                        tabuleiro.tabuleiro[i][j] = '.'
                        return i,j
                        #se deu certo, volto essa jogada, para tudo o que está embaixo
                    tabuleiro.tabuleiro[i][j] = "."
                        #caso não, retorno a peça como ela era antes, vou para a próxima checagem

        #2 checagem : "se meu oponente ganhar ? "
        #finge que é o oponente, ver se existe alguma jogada que o oponente pode jogar que o faz ganhar e tenta impedi-lá
        for i in range(tabuleiro.tamanho):
            for j in range(tabuleiro.tamanho):
                if tabuleiro.tabuleiro[i][j] == '.': 
                    tabuleiro.tabuleiro[i][j] = self.peca_jogador
                    if tabuleiro.checagem_vitoria(i,j,self.peca_jogador):
                        tabuleiro.tabuleiro[i][j] = '.'           
                        return i, j                           
                        #caso encontre uma vitória próxima humana, ele faz um bloqueio
                    else:
                        tabuleiro.tabuleiro[i][j] = '.' 
                        #caso não, ele retorna a ordem normal e continua no código
        
        
        #3 checagem : no inicio de jogo, quando não há muitas peças, a melhor alternativa é encher as peças no centro 
        # depois de encher de peças no centro, a regra 3 começará a disparar
        #o dicionário foi utilizado, caso o oponente jogasse no meio, o programa consegue detectar qual lugar do meio pode ser jogado
        quantidade_peca = 0
        for linha in tabuleiro.tabuleiro:
            quantidade_peca += linha.count("X")
            quantidade_peca += linha.count("O")
        if quantidade_peca == 1:
            meio = tabuleiro.tamanho // 2
            jogadas = [
            (meio, meio),
            (meio-1, meio),
            (meio+1, meio),
            (meio, meio-1),
            (meio, meio+1),
            (meio-1, meio-1),
            (meio-1, meio+1),
            (meio+1, meio-1),
            (meio+1, meio+1)]

            for linha, coluna in jogadas:
                if tabuleiro.tabuleiro[linha][coluna] == ".":
                    return linha, coluna
                
        #4 checagem : "se não vou ganhar, nem perder, vou jogar próximo a minha peças"
        #checo ao todas as peças nos redores, jogo aonde tem mais peças conectadas
        # as quatro primeiras são cima,baixo,esquerda e direita, com as últimas sendos as diagonais
        for i in range(tabuleiro.tamanho):
            for j in range(tabuleiro.tamanho):

                    if tabuleiro.tabuleiro[i][j] != '.':
                        continue

                    if i > 0 and tabuleiro.tabuleiro[i-1][j] == self.peca_ia:
                        return i, j
                
                    if i < tabuleiro.tamanho - 1 and tabuleiro.tabuleiro[i+1][j] == self.peca_ia:
                        return i, j
                
                    if j > 0 and tabuleiro.tabuleiro[i][j-1] == self.peca_ia:
                     return i, j
                  
                    if j < tabuleiro.tamanho - 1 and tabuleiro.tabuleiro[i][j+1] == self.peca_ia:
                       return i, j

                    if i > 0 and j > 0 and tabuleiro.tabuleiro[i-1][j-1] == self.peca_ia:
                        return i, j
                        
                    if i > 0 and j < tabuleiro.tamanho - 1 and tabuleiro.tabuleiro[i-1][j+1] == self.peca_ia:
                        return i, j
                        
                    if i < tabuleiro.tamanho - 1 and j > 0 and tabuleiro.tabuleiro[i+1][j-1] == self.peca_ia:
                        return i, j
                        
                    if i < tabuleiro.tamanho - 1 and j < tabuleiro.tamanho - 1 and tabuleiro.tabuleiro[i+1][j+1] == self.peca_ia:
                       return i, j
                    
       
    
def pedir_jogada(tabuleiro : Tabuleiro, jogador:str):
    #colocamos numa função as jogadas, que retornam numa tupla
    #fica mais fácil e não tenho que repetir código demais no jogar()
    #tratamento de erro bem tranquilinho
    while True:
        print(f"{jogador}")
        try:
            linha = int(input(("Digite uma linha (0 a 18): ")))
            coluna = int(input("Digite uma coluna (0 a 18): "))
        
            if 0 > linha or tabuleiro.tamanho < linha:
                raise ValueError("Essa linha não está no tabuleiro")
        
            if 0 > coluna or tabuleiro.tamanho < coluna:
                raise ValueError("Essa coluna não está no tabuleiro")
            if tabuleiro.tabuleiro[linha][coluna] != ".":
                raise ValueError("Essa posição está ocupada")
                
            return linha,coluna
        except ValueError as erro:
            print(f"Erro: {erro}")
  

def jogar():
    repeticao = 0
    while True:
        #Onde ocorre o jogo em si
        if repeticao == 0:#Sistema para fazer manter a pontuação interna da classe tabuleiro
            tabuleiro = Tabuleiro(19)
        if tabuleiro.ponto_jogador1 > 0 or tabuleiro.ponto_ia > 0 or tabuleiro.ponto_jogador2 > 0 or tabuleiro.empate > 0:
            print(f"PONTUAÇÃO JOGADOR 1 = {tabuleiro.ponto_jogador1}")
            print(f"PONTUAÇÃO JOGADOR 2 = {tabuleiro.ponto_jogador2}")
            print(f"PONTUAÇÃO JOGADOR IA = {tabuleiro.ponto_ia}")

        tabuleiro.criar_tabuleiro() 
        ia = IAGomoku()
        jogador = 1
        turno = 0
        print("-"* 40)
        print("Bem Vindo ao Gomoku em Python!")
        print("-"*40)
        
        
        #Checagem se vai jogar contra o computador ou outro jogador
        while True:
            try:
                opcao = int(input("Insira [1] para jogar contra o computador\nInsira [2] contra um segundo jogador. "))
                if opcao not in (1,2):
                    raise ValueError
                break
            except ValueError:
                print("Coloque um valor válido! Digite 1 ou 2")
                
        
        
        oponente = opcao
    
        while True:

            #o ritmo é : jogador 1 -----> jogador 2(IA/Outro Jogador)
            tabuleiro.apresentar_tabuleiro()
            #As peça atual, no final desse loop, tem uma troca de jogador, para assim conseguir manter a troca continua dos jogadpres
            if jogador == 1:
                peca_atual = "X"
            else:
                peca_atual = "O"
        
            print("_" * 40)
            print(f"TURNO : {turno + 1}")
            print("_" * 40)
            
            if jogador == 1: # O ocorre no turno do jogador 1
                jogada_jogador = pedir_jogada(tabuleiro,"Vez do Jogador 1: ")
                tabuleiro.botar_peca(peca_atual,jogada_jogador[0] , jogada_jogador[1])
                print(f"O jogador 1 jogou na linha {jogada_jogador[0]} e na coluna {jogada_jogador[1]}")
            else:
                if oponente == 1:#O que a IA faz no seu turno
                    print("Vez da IA [O] (Computando....)")
                    jogada_jogador = ia.escolher_jogada(tabuleiro)
                    tabuleiro.botar_peca(peca_atual,jogada_jogador[0],jogada_jogador[1])
                    print(f"A IA jogou na linha {jogada_jogador[0]} e na coluna {jogada_jogador[1]}")
                if oponente == 2:#O que o outro jogador faz no seu turno
                    jogada_jogador = pedir_jogada(tabuleiro,"Vez do Jogador 2: ")
                    tabuleiro.botar_peca(peca_atual,jogada_jogador[0] , jogada_jogador[1])
                    print(f"O jogador 2 jogou na linha {jogada_jogador[0]} e na coluna {jogada_jogador[1]}") 

            
            #A checagem é feita após a jogada dos jogadores, assim caso a vitória ocorra, já vai ser mostrado
            if tabuleiro.checagem_vitoria(jogada_jogador[0],jogada_jogador[1],peca_atual):
                tabuleiro.apresentar_tabuleiro()
                if oponente == 1 and jogador == 2:
                    print("Acabou o jogo! A IA ganhou dessa vez!")
                    tabuleiro.ponto_ia += 1
                elif oponente == 2 and jogador == 2:
                    print("Acabou o jogo! O jogador 2 é o vencedor!")
                    tabuleiro.ponto_jogador2 += 1
                else:
                    print("Acabou o jogo! O jogador 1 é o vencedor!")
                    tabuleiro.ponto_jogador1 += 1
                break
            if turno == 360:
                tabuleiro.apresentar_tabuleiro()
                print("Fim de jogo! O tabuleiro está cheio. Temos um Empate!")
                tabuleiro.empate += 1
            #parte importante: sem isso não haveria troca de jogadores, fazendo o código inútil
            if jogador == 1:
                jogador = 2
            else:
                jogador = 1  
            
            turno += 1
        #no loop externo, tem uma forma de refazer o jogo, caso o jogador queira
        #armazenara a pontuação do jogador 1, jogador 2 e da IA
        resposta = input("Deseja mais uma rodada?[S]/[N]").upper()
        while resposta not in ("S","N"):
            resposta = input("Resposta Inválida.\n"
                             "Deseja mais uma rodada?[S]/[N]\n").upper()
        if resposta !="S":
            print("Obrigado por jogar! Até a próxima!")
            break
        else : 
            repeticao += 1
        

jogar()

            
       

