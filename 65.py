mais_antigo_id = None
mais_antigo_meses = None
mais_recente_id = None
mais_recente_meses = None

print('Para finalizar o programa, digite ID = 0 e meses de trabalho = 0')

while True:
    id_empregado = input('Digite o ID do empregado: ')
    if id_empregado.isdigit():
        id_empregado = int(id_empregado)
    else:
        print('ID inválido. Digite um número inteiro.')
        continue

    meses_trabalho = input('Digite a quantos meses esse empregado trabalha: ')
    if meses_trabalho.isdigit():
        meses_trabalho = int(meses_trabalho)
    else:
        print('Meses inválidos. Digite um número inteiro.')
        continue

    if id_empregado == 0 and meses_trabalho == 0:
        break

    if id_empregado < 0 or meses_trabalho < 0:
        print('Valores devem ser positivos.')
        continue

    if mais_antigo_id is None:
        mais_antigo_id = id_empregado
        mais_antigo_meses = meses_trabalho
        mais_recente_id = id_empregado
        mais_recente_meses = meses_trabalho
    else:
        if meses_trabalho == mais_antigo_meses or meses_trabalho == mais_recente_meses:
            print('Erro: Já existe empregado com essa quantidade de meses.')
            continue

        if id_empregado == mais_antigo_id or id_empregado == mais_recente_id:
            print('Erro: Já existe empregado com esse ID.')
            continue

        if meses_trabalho > mais_antigo_meses:
            mais_antigo_meses = meses_trabalho
            mais_antigo_id = id_empregado
        elif meses_trabalho < mais_recente_meses:
            mais_recente_meses = meses_trabalho
            mais_recente_id = id_empregado

print()
if mais_antigo_id is not None:
    print('Empregado mais antigo:', mais_antigo_id, 'com', mais_antigo_meses, 'meses')
    print('Empregado mais recente:', mais_recente_id, 'com', mais_recente_meses, 'meses')
else:
    print('Nenhum funcionário registrado.')

