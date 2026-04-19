while True:
    
    pergunta = input('[1] Adicionar um nome no arquivo\n[2] Ver nomes no arquivo\n[3] Apagar todos os nomes do arquivo \n ').lower()
    
    if pergunta == '1':
        
        with open('cadastro.txt', 'a') as arquivo:
            
            nome = input('Qual nome deseja adicionar?\n')
            
            arquivo.write(nome + '\n')
            
            print(f'o nome {nome} foi adicionado com sucesso!\n')
            
    elif pergunta == '2':
        
        with open('cadastro.txt', 'r') as arquivo:
            
            nomes = arquivo.read()
            
            print('---Nomes Cadastrados---')
            print(f'{nomes}')
        
    elif pergunta == '3':
        
        confirmacao = input('Vocẽ realmente deseja apagar os nomes? s/n\n').lower()
        
        if confirmacao == 's':
            
            with open('cadastro.txt', 'w') as arquivo:
                
                arquivo.write('')
                
                print('Nomes apagados com sucesso!\n')
                
        elif confirmacao == 'n':
            
            print('Vocẽ escolheu não apagar os nomes\n')
            
    else:
        print('Por favor, digite s ou n')