
def incluir_aluno():
    # Cria um dicionário para armazenar os dados do aluno
    aluno = {}

#Solicitar informações do aluno
    aluno['nome'] = input("Digite o nome do aluno: ")
    aluno['idade'] = int(input("Digite a idade do aluno: "))
    aluno['matricula'] = input("Digite o número da matrícula: ")
    aluno['curso'] = input("Digite o curso do aluno: ")

#chamada de função para incluir o aluno
    aluno_incluido = incluir_aluno()

    