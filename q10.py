NOTA_DE_CORTE = 5.0
alguem_reprovou = False

# Laço para processar 5 notas
for i in range(5):
    nota= float(input("digite a nota"))
    if nota <5.0:
        alguem_reprovou=True
        print("A turma possui pelo menos um aluno reprovado")
    else:
        print("parabéns! todos os alunos foram aprovados")