## Aninhamento de condicional

# Lógica de Preposição / Lógica Booliana

# O que é uma preposição?
# Uma afirmação não ambígua e que tem valor definitivo de Verdadeiro ou Falso

# P = O céu é Azul. == True == 1
# P = O céu não é Azul. == False == 0

### Exemplo de Aninhamento. ### 
# IBGE - Pesquisa com público alvo que possua CNH ativa e nascidos entre 1980 e 2000.

# inputs:
# ano_de_nascimento, cnh_ativa
# processamento:
# se cnh ativa -> checar o intervalo do ano de nascimento
# se não ativa -> Agradecer a participação.

# output:
# se estiver dentro do intervalo -> pedir para preencher o form.
# se não estiver dentro do intervalo -> Agradecer a participação.

# cnh_ativa = input("Você possui CNH ativa? Digite s para SIM e n para Não: ")

# if cnh_ativa == "s":
#     ano_de_nascimento = int(input("Digite seu ano de nascimento: "))
#     if ano_de_nascimento <= 2000:
#         if ano_de_nascimento >=1980:
#             print("preencha o form")
#         else:
#             print("menor que o intervalo, Agradecemos a participação")
#     else:
#         print("maior que o intervalo, Agradecemos a participação")
# else:
#     print("Agradecemos a participação")

#manupulação de preposições composta E and / OU or

cnh_ativa = input("Você possui CNH ativa? Digite s para SIM e n para Não: ")
ano_de_nascimento = int(input("Digite seu ano de nascimento: "))

if cnh_ativa == "s" or "sim" and ano_de_nascimento <=2000 and ano_de_nascimento >=1980:
    print("preencha o form")
else:
    print("Agradecemos a participação")