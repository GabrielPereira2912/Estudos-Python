def calcular_imc(peso, altura):
    return peso / (altura ** 2)

def programa_imc():
    while True:
        altura = float(input('Qual sua altura? '))
        
        if altura > 2.50:
            print('Altura inválida! Por favor, digite a sua altura corretamente.')
            continue
        
        peso = float(input('Qual seu peso? '))
        break

    resultado = calcular_imc(peso, altura)
    print(f'O seu índice de massa corporal é {resultado:.2f}')

# Chamada do programa (interface com o usuário)
programa_imc()
