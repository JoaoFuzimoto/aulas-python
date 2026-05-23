    # id_employeer = int(input())
    # time = int(input())
    # money = float(input())

    # salary = time*money

    # print(f'NUMBER = {id_employeer}')
    # print(f'SALARY = U$ {salary:.2f}')

# password = int(input())

# if password == 2002:
#  print('Acesso Permitido')
# else:
#  print('Senha Invalida')

days = int(input())

year = days//365
remaining1 = days%365

month = remaining1//30
remaining2 = remaining1%30

day = remaining2

print(f'{year} ano(s)\n{month} mes(es)\n{day} dia(s)')

