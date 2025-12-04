import requests
import json
from bs4 import BeautifulSoup

dados = []

url = "https://www.api-futebol.com.br/campeonato/campeonato-brasileiro/2025"

html = requests.get(url).text
soup = BeautifulSoup(html, "html.parser")

tabela = soup.find("table", {"class": "table table-bordered table-striped mb-4"})

if not tabela:
    print("Tabela não encontrada")
    exit()

linhas = tabela.find_all("tr")


for linha in linhas[1:]:
    colunas = linha.find_all("td")
    pos = colunas[0].text.strip()
    time = colunas[1].text.strip()
    pts = colunas[2].text.strip()
    jogos = colunas[3].text.strip()
    vitorias = colunas[4].text.strip()
    empates = colunas[5].text.strip()
    derrotas = colunas[6].text.strip()
    golsfeitos = colunas[7].text.strip() 
    golslevados = colunas[8].text.strip()
    saldogols = colunas[9].text.strip()
    aproveitamento = colunas[10].text.strip()

    print(pos, time, pts, jogos, vitorias, empates, derrotas, golsfeitos, golslevados, saldogols, aproveitamento)

    dados.append({
        "pos": pos,
        "time": time,
        "pts": pts,
        "jogos": jogos,
        "vitorias": vitorias,
        "empates": empates,
        "derrotas": derrotas,
        "gols feitos": golsfeitos,
        "gols levados": golslevados,
        "saldo de gols": saldogols,
        "aproveitamento": aproveitamento,
    })


with open("tabela.json", "w") as f:
    json.dump(dados, f, indent=4)
