from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Catálogos de jogos"

@app.route('/jogos') #CamelCase Goty_roubado 
def jogos():
    return "Lista de jogos"

@app.route('/lançamentos')
def lancamentos():
    return "Lista de lançamentos"

@app.route('/promocoes')
def promocoes():
    return "Lista de promoções"

@app.route('/contato')
def contato():
    return "Formulário de contato"
@app.route('/sobre')
def sobre():
    return "Informações sobre a empresa"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)





