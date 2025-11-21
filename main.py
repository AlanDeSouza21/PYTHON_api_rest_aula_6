from flask import Flask
from blueprints.mensagens.mensagens import mensagens_bp # nessa importação blueprints (é a primeira pasta), mensagens (é a pasta dentro da pasta blueprints), mensagens (é o arquivo mensagens.py dentro da pasta mensagens)
from blueprints.calculadora.calculadora import calculadora_bp

app = Flask(__name__)
app.register_blueprint(mensagens_bp, url_prefix='/mensagens') # está registrando a variavel "mensagens_bp" responsável por representar a rota em questão 
app.register_blueprint(calculadora_bp, url_prefix='/calculadora')
@app.route('/')
def index():
    return 'Olá!'

if __name__ == '__main__':
    app.run(debug=True)