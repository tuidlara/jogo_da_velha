def interface():
    print("   0   1   2")
    print("0 [{}] [{}] [{}]".format(tabuleiro[0][0],tabuleiro[0][1], tabuleiro[0][2]))
    print("1 [{}] [{}] [{}]".format(tabuleiro[1][0],tabuleiro[1][1], tabuleiro[1][2]))
    print("2 [{}] [{}] [{}]".format(tabuleiro[2][0],tabuleiro[2][1], tabuleiro[2][2]))

def validarVitoria(rodada):
    global parar

    #validando tipos de vitórias
    if(tabuleiro[0][0] == rodada and tabuleiro[0][1] == rodada and tabuleiro[0][2] == rodada):
        interface()
        print('O {} foi o campeão.'.format(rodada))
        parar = True

    if(tabuleiro[1][0] == rodada and tabuleiro[1][1] == rodada and tabuleiro[1][2] == rodada):
        interface()
        print('O {} foi o campeão.'.format(rodada))
        parar = True

    if(tabuleiro[2][0] == rodada and tabuleiro[2][1] == rodada and tabuleiro[2][2] == rodada):
        interface()
        print('O {} foi o campeão.'.format(rodada))
        parar = True

    if(tabuleiro[0][0] == rodada and tabuleiro[1][0] == rodada and tabuleiro[2][0] == rodada):
        interface()
        print('O {} foi o campeão.'.format(rodada))
        parar = True

    if(tabuleiro[0][1] == rodada and tabuleiro[1][1] == rodada and tabuleiro[2][1] == rodada):
        interface()
        print('O {} foi o campeão.'.format(rodada))
        parar = True

    if(tabuleiro[0][2] == rodada and tabuleiro[1][2] == rodada and tabuleiro[2][2] == rodada):
        interface()
        print('O {} foi o campeão.'.format(rodada))
        parar = True

    if(tabuleiro[0][0] == rodada and tabuleiro[1][1] == rodada and tabuleiro[2][2] == rodada):
        interface()
        print('O {} foi o campeão.'.format(rodada))
        parar = True

    if(tabuleiro[2][0] == rodada and tabuleiro[1][1] == rodada and tabuleiro[0][2] == rodada):
        interface()
        print('O {} foi o campeão.'.format(rodada))
        parar = True
    
tabuleiro = [[" ", " ", " "],[" ", " ", " "],[" ", " ", " "]]

parar = False
rodada = 'X'
jogadas = 0

#se der 9 jogadas(máximo), ele vai parar o jogo, e mantém rodando enquanto ninguem ganha
while parar == False:
    if jogadas == 9:
        interface()
        print('Empate')
        parar = True

    interface()

    linha  = int(input('Digite a linha escolhida: '))
    coluna = int(input('Digite a coluna escolhida: '))

    if rodada == 'X':
        tabuleiro[linha][coluna] = 'X'
        validarVitoria(rodada) #verifica se ganhou
        jogadas += 1
        rodada = 'O' #passa a vez para o 'O'
    elif rodada == 'O':
        tabuleiro[linha][coluna] = 'O'
        validarVitoria(rodada) #vai verificar se ganhou
        jogadas += 1
        rodada = 'X' #passa a vez para o 'X'

print('Jogo encerrado.')
