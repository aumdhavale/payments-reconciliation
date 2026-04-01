# Payments Reconciliation System

## Overview

This project is a simple simulation of a payments reconciliation problem.

The idea is that platform transactions and bank settlements should match at month end, but due to real-world issues, they often don’t. This script tries to identify where those mismatches happen.

---

## What I Did

I created two datasets:
- One for platform transactions (recorded instantly)
- One for bank settlements (which can be delayed or messy)

Then I wrote a Python script to compare both and find issues.
-
## What It Detects

The script looks for:

- Transactions settled in the next month  
- Small rounding differences in amount  
- Duplicate entries in bank data  
- Refunds with no matching transaction  
- Transactions that never got settled (extra case)

---

## How to Run

Make sure Python is installed, then run:

```bash
python3 test.py