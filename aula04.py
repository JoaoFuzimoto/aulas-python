# n1 = 1.36*10**4
# n2 = 9**6

# t1 = 'joao'
# t2 = 'fuzi'

# igualdade

# print(n1*5 == n2)

# print(t1 == t2)

# if n1>n2:
#  print(n1 , 'é maior que' , n2)

# else:
#  print(n2 , 'é maior que' , n1 )

#  desigualdade ou diferente

# print(n1 != n2)
# print(t1 != t2)

# print(n1<n2)

# print(t1 <= t2)

# print('12' < 'doze')

# print(1<2<3)

# print(1<2 and 2<3)

# print(1==2 or 2<3)

# nota = float(input('Digite sua media final: '))

# if nota>=6:
#  print('Aprovado!')
# elif 4 < nota < 6:
#  print('Recuperação!')
# else:
# #  print('Reprovado!')

# n1 = 'Janeiro'
# n2 = 'Fevereiro'
# n3 = 'Março'
# n4 = 'Abril'
# n5 = 'Maio'
# n6 = 'Junho'
# n7 = 'Julho'
# n8 = 'Agosto'
# n9 = 'Setembro'
# n10 = 'Outubro'
# n11 = 'Novembro'
# n12 = 'Dezembro'





# mes = int(input('Digite um mês do ano: '))

# if mes == 1:
#  print(n1)
# elif mes == 2:
#  print(n2)
# elif mes == 3:
#  print(n3)
# elif mes == 4:
#  print(n4)
# elif mes == 5:
#  print(n5)
# elif mes == 6:
#  print(n6)
# elif mes == 7:
#  print(n7)
# elif mes == 8:
#  print(n8)
# elif mes == 9:
#  print(n9)
# elif mes == 10:
#  print(n10)
# elif mes == 11:
#  print(n11)
# else:
#  print(n12)
 

codigo = int(input('Digite o código do seu pedido: '))
qtd = int(input('Digite a quantidade: '))

if codigo == '1':
    print('Total: R$' , 4*qtd)
elif codigo == '2':
    print('Total: R$' , 4.50*qtd)

elif codigo == '3':
    print('Total: R$' , 5*qtd)
elif codigo == '4':
    print('Total: R$' , 2*qtd)
else:
    print('Total: R$' , 1.50*qtd)




