from data import transactions, bank_settlements
from reconcile import reconcile

result = reconcile(transactions, bank_settlements)

print("===== RECONCILIATION REPORT =====\n")

for key, value in result.items():
    print(f"{key.upper()}:")

    if not value:
        print("  No issues found")
    else:
        for item in value:
            print(" ", item)

    print()  # spacing