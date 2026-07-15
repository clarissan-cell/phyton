contador = 0 
somador_idade = 0

num = int(input('Digite o número de pessoas: '))
for i in range(1, num):
    idade = int(input(f'Digite a idade da {i}ª pessoa: '))
    somador_idade += idade
    contador += 1

media = somador_idade / contador

if media <= 25:
    print('Turma jovem.')
else:
    if media <= 60:
        print('Turma adulta.')
    else:
        print('Turma idosa.')
