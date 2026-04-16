import json

def ler():
    with open("dados_ex3.json", "r", encoding="utf-8") as f:
        dados = json.load(f)
        return dados

dados = ler()
for raca, peso in dados.items():
    if peso > 20:
        print(f"{raca} é grande")