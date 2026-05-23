import math 

#calcular potenciação
# print(math.pow(2,3))

#arredondar valores para cima
# print(math.ceil(2.5))
#arrendondar para baixo
# print(math.trunc(2.5)) #apenas remove as casas decimais
# print(math.floor(3.7))

#calcular raíz quadrada
# print(math.sqrt(100))

# num = int(input('Digite um número: '))
# sr = math.sqrt(num)
# print(f'A raiz de {num} é igual á {sr:.2f}')

import os 

# if os.path.exists('calculadora'):
#     os.remove('calculadora')
#     print('arquivo removido')
# else:
#     print('O arquivo não existe')

# print(dir(math))

import calculadora

print(calculadora.mul(10, 77))

