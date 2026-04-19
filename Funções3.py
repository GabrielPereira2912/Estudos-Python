def mostrar_idade_e_nome(nome, idade):
    return f'Olá {nome}, você tem {idade} anos! '


def programa_idade_e_nome():

    while True:
        nome = str(input('Qual seu nome? '))
        idade = int(input('Quantos anos você tem? '))

        impressao = mostrar_idade_e_nome(nome, idade)

        print(impressao)

        repetir = input('Deseja encerrar o programa? s/n ').lower()
        if repetir != 'n':
            print('Encerrando o programa...')
        break
    
programa_idade_e_nome()
