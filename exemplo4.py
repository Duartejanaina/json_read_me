import json

def ler():
    with open("dados_ex3.json", "r", encoding="utf-8") as f:
        dados = json.load(f)
        return dados



dados = ler()

# transforma as chaves em lista (IMPORTANTE)
racas = list(dados.keys())

for i, raca in enumerate(racas, start=1):
    print(f"{i} - {raca}")

opcao = int(input("Escolha uma raça: "))


raca_escolhida = racas[opcao - 1]

print("Você escolheu:", raca_escolhida)
print("Peso:", dados[raca_escolhida])