import os
import threading
import webview

from flask import Flask, request, send_from_directory
from werkzeug.serving import make_server

app = Flask(__name__)

# LOCALIZAÇÃO DOS ARQUIVOS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_DIR = os.path.join(BASE_DIR, "interface")


# PÁGINA PRINCIPAL

@app.route("/")
def inicio():
    return send_from_directory(HTML_DIR, "index.html")


# ARQUIVO CSS

@app.route("/style.css")
def estilo():
    return send_from_directory(HTML_DIR, "style.css")


# LOGIN

@app.route("/login", methods=["POST"])
def login():

    usuario = request.form.get("usuario")
    senha = request.form.get("senha")

    if usuario == "admin" and senha == "1234":
        return """
        <h1>ACESSO AUTORIZADO</h1>
        <p>Bem-vindo à Umbrella Corporation.</p>
        """

    return """
    <h1>ACESSO NEGADO</h1>
    <a href="/">Voltar</a>
    """


# INICIALIZAÇÃO

if __name__ == "__main__":

    servidor = make_server("127.0.0.1", 5000, app)

    thread = threading.Thread(
        target=servidor.serve_forever,
        daemon=True
    )

    thread.start()

    print("Servidor iniciado!")
    print("Endereço: http://127.0.0.1:5000")

    webview.create_window(
        "Umbrella Corporation",
        "http://127.0.0.1:5000",
        width=1000,
        height=700,
        resizable=True
    )

    webview.start()

    servidor.shutdown()