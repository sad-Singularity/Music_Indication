# 1 criar um programa que leia dois numeros e mostre a soma entre eles
# 2 criar um programa que  leia algo pelo teclado e mostre na tela o seu tipo primitivo e todas as informações possiveis sobre ela
# comandos 'is' is print(type(=)) / print(n.isnumeric()) / print(n.isalpha())
#type == para mostrar qual é tipo primitivo
#isnumeric == para dizer se o comando é realmente um numero
#isalpha == para dizer se o comando é realmente uma string

#exercício 1
n1 = int (input('por favor, digite um numero: '))
n2 = int (input('digite um outro numero: '))
s = n1 + n2
print('a soma de {} e {} é igual a:  {}'.format(n1, n2, s))

#exercício 2
n = input('digite algo ai: ')
print(type(n))

