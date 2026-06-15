from flask import Flask, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculadora():
    resultado = None
    
    # Quando o usuário clica no botão do site, o Flask roda a sua lógica:
    if request.method == 'POST':
        # Em vez de input(), pegamos os dados que o usuário digitou na tela do site
        num1 = float(request.form.get('num1', 0))
        num2 = float(request.form.get('num2', 0))
        operacao = request.form.get('operacao')

        # A SUA LÓGICA EXATA:
        if operacao == "+":
            resultado = num1 + num2
        elif operacao == "-":
            resultado = num1 - num2
        elif operacao == "*":
            resultado = num1 * num2
        elif operacao == "/":
            if num2 != 0:
                resultado = num1 / num2
            else:
                resultado = "Erro: divisão por zero!"
        else:
            resultado = "Operação inválida!"

    # Esta parte abaixo cria a interface visual que vai aparecer no navegador
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Calculadora do Márcio</title>
    </head>
    <body>
        <h1>Calculadora do Márcio</h1>
        <form method="POST">
            <input type="number" step="any" name="num1" required placeholder="Primeiro número">
            
            <select name="operacao">
                <option value="+">+</option>
                <option value="-">-</option>
                <option value="*">*</option>
                <option value="/">/</option>
            </select>

            <input type="number" step="any" name="num2" required placeholder="Segundo número">
            <button type="submit">Calcular</button>
        </form>

        {f"<h2>Resultado: {resultado}</h2>" if resultado is not None else ""}
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)