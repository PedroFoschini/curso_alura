import os

restaurantes = [{'nome':'Pizza', 'categoria':'italiano', 'ativo' : False}, 
                {'nome':'Lasanha', 'categoria':'italiano', 'ativo': True},
                {'nome':'Sushi', 'categoria':'japones', 'ativo': False}]

def exibir_nome_programa():
    print('''
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░  
''')

def main():
    os.system('cls')
    exibir_nome_programa()    
    exibir_opcoes()
    escolher_opcoes()    

def voltar_menu():
    input('\nDigite qualquer tecla para voltar ao menu principal\n')
    main()

def trocar_tela(titulo):
    os.system('cls')
    linha = '*' * len(titulo)
    print(linha)
    print(f'{titulo}\n')
    print(linha)

def finalizar_app():
    trocar_tela('Finalizando app')

def opcao_invalida():
    trocar_tela('Opção inválida!')
    voltar_menu()

def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Ativar restaurante')
    print('4. Sair\n')

def cadastrar_novo_restaurante():
    ''' Essa função é responsável por cadastrar um novo restaurante
    
        Inputs:
        - Nome do restaurante (string)
        - Categoria (string)

        Outputs:
        - Adiciona um novo restaurante na lista [restaurantes]
    '''
    trocar_tela('Cadastro de novos restaurantes')
    nome_do_restaurente = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input('Digite a categoria do restaurante que deseja cadastrar: ')
    dados_do_restaurante = {'nome': nome_do_restaurente,
                            'categoria': categoria,
                            'ativo': False}
    restaurantes.append(dados_do_restaurante)
    print(f'O restaurante {nome_do_restaurente} foi cadastrado com sucesso!\n')
    voltar_menu()

def listar_restaurantes():
    trocar_tela('Listando restaurantes')

    print(f'  {'Nome do Restaurante'.ljust(20)} | {'Categoria'.ljust(20)} | {'Status'}\n') 
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria_restaurante = restaurante['categoria']
        ativo_restaurante = restaurante['ativo']
         
        print(f'- {nome_restaurante.ljust(20)} | {categoria_restaurante.ljust(20)} | {'ativado' if ativo_restaurante == True else 'inativado'}\n')  

    voltar_menu()  

def ativar_restaurante():
    trocar_tela('Ativar restaurante')

    nome = input('\nDigite o nome do restaurante que deseja alterar o status\n')
    encontrou = False
    
    for restaurante in restaurantes:
        if nome == restaurante['nome']:
            restaurante['ativo'] = not restaurante['ativo']
            encontrou = True
            print(f'O status do restaurante {restaurante["nome"]} agora é {'ativado' if restaurante["ativo"] == True else 'inativado'} ')
            break

    if encontrou == False:
        print('Restaurante não encontrado.')

    voltar_menu()

def escolher_opcoes():
    try:    
        opcao_escolhida = int(input('Escolha uma opção: '))

        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            ativar_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()


if __name__ == '__main__':
    main()