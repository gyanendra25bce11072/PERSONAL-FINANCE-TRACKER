def generate_summary(transactions, month=None):
    """Generates a summary of total income, expense, and net balance."""
    total_income = 0.0
    total_expense = 0.0
    
    # Simple filtration for a specific month (optional enhancement)
    filtered_txns = transactions
    if month:
        filtered_txns = [t for t in transactions if t['Date'].startswith(month)]

    for t in filtered_txns:
        try:
            amount = float(t['Amount'])
            if t['Type'].lower() == 'income':
                total_income += amount
            elif t['Type'].lower() == 'expense':
                total_expense += amount
        except ValueError:
            # Skip invalid entries, part of robust Error Handling
            print(f"Warning: Skipping transaction {t['ID']} due to invalid amount.")
            continue

    net_balance = total_income - total_expense
    
    return {
        'Total Income': total_income,
        'Total Expense': total_expense,
        'Net Balance': net_balance
    }

def print_summary_report(summary):
    """Formats and prints the financial summary."""
    print("\n--- Financial Summary Report ---")
    print(f"Total Income: ${summary['Total Income']:.2f}")
    print(f"Total Expense: ${summary['Total Expense']:.2f}")
    print("---------------------------------")
    # Use bolding for emphasis (Usability)
    print(f"Net Balance: **${summary['Net Balance']:.2f}**")
    print("---------------------------------\n")
