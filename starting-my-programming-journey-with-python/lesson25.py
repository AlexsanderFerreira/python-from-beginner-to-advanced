"""
Interpolação básica de strings
s - string
d e i - int
f - float
x e X - Hexadecimal (ABCDEF0123456789) o x minusculo gera um Hexadecial com letras minusculas e o X maiusculo gera um Hexadecimal com letras maiusculas.
"""
nome = 'Alexsander'
preco = 1000.95897643
variavel = '%s, o preço é R$%.2f' % (nome, preco) # Eu coloquei só %s porque ele já identifica que é a variavel string e a segunda float.
print(variavel)
print('O hexadecimal de %d é %08X' % (1500, 1500)) # Usei o %08X para gerar um hexadecimal com 8 digitos, caso o numero seja menor que 8 digitos ele preenche com zeros a esquerda.