"""
Interando strings com while
"""
# Usar indices
name = 'Alexsander Ferreira Iloy' # Iteráveis

index = 0
new_name = ''
while index < len(name):
    letter = name[index]
    new_name += f'*{letter}'
    index += 1

new_name += '*'
print(new_name)
# 'A*l*e*x*s*a*n*d*e*r* *F* *I*l*o*y*'