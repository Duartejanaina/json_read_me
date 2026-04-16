import json

def ler():
    with open("dados_ex2.json", "r", encoding="utf-8") as f:
        dados = json.load(f)
        return dados


dados = ler()
for nome, info in dados.items():
    print(nome)
    for chave, valor in info.items():
        print(f"  {chave}: {valor}")