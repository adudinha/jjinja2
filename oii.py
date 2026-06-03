from flask import Flask, render_template

app = Flask(__name__)

livros_da_biblioteca = [
    {
        "isbn": "978-8535914849",
        "titulo": "O Senhor dos Anéis",
        "autor": "J.R.R. Tolkien",
        "genero": "Fantasia",
        "ano_publicacao": 1954
    },
    {
        "isbn": "978-8576082675",
        "titulo": "Código Limpo",
        "autor": "Robert C. Martin",
        "genero": "Tecnologia",
        "ano_publicacao": 2009
    },
    {
        "isbn": "978-8535911121",
        "titulo": "1984",
        "autor": "George Orwell",
        "genero": "Ficção",
        "ano_publicacao": 1949
    }
]

@app.route('/')
def index():

    return render_template('index.html', livros=livros_da_biblioteca)

if __name__ == '__main__':
    app.run(debug=True)