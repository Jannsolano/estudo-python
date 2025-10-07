# Condição precisa Comparar 2 coisas -> Operadores Relacionais

# 10 == 10 true
# 10 != 10 false
# 10 > 10 false
# 10 < 10 false
# 10 >= 10 true
# 10 <= 10 true

# OBS Tipagem dinamica FORTE - Tem que ter o mesmo tipo de dado.

# tirar a CNH
# INPUT - idade
# Processar - idade >= 18 - Pode ter CNH // idade < 18 - nao pode ter CNH.
# Retorno - Pode ter CNH // Nao pode ter CNH

## Casting - é transformar o tipo da variável.

idade = int(input("Digite a sua idade: "))

if idade >= 18:
    print("Pode ter CNH")
else:
    print("Não pode ter CNH")