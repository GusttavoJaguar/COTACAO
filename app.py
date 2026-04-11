import requests
import pandas as pd
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup
from flask import Flask, render_template
import os

app = Flask(__name__)

# 🔧 Garantir pasta static
if not os.path.exists("static"):
    os.makedirs("static")

# 🔧 Limpar valores numéricos
def limpar_valor(valor):
    try:
        return float(valor.replace(".", "").replace(",", ".").replace("%", ""))
    except:
        return 0.0

# 🌐 SCRAPING (VERSÃO MAIS ESTÁVEL)
def coletar_cotacoes():
    url = "https://br.investing.com/currencies/"
    
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise Exception("Erro ao acessar o site")

    soup = BeautifulSoup(response.text, "html.parser")

    tabela = soup.find("table")

    if not tabela:
        raise Exception("Tabela não encontrada (site pode ter mudado)")

    linhas = tabela.find_all("tr")

    dados = []

    for linha in linhas:
        colunas = linha.find_all("td")

        if len(colunas) >= 7:
            valores = [c.text.strip() for c in colunas]

            dados.append({
                "Nome": valores[1],
                "Último": valores[2],
                "Máxima": valores[3],
                "Mínima": valores[4],
                "Variação": valores[5],
                "Var%": valores[6],
                "Hora": valores[7] if len(valores) > 7 else ""
            })

    df = pd.DataFrame(dados)

    # Salvar CSV
    df.to_csv("cotacoes.csv", index=False, encoding="utf-8-sig")

    return df

# 📊 GERAR GRÁFICO INTELIGENTE
def gerar_grafico(df):
    if df.empty:
        return

    # Converter variação %
    df["Var%"] = df["Var%"].astype(str).str.replace('%', '')
    df["Var%"] = df["Var%"].apply(limpar_valor)

    # Ordenar (padrão mercado: maiores movimentos)
    df = df.sort_values(by="Var%", ascending=False).head(10)

    nomes = df["Nome"]
    variacoes = df["Var%"]

    plt.figure(figsize=(12, 6))

    # 🔥 Cores inteligentes (mercado)
    cores = ['green' if x > 0 else 'red' for x in variacoes]

    plt.bar(nomes, variacoes, color=cores)

    plt.title("Top 10 Variações do Mercado (%)", fontsize=16)
    plt.xlabel("Ativos")
    plt.ylabel("Variação (%)")

    plt.axhline(0, linestyle="--")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("static/grafico.png")
    plt.close()

# 🌐 ROTA WEB
@app.route('/')
def index():
    try:
        df = coletar_cotacoes()
        gerar_grafico(df)

        tabela_html = df.to_html(
            index=False,
            classes="table table-dark table-striped"
        )

        return render_template(
            "index.html",
            tabela_html=tabela_html
        )

    except Exception as e:
        return f"<h2>Erro: {str(e)}</h2>"

# ▶️ START
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)