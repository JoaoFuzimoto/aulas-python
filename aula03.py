convidados = ['Gustavo' , 'João' , 'Felipe' , 'Rafael'] 
# print(convidados)

# print('Primeiro convidado da festa: ' + convidados [0])

# print(convidados[-2])

convidados[3] = 'Laura'
# print(convidados)

# v1= convidados.count('a')
# print(v1)

convidados.append('Guilherme')
# print(convidados)

convidados.insert(0, 'Yuri')
# print(convidados)

del convidados[4]
# print(convidados)

cr1 = convidados.pop()
# print(convidados)
# print(cr1)

adm = convidados[0]

convidado_removido= convidados.pop(-3)


cr2 = 'João'
convidados.remove(cr2)

# print(convidados)

convidados.sort()
# print(convidados)

convidados.sort(reverse = True)
# print(convidados)

numero = [1, 3, 47, 76, 9, 11, 32, 89]
numero.sort()
# print(numero)

numero2 = sorted(numero, reverse=True)
# print(numero2)

numeros2 = list(range(1,10))
# print(numeros2)

# print(min(numeros2))

# print(max(numeros2))

convidados3 = convidados[:]
# print(convidados3)

pessoasXtimes = [
    ['João', 'Felipe', 'Alessandro', 'Guilherme', 'Maria'],
                  ['Palmeiras', 'Corinthians', 'São Paulo', 'Flamengo', 'Ituano']
                  ]
                
print(pessoasXtimes[0][3])

print(len(pessoasXtimes))


