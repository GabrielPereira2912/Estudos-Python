lista_compras = []

numero_de_itens = int(input('Quantos itens vão ser comprados?'))

for i in range(numero_de_itens):
    item = str(input(f'Digite o item {i+1}: '))
    lista_compras.append(item)
print('A sua lista ficou assim:')

for item in lista_compras:
    print('-', item)
