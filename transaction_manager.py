from data_handler import load_data, save_data
from datetime import datetime

class TransactionManager:
    """Manages all CRUD and manipulation logic for transactions."""
    
    def __init__(self):
        self.transactions = load_data()
        self.next_id = self._calculate_next_id()

    def _calculate_next_id(self):
        """Calculates the next unique ID for new transactions."""
        if not self.transactions:
            return 1
        # Find the maximum existing ID and add 1
        return max(int(t['ID']) for t in self.transactions) + 1

    def add_transaction(self, type, category, amount, description, date_str=None):
        """C: Adds a new transaction after validating input."""
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError("Amount must be positive.")
        except ValueError:
            print("Invalid amount. Please enter a valid number.")
            return

        date = date_str if date_str else datetime.now().strftime('%Y-%m-%d')
        
        new_transaction = {
            'ID': str(self.next_id),
            'Date': date,
            'Type': type, # 'Income' or 'Expense'
            'Category': category,
            'Amount': str(amount),
            'Description': description
        }
        self.transactions.append(new_transaction)
        self.next_id += 1
        save_data(self.transactions)
        print(f"Transaction {new_transaction['ID']} added successfully.")

    def view_all(self):
        """R: Returns all current transactions."""
        return self.transactions

    def delete_transaction(self, id_to_delete):
        """D: Removes a transaction by its ID."""
        initial_count = len(self.transactions)
        self.transactions = [t for t in self.transactions if t['ID'] != id_to_delete]
        
        if len(self.transactions) < initial_count:
            save_data(self.transactions)
            print(f"Transaction ID {id_to_delete} deleted.")
        else:
            print(f"Transaction ID {id_to_delete} not found.")

    # More methods (e.g., update_transaction) can be added to complete CRUD
