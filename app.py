from flask import Flask, render_template, request
from erlang import calculer_N, calculer_A

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        mode = request.form.get("mode")
        val1 = float(request.form.get("val1"))
        pr = float(request.form.get("pr"))

        if mode == "N":
            # Calculer N
            result = f"Nombre minimum de canaux N = {calculer_N(val1, pr)}"
        else:
            # Calculer A
            result = f"Trafic maximal A ≈ {calculer_A(int(val1), pr)} Erlangs"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
