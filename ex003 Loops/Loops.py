## FOR - Laço contado - Eu sei com certeza a quantidade de vezes que
## o código será executado.

## FOR em python - Sempre estará iterando sobre uma lista / dicionário / string

lista1 = ["banana","maçã", "uva", "laranja", "abacate"]

# print(lista1[0])
# print(lista1[1])
# print(lista1[2])
# print(lista1[3])
# print(lista1[4])

# for i in lista1:
#     if i == "uva":
#         continue
#     print(i)

# for i in lista1:
#     if i == "laranja":
#         break
#     print(i)

#Range function

# lista_range = list(range(11))
# print(lista_range)

# for i in range(1, 11, 2):
#     print(i)

## WHILE - Laço condicional - Eu não sei quantas vezes irá repetir.

# Não fazer isso:
# i = 0
# while i <= 10:
#     print(i)
#     i+=1

soma = 0
resposta = "S"

while resposta == "S" or resposta == "s":
    numero = int(input("Qual numero inteiro você quer somar: "))  # escreve e lê a entrada como número inteiro
    soma += numero                                                # pega a soma = soma + numero e abrevia
    resposta = input("Deseja somar outro número? (S/N)")
print(f"A soma dos números é de {soma}")