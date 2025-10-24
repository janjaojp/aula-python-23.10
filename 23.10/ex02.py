aluno={}
aluno["nome"]=input("digite o nome do aluno: ")
aluno["idade"]=int(input("digite a idade do aluno: "))
aluno["nota"]=float(input("digite a nota do aluno: "))
print("\nInformações do aluno:")
for label, textbox in aluno.items():
    print(f"{label}: {textbox}")
