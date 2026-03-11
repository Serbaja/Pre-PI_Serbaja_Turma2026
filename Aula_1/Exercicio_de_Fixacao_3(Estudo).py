# Fazer um programa com uma função que escreva “Oi seu_nome. Bem vindo a turma de seu_curso”,
# onde seu_nome é recebido por input e seu_curso é o argumento da função.
# Utilize a função algumas vezes para mostrar o seu funcionamento.
# As respostas devem aparecer no seguinte formato:
#   - Oi Cleiton. Bem vindo(a) a turma de Pré PI.
#   - Oi Marcela. Bem vindo(a) a turma de Pré PI.
#   - Oi XXXXX. Bem vindo(a) a turma de YYYYY.

# Vamos mostrar duas soluções:
#   - Usando argumentos e as variáveis fora da função;
#   - Sem usar argumentos, com as variáveis dentro da função;


# USANDO ARGUMENTOS

# Definindo as variaveis necessárias:

nome_global = input('Olá, qual seu nome? ')
curso_global = input('Qual o seu curso? ')

# definindo a função
def Exercicio_Global(nome, curso):
    print('Oi ' + nome + '. Bem vindo(a) a turma de ' + curso + '.')

# Chamando a função
Exercicio_Global(nome_global, curso_global)


# USANDO VARIAVEIS DENTRO DA FUNÇÃO

def Exercicio_Local():
    nome_local = input('Olá, qual seu nome? ')
    curso_local = input('Qual o seu curso? ')

Exercicio_Local()