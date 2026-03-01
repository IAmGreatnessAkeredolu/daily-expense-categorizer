from flask import Flask, request, render_template_string
from app.core import create_expense, summarize_by_category
from app.storage import load_expenses, save_expenses

app = Flask(__name__)

HTML = """
<h1>💸 Daily Expense Categorizer</h1>

<form method="post">
  <label>Amount:</label><br>
  <input name="amount" required><br><br>

  <label>Description:</label><br>
  <input name="description" required><br><br>

  <button type="submit">Add Expense</button>
</form>

<h2>📊 Summary by Category</h2>
<ul>
{% for category, total in summary.items() %}
  <li>{{ category }}: ${{ "%.2f"|format(total) }}</li>
{% endfor %}
</ul>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    expenses = load_expenses()

    if request.method == "POST":
        amount = float(request.form["amount"])
        description = request.form["description"]

        expense = create_expense(amount, description)
        expenses.append(expense)
        save_expenses(expenses)

    summary = summarize_by_category(expenses)
    return render_template_string(HTML, summary=summary)

if __name__ == "__main__":
    app.run(debug=True)