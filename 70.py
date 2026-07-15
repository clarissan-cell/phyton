login_correto='kezia'
senha_correta= 123

tentativas = 0



while tentativas < 3:
    login = input('Informe o login: ')
    senha = int(input('Informe a senha: '))

    if login == login_correto and senha == senha_correta:
       print('login realizado!')
       break
    else:     
        print('login ou senha incorretos.')
        tentativas += 1
  
if tentativas == 3:
    print('bloqueado!')