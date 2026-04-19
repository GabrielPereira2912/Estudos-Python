lista = []

while True:

    lista_compras = int(input('Oque você quer fazer?\n[1]Adicionar um item na lista\n[2]Remover um item\n[3]Mostrar a lista\n[4]Encerrar o programa\n'))

    if lista_compras == 1:
       item_lista = str(input('Qual item você quer adicionar a lista?'))
       lista.append(item_lista)
       print(f'O item {item_lista} foi adicionado com sucesso!')

    elif lista_compras == 2:
        remover_item = input('Qual item você deseja remover?')
        if remover_item in lista:
            lista.remove(remover_item)
            print(f'O item {remover_item} foi removido com sucesso!')
        else:
            print('Esse item não existe na lista!')    

    elif lista_compras == 3:
        print('Lista atual:')
        for item in lista:
                print(f'- {item}')
                
    elif lista_compras == 4:
        print('Você escolheu sair. Encerrando programa...')
        
        break
    
    else:
        print('Opção inválida. Por favor, digite 1,2,3 ou 4.')
        