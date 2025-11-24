from transaction_manager import FinanceTracker
from reporting_module import calculate_totals, show_report

def show_menu():
    """Show available options to the user"""
    print("\n--- PyFinance Budget Tracker ---")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View All Transactions")
    print("4. View Monthly Summary Report")
    print("5. Delete Transaction by ID")
    print("6. Exit")
    user_input = input("Enter your choice: ")
    return user_input

def get_transaction_details(tracker, transaction_type):
    """Ask user for transaction info and add it"""
    if transaction_type == 'Income':
        cat_prompt = "Enter Category (Salary, Gift, etc.): "
    else:
        cat_prompt = "Enter Category (Food, Rent, Bills, etc.): "
    
    category = input(cat_prompt).strip()
    amount = input("Enter Amount: ").strip()
    description = input("Enter Description: ").strip()
    
    tracker.create_entry(transaction_type, category, amount, description)

def run_application():
    tracker = FinanceTracker()
    
    while True:
        user_choice = show_menu()
        
        if user_choice == '1':
            get_transaction_details(tracker, 'Income')
        
        elif user_choice == '2':
            get_transaction_details(tracker, 'Expense')
            
        elif user_choice == '3':
            print("\n--- All Transactions ---")
            all_records = tracker.get_all_entries()
            
            if len(all_records) == 0:
                print("No transactions recorded yet.")
            else:
                for rec in all_records:
                    amount_val = float(rec['Amount'])
                    print(f"ID: {rec['ID']} | Date: {rec['Date']} | Type: {rec['Type']:<7} | Cat: {rec['Category']:<10} | Amount: ${amount_val:.2f}")
        
        elif user_choice == '4':
            all_records = tracker.get_all_entries()
            totals = calculate_totals(all_records)
            show_report(totals)
            
        elif user_choice == '5':
            entry_id = input("Enter ID of transaction to delete: ").strip()
            tracker.remove_entry(entry_id)
        
        elif user_choice == '6':
            print("Exiting PyFinance. Goodbye!")
            break
            
        else:
            print("That's not a valid option. Please choose between 1 and 6.")

if __name__ == "__main__":
    run_application()