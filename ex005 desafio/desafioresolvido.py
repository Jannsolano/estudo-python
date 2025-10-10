# Sistema de Cadastro e Verificação de Empréstimos

# 1. **Cadastrar e Armazenar usuários:**
#     Permite que o usuário insira seu nome, idade, renda mensal, e histórico de crédito

def cadastrar_usuario(usuarios):
    nome = input("Insira seu nome: ")
    idade = int(input("Insira sua idade: "))
    renda = float(input("qual a sua renda mensal? "))
    hist = input("você tem um bom histórico de crédito? (sim/nao)")

    usuarios[nome] = {
        "idade" : idade,
        "renda" : renda,
        "hist" : hist
    }

    print(f"\n Usuário {nome} cadastrado com sucesso!")

# 2. ** Verificação de Elegibilidade:**
#     Usa operadores relacionais e lógicos para verificar se o usuário é elegível para um empréstimo.
#     Condições para ser elegível idade maior de 18, renda maior que 1000 e histórico de crédito existente.

def elegibilidade(usuarios):
    nome = input("Digite o nome para a consulta: ")
    
    if nome in usuarios:
        usuario_info = usuarios[nome]
        if usuario_info["idade"] >=18 and usuario_info["renda"] >= 1000 and usuario_info["hist"] == "sim":
            print(f"\n {nome} é elegível para o empréstimo. ")
        else:
            print(f"\n {nome} não é elegível para o empréstimo. ")
    else:
        print("\n Usuário não cadastrado")

# 3. **Exibição do usuário**
#     Retorna todas as informações cadastradas de um único usuário.

def exibir_usuario(usuarios):
    nome = input("Digite o nome do usuário: ")

    if nome in usuarios:
        usuario_info = usuarios[nome]
        print(f"Idade: {usuario_info["idade"]}")
        print(f"Renda mensal: {usuario_info["renda"]}")
        print(f"Histórico de crédito: {usuario_info["hist"]}")

# 4. **Exibição da base de Usuários:**
#     Exibe o número total de usuários e os nomes dos usuários.

def exibir_usuarios(usuarios):

    print(f"\n número total de usuários cadastrados: {len(usuarios)}")

    for nome in usuarios.keys():
        print(f"- {nome}")

def main():
    usuarios = {}

    while True:
        print("\n Sistema de Cadastro e Verificação de Empréstimos")
        print("\n 1. Cadastrar usuário")
        print("\n 2. Verificar Elegibilidade")
        print("\n 3. Exibir dados do Usuário")
        print("\n 4. Exibir total de Usuários")
        print("\n 5. Sair do sistema")

        opcao = int(input("Escolha sua opção:"))
        
        if opcao == 1:
            cadastrar_usuario(usuarios)
        elif opcao == 2: 
            elegibilidade(usuarios)
        elif opcao == 3:
            exibir_usuario(usuarios)
        elif opcao == 4:
            exibir_usuarios(usuarios)
        elif opcao == 5:
            print("Saindo do sistema")
            break
        else:
            print("Opção inválida, tente novamente")

main ()