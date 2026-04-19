saldo = 1000

while True:
    
    menu = int(input("\nDigite:\n [1] Ver saldo\n [2] Sacar\n [3] Sair\nOpção: "))
    
    if menu == 1:
        print(f'Seu saldo é de {saldo} reais.')
        
    elif menu == 2:
        valor_saque = float(input('\nQuanto você quer sacar?'))
        if valor_saque > saldo:
            print('Valor de saque maior que o  saldo!') 
        else:
            saldo -= valor_saque
            print(f'Saque realizado com sucesso! seu saldo atual é de {saldo} reais.')
            
    elif menu == 3:
        print('Finalizando programa...')
        break
    
    else:
        print ('Valor inválido! Digite 1,2 ou 3.')
