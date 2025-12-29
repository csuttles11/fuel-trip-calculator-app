from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    cost = None
    if request.method == "POST":
        miles = float(request.form["miles"])
        mpg = float(request.form["mpg"])
        price = float(request.form["price"])
        cost = round((miles/mpg)*price, 2)
    return render_template("index.html", cost=cost)

if __name__ == "__main__":
    app.run(debug=True)