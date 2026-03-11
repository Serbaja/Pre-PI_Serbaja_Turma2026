# Seguindo o algoritmo:
#   - Armazenar a nota da primeira unidade
#   - Armazenar a nota da segunda unidade
#   - Armazenar a nota da terceira unidade
#   - Somar todas as notas e dividir por 3
#   - Expor o resultado na tela

# Armazenando as notas em uma variável nota_x

nota_1 = float(input("Qual a primeira nota do aluno? "))
nota_2 = float(input("Qual a segunda nota do aluno? "))
nota_3 = float(input("Qual a terceira nota do aluno? "))

# Somando as notas e dividindo por três em uma variável média

media = (nota_1 + nota_2 + nota_3)/3

# Expondo o resultado na tela

print('A média final do aluno é ' + str(media))

# Desafio: Limitar a média para apenas 2 (duas) casas decimais