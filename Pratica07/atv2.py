import csv

dados = [
    {"Nome": "Ana", "Idade": 25, "Cidade": "São Paulo"},
    {"Nome": "Bruno", "Idade": 30, "Cidade": "Rio de Janeiro"},
    {"Nome": "Carla", "Idade": 28, "Cidade": "Belo Horizonte"}
]

with open("pessoas.csv", "w", newline="", encoding="utf-8") as f:
    escritor = csv.DictWriter(f, fieldnames=["Nome", "Idade", "Cidade"])
    escritor.writeheader()
    escritor.writerows(dados)

print("Arquivo pessoas.csv criado com sucesso!")
