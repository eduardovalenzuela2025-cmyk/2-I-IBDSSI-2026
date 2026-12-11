from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def inicio():
    nombre = '¡No Estas Solo! Apoyo Entre Compañeros'
    return render_template('index.html', nombre=nombre)

@app.route('/acuerdos')
def acuerdos():
    return render_template('acuerdos.html')

@app.route('/situaciones')
def situaciones():
    return render_template('situaciones.html')

@app.route('/compromiso')
def compromisos():
    return render_template('compromiso.html')

@app.route('/recursos')
def recursos():
    return render_template('recursos.html')


if __name__ == '__main__':
    app.run(debug=True)