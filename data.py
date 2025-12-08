
transactions = [
    { 'id': 1, 'date': '2025-12-07', 'amount': 200 },
    { 'id': 2, 'date': '2025-12-08', 'amount': 500 },
    { 'id': 3, 'date': '2025-12-09', 'amount': 1100 },
]


def new_transaction(date, amount):
    if date.strip() == "" and amount <= 0:
        return "cannot process creation"
    
    new = { "id": len(transactions) + 1,
            "date": date,
            "amount": float(amount)
            }
    transactions.append(new)


def find_transaction(id):
    for tran in transactions:
        if tran['id'] == id:
            return tran

def remove_transaction(id):
    for tran in transactions:
        if tran['id'] == id:
            transactions.remove(tran)
            return

def filter_trans(max_amount, low_amount):
    new_transactions = []
    for tran in transactions:
        if tran['amount'] <= float(max_amount) and tran['amount'] >= float(low_amount):
            new_transactions.append(tran)
        
    return new_transactions

def get_total_balance():
    balance = 0
    for tran in transactions:
        balance += float(tran['amount'])
    
    return balance
