import os

from flask import Flask, render_template, send_file


app = Flask(__name__, static_folder='src/static', template_folder='src/templates')

# Página inicial
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/favicon.ico')
def favicon():
    return send_file('src/static/icons/favicon.ico', mimetype='image/vnd.microsoft.icon')


# Rota genérica para a calculadora
@app.route('/imc/<peso>/<altura>')
def imc(peso, altura):

    try:
        peso = float(peso)
        altura = float(altura)
    except:
        return render_template('error.html',
                               error_message="Valores inválidos.",
                               status_code=400), 400

    if altura <= 0:
        resultado = "Erro: altura inválida"
        classificacao = "-"
    else:
        valor_imc = peso / (altura ** 2)

        if valor_imc < 18.5:
            classificacao = "Abaixo do peso"
        elif valor_imc < 24.9:
            classificacao = "Peso normal"
        elif valor_imc < 29.9:
            classificacao = "Sobrepeso"
        else:
            classificacao = "Obesidade"

        resultado = round(valor_imc, 2)

    return render_template(
        'math.html',
        name="IMC",
        operation_text=f"{peso} kg / {altura} m²",
        result=f"{resultado} ({classificacao})"
    )


if __name__ == '__main__':
    # Define a porta a partir da variável de ambiente PORT, ou usa 5000 como padrão
    # A porta 80 geralmente requer privilégios de administrador, então 5000 é mais comum para desenvolvimento.
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)