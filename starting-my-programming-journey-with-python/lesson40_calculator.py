""" Calculator - While

Tentei desenvolver só com o que o professor falou inicialmente, que queria uma calculadora que fizesse conta de + - / *

Vendo ele fazendo a calculadora, de primeira já vi que o que usei para me basear no while estava 'errado' e não fiz uma opção que continuasse pedindo mais contas ou opção
para sair da calculadora.
"""
first_number = int(input('Enter the first number: '))
operator = input('Do you want to add (+), subtract (-), multiply (*), or divide (/) ? ')
second_number = int(input('Enter the second number: '))

while operator == '+' or operator == '-' or operator == '*' or operator == '/':
    if operator == '+':
        result = first_number + second_number
    elif operator == '-':
        result = first_number - second_number
    elif operator == '*':
        result = first_number * second_number
    else:
        result = first_number / second_number

    print(f'{first_number} {operator} {second_number} = {result}')
    break

"""
Maneira que o professor desenvolveu:

Calculadora com while
while True:
    numero_1 = input('Digite um número: ')
    numero_2 = input('Digite outro número: ')
    operador = input('Digite o operador (+-/*): ')

    numeros_validos = None

    try:
        num_1_float = float(numero_1)
        num_2_float = float(numero_2)
        numeros_validos = True
    except:
        numeros_validos = None

    if numeros_validos is None:
        print('Um ou ambos os números digitados são inválidos.')
        continue

    operadores_permitidos = '+-/*'

    if operador not in operadores_permitidos:
        print('Operador inválido.')
        continue

    if len(operador) > 1:
        print('Digite apenas um operador.')
        continue

    ###

    sair = input('Quer sair? [s]im: ').lower().startswith('s')

    if sair is True:
        break
"""

