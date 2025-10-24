turma={
    "ana":[8.0,9.0,7.5],
    "bruno":[6.5,7.0,2.0],
    "carlos":[9.0,9.5,8.5]
    }
for nome, notas in turma.items():
    media=sum(notas)/len(notas)
    print(f"{nome}-Media: {media:.2f}")

for nome, notas in turma.items():
    media=sum(notas)/len(notas)
    situacao="aprovado" if media>=7 else "reprovado"
    print(f"{nome}: {situacao}")
