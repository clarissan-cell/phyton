#40 notas e media
list = [] 
notas = 0
for i in range(4):
    n = float(input("digite a nota:" ))
    list.append(n)
    notas += n

media = notas/5
print(f'as notas foram {list}')
print(f'a média foi {media}')
