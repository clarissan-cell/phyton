aprovados=0
reprovados=0
recuperacao=0


for i in range (1,31):
    nota1=float(input(f'qual a nota do aluno {i} ? '))
    nota2=float(input(f'qual a nota do aluno {i} ? '))

    media = (nota1+nota2)/2

    if media >= 7:
      aprovados += 1
    elif media < 7 and media >= 4 :
      recuperacao += 1
    else:
      reprovados += 1

print(f'{aprovados} aprovados, {recuperacao} recuperação,{reprovados} reprovados')
