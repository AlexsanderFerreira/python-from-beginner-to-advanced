"""
Exercicio usando a função len(), imput(), fatiamento, condições e operadores lógicas...
"""
nome = input("Digite seu nome: ")
idade = input("Digite sua idade: ")

if nome != '' and idade != '':
    print(f"Seu nome é {nome}")
    print(f"Seu nome invertido é {nome[::-1]}")
    print(f"Seu nome contém (ou não) espaços") # Esse eu não me recordei e não consegui fazer, conferi depois na solução do professor
    print("Seu nome tem", len(nome), "Letras")
    print(f"A primeira letra do seu nome é", nome[0])
    print(f"A última letra do seu nome é", nome[-1])
else:
    print("Desculpe, você deixou campos vazios.")

"""
Solução Professor:

nome = input("Digite seu nome: ")
idade = input("Digite sua idade: ")

if nome and idade:
    print(f"Seu nome é {nome}")
    print(f"Seu nome invertido é {nome[::-1]}")
    
    if '' in nome:
        print("Seu nome CONTÉM espaços")
    else:
        print("Seu nome NÃO contém espaços")

    print("Seu nome tem", len(nome), "Letras")
    print(f"A primeira letra do seu nome é", nome[0])
    print(f"A última letra do seu nome é", nome[-1])
else:
    print("Desculpe, você deixou campos vazios.")

"""
    