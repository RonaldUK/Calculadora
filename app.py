from flask import Flask, render_template, request
from calculadora import sumar, restar, multiplicar, dividir

# Configuramos template_folder='.' para buscar index.html en la misma carpeta
app = Flask(__name__, template_folder='.')

@app.route('/', methods=['GET', 'POST'])
def index():
    resultado = None
    error = None

    if request.method == 'POST':
        try:
            # Obtenemos los datos del formulario HTML
            num1 = float(request.form['num1'])
            num2 = float(request.form['num2'])
            operacion = request.form['operacion']

            if operacion == 'sumar':
                resultado = sumar(num1, num2)
            elif operacion == 'restar':
                resultado = restar(num1, num2)
            elif operacion == 'multiplicar':
                resultado = multiplicar(num1, num2)
            elif operacion == 'dividir':
                try:
                    resultado = dividir(num1, num2)
                except ValueError as e:
                    error = str(e)
        except ValueError:
            error = "Entrada inválida. Por favor ingresa números."

    return render_template('index.html', resultado=resultado, error=error)

if __name__ == '__main__':
    app.run(debug=True)