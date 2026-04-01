transactions = [
    {"id": "T1", "amount": 1000, "date": "2024-01-30"},
    {"id": "T2", "amount": 2000, "date": "2024-01-31"},
    {"id": "T3", "amount": 150, "date": "2024-01-31"},
    {"id": "T4", "amount": 300, "date": "2024-01-15"},
]

bank_settlements = [
    {"id": "S1", "transaction_id": "T1", "amount": 1000, "date": "2024-02-01"},  # next month
    {"id": "S2", "transaction_id": "T2", "amount": 1999.99, "date": "2024-01-31"},  # rounding
    {"id": "S3", "transaction_id": "T4", "amount": 300, "date": "2024-01-16"},
    {"id": "S4", "transaction_id": "T4", "amount": 300, "date": "2024-01-16"},  # duplicate
    {"id": "S5", "transaction_id": "T5", "amount": -150, "date": "2024-01-20"},  # refund
]