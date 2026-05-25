'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
# ============================================
# VALIDADOR DE SENHAS
# ============================================
# Objetivo:
# Cadastrar 5 funcionários.
# Para cada funcionário:
# - pedir uma senha;
# - pedir a confirmação da senha;
# - validar se:
#     1) as senhas são iguais;
#     2) possuem no mínimo 6 caracteres.
#
# O programa utilizará:
# - FOR -> para repetir o cadastro dos funcionários;
# - WHILE -> para validar as senhas.
# ============================================

# Laço FOR para cadastrar 5 funcionários
for funcionario in range(1, 6):

    print(f"\nCadastro do funcionário {funcionario}")

    # Variável usada para controlar a validação
    senha_valida = False

    # Laço WHILE para validar a senha
    while senha_valida == False:

        # Solicita a senha
        senha = input("Digite a senha: ")

        # Solicita a confirmação da senha
        confirmacao = input("Confirme a senha: ")

        # Verifica se a senha possui pelo menos 6 caracteres
        if len(senha) < 6:
            print("Erro: a senha deve possuir no mínimo 6 caracteres.")

        # Verifica se as senhas são diferentes
        elif senha != confirmacao:
            print("Erro: as senhas não coincidem.")

        # Caso esteja tudo correto
        else:
            print("Senha cadastrada com sucesso!")
            senha_valida = True

# Mensagem final
print("\nTodos os funcionários foram cadastrados.")