from flask import Flask, render_template, request, redirect, jsonify

app = Flask(__name__)

# Lista que armazena produtos
produtos = []

@app.route("/")
def index():
    return render_template("index.html", produtos=produtos)

@app.route("/add", methods=["POST"])
def add():
    nome = request.form.get("nome")
    preco = request.form.get("preco")
    if nome and preco:
        produtos.append({"nome": nome, "preco": float(preco)})
    return redirect("/")

@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    if 0 <= id < len(produtos):
        produtos.pop(id)
    return jsonify({"success": True})

@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    data = request.get_json()
    if 0 <= id < len(produtos):
        produtos[id]["nome"] = data.get("nome", produtos[id]["nome"])
        produtos[id]["preco"] = float(data.get("preco", produtos[id]["preco"]))
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True)

