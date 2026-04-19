# Codigo não otimizado

nome = str(input('Qual seu nome?'))
nota = float(input('Qual foi sua nota final na prova?'))
if nota >= 9:
    print(f'Excelente {nome}!')
elif nota >= 7 and nota < 9:
    print(f'Muito bem {nome}!')
elif nota >= 5 and nota < 7:
    print(f'Você passou {nome}, mas pode melhorar!')
else:
    print(f'Reprovado! Estude mais {nome}!')

# Codigo otimizado

nome = input('Qual seu nome? ')
nota = float(input('Qual foi sua nota final na prova? '))

if nota >= 9:
    print(f'Excelente, {nome}!')
elif nota >= 7:
    print(f'Muito bem, {nome}!')
elif nota >= 5:
    print(f'Você passou, {nome}, mas pode melhorar!')
else:
    print(f'Reprovado! Estude mais, {nome}!')
