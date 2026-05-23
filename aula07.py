# def boas_vindas():
#     print('Bem vindo')

# # boas_vindas()

# def boas_vindas(NomedeUsuário):
#     print('Bem vindo(a),' , NomedeUsuário, 'à Ctrl+play')

# # boas_vindas('Felipe')


# def velocidade(distância, tempo):
#     print(distância/tempo)

# velocidade(10, 5)

# def speed(time, distance = 1000):
#     print(distance/time)

# speed(25)


# def menor(a, b):
#     if a<=b:
#         return a
#     else: 
#         return b
    
# a = 5
# b = 3
# print('O menor valor entre', a , 'e' , b,  'é' , menor(a,b))


# def preparaAcai(*ingredientes , tamanho = 'medio'):
#     print('\n Preparando um açaí' , tamanho , 'com os seguintes ingredientes: ')
#     for ingrediente in ingredientes:
#         print('-' , ingrediente)

# preparaAcai('banana' , 'granola')
# preparaAcai('morango' , 'kiwi' , tamanho = 'grande')

# def maior(lista):
#     maiorValor=lista[0]
#     for x in lista:
#         if x>maiorValor:
#             maiorValor = x
#     return maiorValor

# def menor(lista):
#     menorValor=lista[0]
#     for x in lista:
#         if x<menorValor:
#             menorValor = x
#     return menorValor



# def maioremenor(lista):
#     print('maior:' , maior(lista))
#     print('menor:' , menor(lista))

# maioremenor([4,5,6,213,4,23,54])


# def dobraLencol(lencol, gaveta):
#     if(lencol<=gaveta):
#         return 0 
#     else:
#         return 1 + dobraLencol(lencol/2, gaveta)
    
# print(dobraLencol(200, 25))









    