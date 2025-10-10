# Sistema de Cadastro e Verificação de Empréstimos

# 1. **Cadastrar e Armazenar usuários:**
#     Permite que o usuário insira seu nome, idade, renda mensal, e histórico de crédito

# 2. ** Verificação de Elegibilidade:**
#     Usa operadores relacionais e lógicos para verificar se o usuário é elegível para um empréstimo.
#     Condições para ser elegível idade maior de 18, renda maior que 1000 e histórico de crédito existente.

# 3. **Exibição do usuário**
#     Retorna todas as informações cadastradas de um único usuário.

# 4. **Exibição da base de Usuários:**
#     Exibe o número total de usuários e os nomes dos usuários.

# Nome = input("Insira seu nome: ")
# idade = int(input("Insira sua idade: "))
# renda = int(input("Insira sua renda mensal: "))
# credh = 0

# if idade >= 18 and renda >= 1000:
#     confirm = input(f"Olá {Nome}, idade {idade}, seu histórico atual de crédito é de {credh} empréstimos, vai querer pegar uma nova oferta? (s/n)")
#     if confirm == "s" or "sim":
#         credh + 1
#     else:
#         print("Tudo bem, até a próxima")
# else:
#     print("Você não está elegível para uma nova linha de crédito")

nomes_cadastrados = []
idades_cadastradas = []
rendas_cadastradas = []
credh_cadastrados = []

print("#### Sistema de Cadastro e verificação de Empréstimos ####")

while True:
    print("\n--- Cadastro de Novo Usuário ---")

    nome = input("Insira seu nome (ou 'fim' para sair): ")
    if nome.lower() == 'fim':
        break

    idade = int(input("Insira sua idade: "))
    renda = int(input("insira sua renda mensal: "))
    credh = 0

nomes_cadastrados += [nome]
idades_cadastradas += [idade]
rendas_cadastradas += [renda]
credh_cadastrados += [credh]

if idade >=18 and renda >=1000:
    print(f"Olá {nomes_cadastrados}, seu histórico atual atual de crédito é de {credh} empréstimos.")

    confirm = input("você é elegível! quer pegar uma nova oferta? (s/n)")
    if confirm == "s" or confirm == "sim":
        credh += 1
        print(f"Parabéns! Novo histórico de crédito: {credh} empréstimo(s).")
    else:
        print("Tudo bem, até a próxima")
else:
    print("Você não está elegível para uma nova linha de crédito")

print("\n--- Cadastro Finalizado ---\n")

print("\n*** 4. Exibição da Base de Usuários ***")
total_usuarios = len(nomes_cadastrados)
print(f"Total de usuários cadastrados: {total_usuarios}")

print("Nomes de todos os usuários cadastrados: ")
for nome in nomes_cadastrados:
    print(f"- {nome}")

if total_usuarios > 0:
    print("\n*** #. Exibição de um único usuário ***")

    nome_busca = input("Digite o nome do usuário que deseja ver as informações: ")

    encontrado = False
    for i in range(total_usuarios):
        if nomes_cadastrados[i].lower() == nome_busca.lower():
            print(f"\n-- Informações de {nomes_cadastrados[i]} --")
            print(f"Idade: {idades_cadastradas[i]}")
            print(f"Renda Mensal: {rendas_cadastradas[i]}")
            print(f"Histórico de Crédito: {credh_cadastrados[i]}")
            encontrado = True
            break
        if not encontrado:
            print(f"Usuário '{nome_busca}' não encontrado")