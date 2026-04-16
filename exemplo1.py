import json

def ler():
    with open("dados_ex1.json", "r", encoding="utf-8") as f:
        dados = json.load(f)
        return dados


dados = ler()
for chave, valor in dados.items():
    print(chave, "e", valor)