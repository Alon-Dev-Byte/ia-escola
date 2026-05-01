from flask import Flask, render_template, request
import json

app = Flask(__name__)

with open("dados.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

def perguntar(pergunta):
    pergunta = pergunta.lower()

    for chave in dados:
        if chave in pergunta:
            return dados[chave]

    return "Hmm 🤔 ainda não sei isso!"

@app.route("/", methods=["GET", "POST"])
def home():
    resposta = ""

    if request.method == "POST":
        pergunta = request.form["pergunta"]
        resposta = perguntar(pergunta)

    return render_template("index.html", resposta=resposta)

app.run(debug=True)