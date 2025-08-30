import csv

with open("pessoas.csv", "r", encoding="utf-8") as f:
    leitor = csv.DictReader(f)
    for linha in leitor:
        print(f"Nome: {linha['Nome']}, Idade: {linha['Idade']}, Cidade: {linha['Cidade']}")
