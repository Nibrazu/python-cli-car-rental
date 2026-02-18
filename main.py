import os
import platform
import time
# cSpell:ignore Onix, Mobi, preco, codigo

def limpar_tela():
    os.system("cls" if platform.system() == "Windows" else "clear")


def menu():
    while True:
        limpar_tela()
        print()
        print("===============================")
        print("Bem Vindo à locadora de carros!")
        print("===============================")
        print()
        print("O que deseja fazer?")
        print()    
        print("1 - Mostrar portfólio | 2 - Alugar um carro | 3 - Devolver um carro")
        try:            
            escolha = int(input().strip())
            if (escolha >= 1) and (escolha <= 3):
                return escolha
            print("Escolha inválida, tente novamente.") 
            time.sleep(3)
        except ValueError:
            print("Escolha inválida, tente novamente.")
            time.sleep(3)


def ler_codigo():
    while True:
        try:
            cod = int(input("Código: "))
            if (cod in carros):
                return cod
            print("Digite um código valido.")
        except ValueError:
            print("Digite um código valido.")


def ler_dias():
    while True:
        try:
            dias = int(input("Dias: ").strip())
            if dias > 0:
                return dias
            print("Digite um número maior que zero.")
        except ValueError:
            print("Digite um número válido.")           


def portfolio():
    limpar_tela()
    print()
    print("=========")
    print("Portfolio")
    print("=========")
    print()
    for k, (carro, preco) in carros.items():
        print([k], carro, "- R$ ", preco, " /dia")
    print()


def alugar_carro():
    if not carros:
        print("Não há carros disponíveis no momento.")
        time.sleep(2)
        return
    
    while True:    
        print()
        print("======")
        print("Alugar")
        print("======")
        print("Escolha o código do carro:")
        cod = ler_codigo()

        print("Escolha por quantos dias deseja alugar:")
        dias = ler_dias()

        limpar_tela()
        print("PROCESSANDO PEDIDO")

        nome, preco = carros[cod]
        total = preco * dias

        time.sleep(2)
        limpar_tela()

        print(f"Você escolheu {nome} por {dias} dias.")
        print()
        print(f"O aluguel totalizará R$ {total:.2f}".replace(".", ","))
        print()
        print("Deseja alugar?")
        print("1 - SIM | 2 - NÃO")
        resp = input().strip()
        if resp == "1":
            carros_alugados[cod] = carros.pop(cod)
            print()
            print(f"Parabéns, você alugou {nome} por {dias} dias.")
            return
        elif resp == "2":
            return    
        print("Resposta inválida. Digite apenas 1 ou 2.")
        time.sleep(2)
        continue


def devolver_carro():
    if not carros_alugados:
        print("Não há carros alugados no momento.")
        time.sleep(2)
        return

    while True:
        limpar_tela()
        print("Segue a lista de carros alugados. Qual você deseja devolver?\n")

        for k, (carro, preco) in carros_alugados.items():
            print([k], carro, "- R$ ", preco, " /dia")

        print("\nEscolha o código do carro que deseja devolver:")
        try:
            cod = int(input("Código: ").strip())
            if cod in carros_alugados:
                limpar_tela()
                print("PROCESSANDO PEDIDO")
                time.sleep(2)

                nome, preco = carros_alugados[cod]
                carros[cod] = carros_alugados.pop(cod)

                limpar_tela()
                print(f"Obrigado por devolver o carro {nome}.")
                time.sleep(2)
                return

            print("Digite um código válido.")
            time.sleep(2)

        except ValueError:
            print("Digite um código válido.")
            time.sleep(2)



def continuar_sair():
    while True:
        print()
        print("========================")
        print("1 - CONTINUAR | 2 - SAIR")
        print("========================")

        resp = input().strip()
        if resp in ("1", "2"):
            return resp
        
        print("Resposta inválida. Digite apenas 1 ou 2.")
        time.sleep(3)
        limpar_tela()

    
carros = {
    0: ("Chevrolet Tracker", 120),
    1: ("Chevrolet Onix", 90),
    2: ("Chevrolet Spin", 150),  
    3: ("Hyundai HB20", 85),
    4: ("Hyundai Tucson", 120),
    5: ("Fiat Uno", 60),
    6: ("Fiat Mobi", 70),
    7: ("Fiat Pulse", 130),
}

carros_alugados = {}

# MAIN FLOW 

while True:    
    escolha = menu()

    #Portfolio
    if escolha == 1:
        portfolio()

    #Alugar
    elif escolha == 2:
        portfolio()
        alugar_carro()

    #Devolver
    elif escolha == 3:
        devolver_carro()

    if continuar_sair() == "2":
        print("Encerrando.")
        break