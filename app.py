from flask import Flask, render_template, url_for, request

app = Flask(__name__)


@app.route("/", methods=["POST", "GET"])
def home():
    result = None
    if request.method == "POST":
        try:
            num1 = float(request.form.get("number1"))
            num2 = float(request.form.get("number2"))
            operation = request.form.get("operation")

            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'division':
                if num2 == 0:
                    result = "Error: Division by zero"
                else:
                    result = num1 / num2
            elif operation == 'power':
                result = num1 ** num2

            else:
                result = "Invalid Operation"

        except ValueError:
            result = "Error: Invalid number input"

        except Exception as e:
            result = f"An error occurs: {e}"

    return render_template('index.html', result=result)


if __name__ == '__main__':
    app.run(debug=True, port=5005)
