def classificar_idade():
    nome = input('Digite seu nome: ')
    idade = int(input('Digite sua idade: '))

    if idade < 12:
        print(f'{nome}, Você é criança')
    elif idade >= 12 and idade <= 17:
        print(f'{nome}, Você é adolescente')
    elif idade >= 18 and idade <= 59:
        print(f'{nome}, Você é um adulto')
    else:
        print(f'{nome}, Você é idoso')

# Chamada:
classificar_idade()
