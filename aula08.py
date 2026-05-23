with open('arquivo.txt', 'w') as arquivo:
    arquivo.write('teste\n')
    arquivo.write('teste')


arquivo = open('arquivo.txt')
    

with open('herois.txt', 'w') as herois:
    herois.write('Homem Aranha\nHomem de Ferro')
    
with open('herois.txt', 'r') as herois:
    conteudo = herois.read()

# print(conteudo)

# with open('arquivo.txt', 'a') as arquivo:
#     arquivo.write('\nlancha')

# with open('arquivo.txt', 'r') as arquivo:
#     linha = arquivo.readline()

#     while linha:
#         print(linha)
#         linha = arquivo.readline()

with open('arquivo.txt', 'r') as f:
    linhas = f.readlines()

# print(linhas)

# arquivo = open('arquivo.txt')
# for x in arquivo:
#     print(x)


arquivo1 = open('arquivo.txt', 'a')
arquivo1.write('\nautomovel')


arquivo1.close()



arq = 'texto.txt'
try:
    arquivo2 = open(arq,'r')
except FileNotFoundError:
    with open(arq, 'w') as f:
        f.write('novo arquivo')

