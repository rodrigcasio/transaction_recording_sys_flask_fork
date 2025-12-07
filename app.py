# 1
from flask import Flask, request, url_for, redirect, render_template
from data import transactions
app = Flask(__name__)

# Sample data (imported from data.py)

# Read operation
@app.route('/')
def get_transactions():
    return render_template('transactions.html', transactions=transactions)

# Create operation
@app.route('/add', methods = ['GET', 'POST'])
def add_transaction():
    
    

# Update operation

# Delete operation

# Run the Flask app
    
