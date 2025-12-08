# 1 (importing functions from data.py too)
from flask import Flask, request, url_for, redirect, render_template
from data import transactions, new_transaction, find_transaction, remove_transaction, filter_trans, get_total_balance
app = Flask(__name__)

# Sample data (imported from data.py)

# Read operation
@app.route('/')
def get_transactions():
    return render_template("transactions.html", transactions=transactions)

# Create operation
@app.route('/add', methods = ['GET', 'POST'])
def add_transaction():
    if request.method == 'GET':
        return render_template('form.html')
    
    if request.method == 'POST':
        date = request.form['date']
        amount = request.form['amount']
        
        new_transaction(date, amount)
        return  redirect(url_for("get_transactions"))

# Update operation
@app.route('/edit/<int:transaction_id>', methods = ['GET', 'POST'])
def edit_transaction(transaction_id):
    if request.method == 'GET':
        transaction = find_transaction(transaction_id)
        return render_template('edit.html', transaction=transaction)
    
    elif request.method == 'POST':
        new_date = request.form['date']
        new_amount = request.form['amount']
        
        transaction_found = find_transaction(transaction_id)

        transaction_found['date'] = new_date
        transaction_found['amount'] = float(new_amount) 
        
        return redirect(url_for("get_transactions"))
    else:
        return ({ "message": "Transaction not found" }, 404)
 

# Delete operation
@app.route('/delete/<int:transaction_id>', methods = ['POST'])
def delete_transaction(transaction_id):
    transaction_found = find_transaction(transaction_id)

    if transaction_found:
        remove_transaction(transaction_id)
        return redirect(url_for("get_transactions"))
    else:
        return ({ "message": "Transaction not found" }, 400)

# Search Transaction
@app.route('/search', methods = ['GET', 'POST'])
def search_transactions():
    if request.method == 'GET':
        return render_template('search.html')
    elif request.method == 'POST':
        max = request.form['max_amount']
        min = request.form['min_amount']
        
        filtered_transactions = filter_trans(max, min)
        
        if filtered_transactions:
            transactions = filtered_transactions
            return render_template("transactions.html", transactions=transactions)
        else:
            return ({ "message": "No transactions within filters" }, 403)
    else:
        return ({ "message": "Not found" }, 404)
    
# Total balance:
@app.route('/balance')
def total_balance():
    total = get_total_balance()
    if total:
        return f"Total Balance: {float(total)}"
    
@app.errorhandler(404)
def api_not_found(err):
    return ({ "message": "API not found" }, 404)

# Run the Flask app
if __name__ == "__main__":
    app.run(debug = True)
                        
