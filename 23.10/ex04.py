turma={}
while True:
    nome=input("digite o nome do aluno (ou digite sair para encerrar o cadastro):").strip().title()
    if nome.lower()=="sair":
        break
    nota=float(input(f"Digite a nota do aluno {nome}: "))
    turma[nome]=nota
print("\nDados dos alunos")
for nome,nota in turma.items():
    print(f"{nome}: {nota:.1f}")
print("\nSituação do aluno")
for nome,nota in turma.items():
    if nota>=7:
        print(f"{nome} está aprovado")
    elif nota>=5:
        print(f"{nome} está em recuperação")
    else:
        print(f"{nome} esta reprovado")
               
