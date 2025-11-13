from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    expression = data.get("expression", "")
    try:
        # Replace symbols for Python compatibility
        expression = expression.replace("×", "*").replace("÷", "/")
        result = eval(expression)
        return jsonify({"result": result})
    except ZeroDivisionError:
        return jsonify({"result": "Error: Division by zero"})
    except Exception:
        return jsonify({"result": "Error"})

if __name__ == "__main__":
    app.run(debug=True)
