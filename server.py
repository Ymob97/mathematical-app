from flask import Flask, render_template, request, jsonify
from Maths.mathematics import summation, subtraction, multiplication

app = Flask(__name__)

def format_result(result: float) -> str:
    if result.is_integer():
        return str(int(result))
    return str(result)

def get_two_numbers():
    try:
        num1 = float(request.args.get("num1", ""))
        num2 = float(request.args.get("num2", ""))
        return num1, num2
    except ValueError:
        return None

@app.route("/")
def render_index_page():
    return render_template("index.html")

@app.route("/sum")
def add_route():
    nums = get_two_numbers()
    if nums is None:
        return jsonify(error="num1 et num2 doivent être numériques"), 400
    num1, num2 = nums
    return format_result(float(summation(num1, num2)))

@app.route("/sub")
def sub_route():
    nums = get_two_numbers()
    if nums is None:
        return jsonify(error="num1 et num2 doivent être numériques"), 400
    num1, num2 = nums
    return format_result(float(subtraction(num1, num2)))

@app.route("/mul")
def mul_route():
    nums = get_two_numbers()
    if nums is None:
        return jsonify(error="num1 et num2 doivent être numériques"), 400
    num1, num2 = nums
    return format_result(float(multiplication(num1, num2)))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
