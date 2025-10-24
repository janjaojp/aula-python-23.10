pessoas={}
while True:
    nome=input("Digite o nome da pessoa(ou digite sair para encerrar o processo): ").strip().title()
    if nome.lower()=="sair":
        break
    idade=int(input(f"Digite a idade de {nome}: "))
    pessoas[nome]=idade
print("\nIdade da pessoa")
for nome,idade in pessoas.items():
    print(f"{nome}: {idade}")
print("\nSituação da Pessoa")
for nome,idade in pessoas.items():
    if idade>=18:
        print(f"{nome} é Maior de Idade")
    elif idade>0:
        print(f"{nome} é menor de Idade")
    else:
        print(f"Digite uma idade válida para {nome}")
