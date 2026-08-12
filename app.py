from flask import Flask, render_template, request, redirect, url_for, flash

from expense_logger import add_expense
from activity_logger import log_activity
from analytics import get_summary, load_expenses


app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-later"

@app.route("/")
def index():
    expenses = load_expenses()
    log_activity("Viewed expenses")

    return render_template("index.html", expenses=expenses)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        description = request.form["description"]
        category = request.form["category"]

        try:
            amount = float(request.form["amount"])

            if amount <= 0:
                raise ValueError

        except ValueError:
            flash("Please enter a valid positive amount.")
            return redirect(url_for("add"))

        add_expense(description, category, amount)
        log_activity(
            f"Added expense: {description} - {amount}"
        )

        flash("Expense added successfully!")
        return redirect(url_for("index"))

    return render_template("add_expense.html")

@app.route("/summary")
def summary():
    data = get_summary()
    log_activity("Viewed summary")

    return render_template("summary.html", summary=data)

if __name__ == "__main__":
    app.run(debug=True)

