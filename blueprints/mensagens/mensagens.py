from flask import Blueprint, render_template

mensagens_bp = Blueprint('mensagens', __name__, template_folder='templates', static_folder='static', static_url_path='/mensagens/static') # "'mensagens'" é o nome dessa blueprint; "template_folder='templates'" serve para localizar a pasta do arquivo; "static_folder='static'" serve para apontar para a pasta static; "static_url_path='/mensagens/static'" serve para mostrar como o arquivo estático será acessado, a rota deve ser construída a partir da raíz que nesse caso é "mensagens"

@mensagens_bp.route('/ola')
def ola():
    return render_template('ola.html')

@mensagens_bp.route('/oi')
def oi():
    return 'oi'