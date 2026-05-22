from flask import Flask
from routes import configurar_rotas
from database import criar_tabelas

app = Flask(__name__)

# Cria o banco e as tabelas automaticamente se não existirem
criar_tabelas()

configurar_rotas(app)

if __name__ == '__main__':
    app.run(debug=True)
