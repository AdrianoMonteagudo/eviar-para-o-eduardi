from flask import Flask, render_template, jsonify


app = Flask(__name__)


@app.route('/')
def mostrar_peixe():
    peixe = [
        {'nome': 'html1', 'ID':1}
        
    ]
    return render_template('entrada.html', lista_html=peixe)

@app.route('/doende_horrendo')
def sobre():
    return render_template('doendehorrendo.html')

if __name__ == "__main__":
    app.run(debug=True)       
        
        






