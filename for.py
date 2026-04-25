lista = [1, 2, 3, 4, 5]

for elemento in lista:
    print(elemento)

tupla = (1, 2, 3, 4, 5)

for elemento in tupla:
    print(elemento)

pessoa = {'nome': "Zé Gotinha", 'idade': 'eterno'}
for chave in pessoa.keys():
    print(chave)

for valor in pessoa.values():
    print(valor)

for chave, valor in pessoa.items():
    print(f'{chave}: {valor}')