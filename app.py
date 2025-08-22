from flask import Flask, render_template


app = Flask(__name__)


@app.route('/')
def entrada():
    return render_template('entrada.html', titulo="Página Inicial")

@app.route('/doende_horrendo')
def sobre():
    return render_template('doendehorrendo.html')


if __name__ == "__main__":
    app.run(debug=True)
