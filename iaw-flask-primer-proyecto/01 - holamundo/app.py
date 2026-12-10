from flask import Flask # importamos la clase Flask 
from flask import render_template # para poder cargar y renderizar los archivos html
from flask_bootstrap import Bootstrap5 # para poder utilizar bootstrap, después de instalar bootstrap-flask


app = Flask(__name__) # creamos la instancia u objeto de la clase Flask
bootstrap = Bootstrap5(app) # después de importar bootstrap5

# creamos las rutas a nuestros ficheros
@app.route('/home')
@app.route('/')

# creamos una función que llame a los contenidos de mi aplicación
def home():
    # return 'Hola, mundo'
    # return '<html><head></head><body><h1>Holi holi</h1></body></html>'
    return render_template('index.html')

# añadimos una página parametrizada
@app.route('/user/<username>')
def user(username):
    return render_template('user.html', username=username)




# llamamos a la función run para ejecutar la aplicación
if __name__ == '__main__':
    app.run(debug=True)

