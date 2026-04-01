from collections import defaultdict
from datetime import datetime


def reconcile(transactions, settlements):
    tx_map = {}
    settlement_count = defaultdict(int)

    result = {
        "next_month": [],
        "rounding": [],
        "duplicates": [],
        "refunds": [],
        "missing_settlement": []
    }

    # store transactions
    for tx in transactions:
        tx_map[tx["id"]] = tx

    # process settlements
    for st in settlements:
        settlement_count[st["transaction_id"]] += 1

        tx = tx_map.get(st["transaction_id"])

        if not tx:
            result["refunds"].append(st)
            continue

        # date comparison
        tx_month = datetime.strptime(tx["date"], "%Y-%m-%d").month
        st_month = datetime.strptime(st["date"], "%Y-%m-%d").month

        if tx_month != st_month:
            result["next_month"].append({"tx": tx, "st": st})

        # rounding check
        if abs(tx["amount"] - st["amount"]) > 0 and abs(tx["amount"] - st["amount"]) < 1:
            result["rounding"].append({"tx": tx, "st": st})

    # duplicates
    for tx_id, count in settlement_count.items():
        if count > 1:
            result["duplicates"].append({
                "id": tx_id,
                "count": count
            })

    # missing settlements
    for tx in transactions:
        if tx["id"] not in settlement_count:
            result["missing_settlement"].append(tx)

    return result