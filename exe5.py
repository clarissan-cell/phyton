listaA = []
listaG = []

for i in range (2):
    n1 = float(input('digite a nota: '))
    n2 = float(input('digite a nota: '))
    n3 = float(input('digite a nota: '))
    n4 = float(input('digite a nota: '))
    

    media = (n1+n2+n2+n4)/4
    listaG.append(media)
    print(listaG)

    if media >= 7:
        listaA.append(media)
        
print(listaA)      
print(f"O total de médias iguais ou maiores que 7 é de {len(listaA)}")
