import json

# Dado de exemplo
pessoa = {
    "nome": "Lucas",
    "idade": 22,
    "cidade": "Curitiba"
}

# Escrevendo em JSON
with open("pessoa.json", "w", encoding="utf-8") as f:
    json.dump(pessoa, f, ensure_ascii=False, indent=4)

print("Arquivo pessoa.json criado com sucesso!")

# Lendo do JSON
with open("pessoa.json", "r", encoding="utf-8") as f:
    pessoa_lida = json.load(f)

print("Dados lidos do JSON:")
print(pessoa_lida)
