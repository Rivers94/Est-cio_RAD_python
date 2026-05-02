import time
import sys
import editor_texto
def conversor():
    def dolar():
        try:
            a = float(input("Digite o valor em REAIS você quer converter: "))
            conver_dolar = a * 0.2
            type_slowly(f"Convertendo....... o valor em dólar é {conver_dolar:.2f}",0.2)
        except:
            type_slowly("Error!! Não identificamos a sua resposta... reiniciando a conversão...", 0.01)
            dolar()
    def euro():
        try:
            a = float(input("Digite o valor em REAIS você quer converter: "))
            conver_euro = a * 0.17
            type_slowly(f"Convertendo....... o valor em euro é {conver_euro:.2f}",0.2)
        except:
            type_slowly("Error!! Não identificamos a sua resposta... reiniciando a conversão...", 0.01)
            euro()
    def pesos():
        try:
            a = float(input("Digite o valor em REAIS você quer converter: "))
            conver_pesos = a * 4.69
            type_slowly(f"Convertendo....... o valor em pesos cubanos é {conver_pesos:.2f}",0.2)
        except:
            type_slowly("Error!! Não identificamos a sua resposta... reiniciando a conversão...", 0.01)
            pesos()
    def iene():
        try:
            a = float(input("Digite o valor em REAIS você quer converter: "))
            conver_iene = a * 31.09
            type_slowly(f"Convertendo....... o valor em iene é {conver_iene:.2f}",0.2)
        except:
            type_slowly("Error!! Não identificamos a sua resposta... reiniciando a conversão...", 0.01)
            iene()

    banner_converssor = """
    ________________________________
    |                              |
    |          CONVERSOR           |
    |                              |
    |          MONETÁRIO           |
    |                              |
    |______________________________|

    [1] Dólar
    [2] Euro
    [3] Pesos (cubanos)
    [4] Iene 
    [5] Voltar
    """
    type_slowly(banner_converssor, 0.01)
    try:
        escolha_conver = int(input("R: "))

        if escolha_conver == 1:
            dolar()
        elif escolha_conver == 2:
            euro()
        elif escolha_conver == 3:
            pesos()
        elif escolha_conver == 4:
            iene()
        elif escolha_conver == 5:
            main()
    except:
        type_slowly("Error! Não foi idenficado a sua resposta... voltando reiniciando sistema CONVERSOR MONETÁRIO...", 0.01)
        conversor()
def game():
    def historia():
        while True:
            chat_1 = f"""
            Azalon... um reino repleto de guerreiros e sábios da magia.
            Todos inclusive você, lutam contra monstros que sai de portais misteriosos á décadas...
            Mas graças a vários Guerreiros, Magos e Arqueiros de elite... o reino é sempre protegido.

            A história começa em um período caótico...
            Seu mundo está em período de guerra novamente!!
            Mas dessa vez... o reino de Azalon precisa de você {nome_jogador}!!

            Você se encontra com vários monstros no reino de Azalon... Goblins, Dragões médios e Orcs...
            E acaba esbarrando em um ORC com um machado grande!

            ELE TENTA TE CORTAR AO MEIO!!!

            -----------------------------------------------------------------------------------------------
            O que vai fazer? 

            [1] Atacar!!
            [2] Correr...
            -----------------------------------------------------------------------------------------------
            """
            type_slowly(chat_1, 0.05)
            {print(personagem.status())}
            try:
                escolha_1 = int(input("R: "))

                if escolha_1 == 1:
                    if isinstance(personagem, Fogo):
                        print(personagem.habilidade())
                        break
                    elif isinstance(personagem, Gelo):
                        print(personagem.habilidade())
                        break
                    elif isinstance(personagem, Eletrico):
                        print(personagem.habilidade())
                        break
                    elif isinstance(personagem, Mago):
                        print(personagem.habilidade())
                        break
                    elif isinstance(personagem, Cura):
                        print(personagem.habilidade())
                        break    
                    elif isinstance(personagem, Proteção):
                        print(personagem.habilidade())
                        break
                    elif isinstance(personagem, Buffer):
                        print(personagem.habilidade())
                        break
                    elif isinstance(personagem, Natureza):
                        print(personagem.habilidade())
                        break
                    elif isinstance(personagem, Necromante):
                        print(personagem.habilidade())
                        break
                    elif isinstance(personagem, Tank):
                        print(personagem.habilidade())
                        break
                    elif isinstance(personagem, Esgrima):
                        print(personagem.habilidade())
                        break
                    elif isinstance(personagem, Cavalheiro):
                        print(personagem.habilidade())
                        break
                elif escolha_1 == 2:
                    type_slowly(f"Você desvia por pouco do ataque do ORC!!\n E você corre pela sua vida para fora do reino...", 0.01)
                    print("OBRIGADO POR JOGAR! HAVERÁ NOVAS ATUALIZAÇÕES :D")
                    break
            except:
                type_slowly("Error!! Não foi indenficado a sua resposta...\n Estamos reiniciando a história.", 0.01)
    class Guerreiro:
        def __init__(self,nome,nivel=1):
            self.nome = nome
            self.nivel = nivel
            self.vida = 100

        def status(self):
            print(f"\n--- {self.nome} (Nível {self.nivel}) ---")
            print(f"Vida: {self.vida}")
            print(f"Tipo: {self.__class__.__name__}")
        def habilidade(self):
           print(f"CORTE DIAGONAL: {self.nome}, executa um corte no alvo!")

    class Tank(Guerreiro):
        def __init__(self, nome, dano=0, vida=0,nivel=1):
            super().__init__(nome,nivel)

            self.dano = 30
            self.vida = 150
            self.efeito = "Stun"
        def habilidade(self):
            print(f"MARTELO DA JUSTIÇA: {self.nome}, dá uma poderosa MARTELADA!!\n O alvo está com {self.efeito}")

    class Esgrima(Guerreiro):
        def __init__(self, nome, dano=0,nivel=1):
            super().__init__(nome,nivel)

            self.dano = 50
            self.vida = 90
            self.efeito = "Sangrando"
        def habilidade(self):
            print(f"DISPARADA DE SANGUE: {self.nome}, executa um corte elegante e limpo em uma DISPARADA!!\n O alvo está {self.efeito}")

    class Cavalheiro(Guerreiro):
        def __init__(self, nome, dano=0,nivel=1):
            super().__init__(nome,nivel)

            self.dano = 40
            self.vida = 110
            
        def habilidade(self):
            print(f"CORTE DA JUSTIÇA: {self.nome}, executa um corte determinado cheio de JUSTIÇA!!")               

    class Mago:

        def __init__(self, nome, nivel=1):
            self.nome = nome
            self.nivel = nivel
            self.mana = 100
            self.vida = 60

        def status(self):
            print(f"\n--- {self.nome} (Nível {self.nivel}) ---")
            print(f"Vida: {self.vida}")
            print(f"Tipo: Mago de {self.__class__.__name__}")
            print(f"Mana: {self.mana}")
        def habilidade(self):
            print(f"DISPARO DE ENERGIA: {self.nome}, dispara uma esfera de energia mágica!")

    class Fogo(Mago):
        def __init__(self,nome, efeito, dano=0, nivel=1):
            super().__init__(nome, nivel)

            self.dano = 50
            self.efeito = "Queimadura"
        def habilidade(self):
            print(f"BOLA DE FOGO: {self.nome}, disparou a BOLA DE FOGO\n Agora o alvo está {self.efeito}!!")

    class Gelo(Mago):
        def __init__(self, nome,dano=0, nivel=1):
            super().__init__(nome, nivel)

            self.dano = 30
            self.efeito = "Lentidão"

        def habilidade(self):
            print(f"RAJADA GLACIAL: {self.nome}, dispada uma rajada congelante!!\n O alvo está com {self.efeito}")
            
    class Eletrico(Mago):
        def __init__(self, efeito, dano=0,nivel=1):
            super().__init__(nome, nivel)

            self.dano = 40
            self.efeito = "Paralisia"
        def habilidade(self):
            print(f"RAIO: {self.nome}, Dispara uma RAIO rápido e faltal!!\n O alvo está {self.efeito}")

    class Cura(Mago):
        def __init__(self,nome, dano=0,nivel=1):
            super().__init__(nome, nivel)

            self.dano = 0
            self.cura = 25
        def habilidade(self):
            print(f" BENÇÃO DA CURA: {self.nome}, começa a CURAR as feridas!\n O alvo recupera {self.cura} de vida")

    class Proteção(Mago):
        def __init__(self,nome, dano=0,nivel=1):
            super().__init__(nome, nivel)

            self.dano = 0
        def habilidade(self):
            print(f"BARREIRA MÁGICA: {self.nome}, cobre usando uma BARREIRA, protegendo o alvo!!")

    class Buffer(Mago):
        def __init__(self, nome, dano=0,nivel=1):
            super().__init__(nome, nivel)   

            self.dano = 0
            self.efeito = "FORÇA ELEVADA"
        def habilidade(self):
            print(f"BUFF FÚRIA ESPARTANA: {self.nome}, com apenas um gesto... o alvo recebe {self.efeito}!!!")

    class Natureza(Mago):
        def __init__(self,nome, dano=0,nivel=1):
            super().__init__(nome, nivel)
        def habilidade(self):
            print(f"GOLEM DE PEDRA: {self.nome}, invoca uma GOLEM DE PEDRA pronto pra batalhar!!")

    class Necromante(Mago):
        def __init__(self,nome, dano=0,nivel=1):
            super().__init__(nome, nivel)
        def habilidade(self):
            print(f"SOLDADO CAÍDO: {self.nome}, invoca uma um SOLDADO morto-vivo pronto pra batalhar pelo seu senhor!!")

    def Guerreiro_classico(nome_player):


        banner_guerreiro = """
        --------------------------
        |                        |
        |    TIPO DE GUERREIRO   |
        |                        |
        --------------------------

        [1] TANK
        [2] ESGRIMA
        [3] CAVALHEIRO
        """
        type_slowly(banner_guerreiro, 0.01)

        try:
            escolha_guerreiro = int(input("R: "))

            if escolha_guerreiro == 1:
                tank = Tank(nome= nome_player)
                personagem = tank
                return personagem
                
            elif escolha_guerreiro == 2:
                esgrima = Esgrima(nome= nome_player)
                personagem = esgrima
                return personagem

            elif escolha_guerreiro == 3:
                cavalheiro = Cavalheiro(nome= nome_player)
                personagem = cavalheiro
                return personagem   
        except:
            print("Não foi possível identificar sua resposta...\n configurando para um GUERREIRO CLÁSSICO")
            guerreiro_normal = Guerreiro(nome= nome_player)
            personagem = guerreiro_normal
            return personagem
    def mago(nome_player):

        def mago_invocador():
            banner_invocador = """
            ------------------------
            |        ESCOLHA       |
            |           UM         |
            |       INVOCADOR      |
            ------------------------

            [1] NATUREZA
            [2] NECROMANTE
            """
            type_slowly(banner_invocador, 0.01)
            try:    
                invocador_mago = int(input("R: "))

                if invocador_mago == 1:
                    mago_natureza = Natureza(nome= nome_player)
                    personagem = mago_natureza
                    return personagem
                elif invocador_mago == 2:
                    mago_necromante = Necromante(nome= nome_player)
                    personagem = mago_necromante
                    return personagem
            except:
                print("Não foi possível identificar sua resposta...\n configurando para um MAGO CLÁSSICO")
                mago_normal = Mago(nome= nome_player)
                personagem = mago_normal
                return personagem

        def suporte_mago():
            banner_suporte = """
            ------------------------
            |        ESCOLHA       |
            |           UM         |
            |        SUPORTE       |
            ------------------------

            [1] CURA
            [2] PROTEÇÃO
            [3] BUFFER
            """
            type_slowly(banner_suporte, 0.01)
            try:    
                mago_suporte = int(input("R: "))

                if mago_suporte == 1:
                    mago_cura = Cura(nome = nome_player)
                    personagem = mago_cura
                    return personagem
                elif mago_suporte == 2:
                    mago_protecao = Proteção(nome= nome_player)
                    personagem = mago_protecao
                    return personagem
                elif mago_suporte == 3:
                    mago_buffer = Buffer(nome= nome_player)
                    personagem = mago_buffer
                    return personagem
                
            except:
                print("Não foi possível identificar sua resposta...\n configurando para um MAGO CLÁSSICO")
                mago_normal = Mago(nome= nome_player)
                personagem = mago_normal
                return personagem

        def ataque_elemento():
            banner_ataque = """
            ------------------------
            |        ESCOLHA       |
            |           UM         |
            |        ELEMENTO      |
            ------------------------

            [1] FOGO
            [2] GELO
            [3] ELÉTRICO
            """
            type_slowly(banner_ataque, 0.01)
            try:    
                mago_ataque = int(input("R: "))

                if mago_ataque == 1:
                    mago_fogo = Fogo(nome= nome_player)
                    personagem = mago_fogo
                    return personagem
                elif mago_ataque == 2:
                    mago_gelo = Gelo(nome= nome_player)
                    personagem = mago_gelo
                    return personagem
                elif mago_ataque == 3:
                    mago_raio = Eletrico(nome= nome_player)
                    personagem = mago_raio
                    return personagem
                
            except:
                print("Não foi possível identificar sua resposta...\n configurando para um MAGO CLÁSSICO")
                mago_normal = Mago(nome= nome_player)
                personagem = mago_normal
                return personagem

        banner_mago = """
        --------------------------
        |                        |
        |       TIPO DE MAGO     |
        |                        |
        --------------------------

        [1] ATAQUE
        [2] SUPORTE
        [3] INVOCADOR
        """
        type_slowly(banner_mago, 0.01)

        try:
            escolha_mago = int(input("R: "))

            if escolha_mago == 1:
                return ataque_elemento()
            elif escolha_mago == 2:
                return suporte_mago()
            elif escolha_mago == 3:
                return mago_invocador()
        except:
            print("Não foi possível identificar sua resposta...\n configurando para um MAGO CLÁSSICO")
            mago_normal = Mago(nome= nome_player)
            personagem = mago_normal
            return personagem
    personagem = ""
    inicio_game= """
    ------------------------------------
    |                                  |
    |                                  |
    |         LENDA DO HERÓI           |
    |                                  |
    |                                  |
    ------------------------------------

    ESCOLHA UM HERÓI:
    [1] MAGO
    [2] GUERREIRO
    [3] ARQUEIRO (EM DESENVOLVIMENTO)
    [4] Voltar
    """
    type_slowly(inicio_game, 0.01)
    try:    
        escolha_game = int(input("R: "))
        if escolha_game == 1:
            nome_jogador = input("Qual o nome do jogador?\n R: ")
            personagem = mago(nome_jogador)
            historia()
        elif escolha_game == 2:
            nome_jogador = input("Qual o nome do jogador?\n R: ")
            personagem = Guerreiro_classico(nome_jogador)
            historia() 
        elif escolha_game == 3:
            print("Fase de desenvolvimento....")
            type_slowly("Redirecinando para escolher novamente a Classe.....", 0.01)
            game()
        elif escolha_game == 4:
            main()
    except:
        type_slowly("Error!! Não identificamos a resposta... reiniciando o game...", 0.01)
        game()
def calculadora():
    def soma():
        print("ADIÇÃO")
        a = float(input("Primeiro número: "))
        b = float(input("Segundo número: "))
        c = a + b

        print("A soma é : ", c)
        continuar = int(input("Continuar?\n [1] Sim\n [2] Não\n R: "))
        if continuar == 1:
            calculadora()
        elif continuar == 2:
            main()
        else:
            print("Erro! Resposta não é número inteiro!\n Redirecionando para o início da calculadora")
            calculadora()

    def sub():
        print("SUBTRAÇÃO")
        a = float(input("Primeiro número: "))
        b = float(input("Segundo número: "))
        c = a - b
        print("A subtração é : ", c)
        continuar = int(input("Continuar?\n [1] Sim\n [2] Não\n R: "))
        if continuar == 1:
            calculadora()
        elif continuar == 2:
            main()
        else:
            print("Erro! Resposta não é número inteiro!\n Redirecionando para o início da calculadora")
            calculadora()

    def div():
        print("DIVISÃO")
        a = float(input("Primeiro número: "))
        b = float(input("Segundo número: "))
        c = a / b
        print("A divisão é : ", c)
        continuar = int(input("Continuar?\n [1] Sim\n [2] Não\n R: "))
        if continuar == 1:
            calculadora()
        elif continuar == 2:
            main()
        else:
            print("Erro! Resposta não é número inteiro!\n Redirecionando para o início da calculadora")
            calculadora()

    def mult():
        print("MULTIPLICAÇÃO")
        a = float(input("Primeiro número: "))
        b = float(input("Segundo número: "))
        c = a * b
        print("A multiplicação é : ", c)
        continuar = int(input("Continuar?\n [1] Sim\n [2] Não\n R: "))
        if continuar == 1:
            calculadora()
        elif continuar == 2:
            main()
        else:
            print("Erro! Resposta não é número inteiro!\n Redirecionando para o início da calculadora")
            calculadora()

    def potencia():
        print("POTÊNCIA")
        a = float(input("Primeiro número: "))
        b = float(input("Segundo número: "))
        c = a ** b
        print("A potência é : ", c)
        continuar = int(input("Continuar?\n [1] Sim\n [2] Não\n R: "))
        if continuar == 1:
            calculadora()
        elif continuar == 2:
            main()
        else:
            print("Erro! Resposta não é número inteiro!\n Redirecionando para o início da calculadora")
            calculadora()

    
    painel_calculadora = """
    Escolha uma das opções abaixo:
    
    [1] ADIÇÃO
    [2] SUBTRAÇÃO
    [3] DIVISÃO
    [4] MULTIPLICAÇÃO
    [5] POTÊNCIA
    [6] VOLTAR
    """
    type_slowly(painel_calculadora, 0.01)
    try:
        escolha_cal = int(input("R: "))
        if escolha_cal == 1:
            soma()
        elif  escolha_cal == 2:
            sub()
        elif escolha_cal == 3:
            div()
        elif escolha_cal == 4:
            mult()
        elif escolha_cal == 5:
            potencia()
        elif escolha_cal == 6:
            main()
    except: 
        print("Error! Você não digitou um número inteiro! Exemplo: 1, 2, 3, 4...")
        calculadora()        
    
def type_slowly(texto, velocidade=0.01):
    """Escreve o texto lentamente."""
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush() # Força a exibição imediata
        time.sleep(velocidade) # Tempo de atraso
    print()
def main():
    painel = """
    [1] Calculadora
    [2] Game
    [3] Conversor monetário
    [4] Editor Texto
    """

    print("    BEM VINDO AO PROGRAMA UNIPY!!\n     o universo em python ;)   ")

    type_slowly(painel,0.1)
    try:    
        escolha = int(input("R: "))
        if escolha == 1:
            calculadora()
        elif escolha == 2:
            game()
        elif escolha == 3:
            conversor()
        elif escolha == 4:
            editor_texto.main()
    except:
        type_slowly("Error! Não identificamos sua resposta, digite um número inteiro (ex: 1, 2, 3 ...)", 0.01)
        main()       
if __name__ == "__main__":
    main()
