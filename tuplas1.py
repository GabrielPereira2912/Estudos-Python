frutas = ('maçã', 'banana', 'laranja', 'uva')

menu = int(input('Oque você deseja fazer?\n[1] Verificar se banana existe na tupla.\n[2] Adicionar a fruta abacaxi na tupla\n '))

if menu ==1:
    
    if 'banana' in frutas:
        print('Banana existe na tupla.')
    else:
        print('Banana não existe na tupla.')

if menu==2:
    
    fruta_add = 'abacaxi'
    frutas_lista = list(frutas)
    frutas_lista.append(fruta_add)
    frutas = frutas_lista
    print(f'A fruta {fruta_add} foi adicionada na tupla!\n{frutas}')
    