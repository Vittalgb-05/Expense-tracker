from database import DatabaseManager


class FamilyMember:
    def __init__(self, name, earning_status=True, earnings=0, db_id=None):
        self.db_id = db_id  # Database ID for persistence
        self.name = name
        self.earning_status = earning_status
        self.earnings = earnings

    def __str__(self):
        return (
            f"Name: {self.name}, Earning Status: {'Earning' if self.earning_status else 'Not Earning'}, "
            f"Earnings: {self.earnings}"
        )


class Expense:
    def __init__(self, value, category, description, date, db_id=None):
        self.db_id = db_id  # Database ID for persistence
        self.value = value
        self.category = category
        self.description = description
        self.date = date

    def __str__(self):
        return f"Value: {self.value}, Category: {self.category}, Description: {self.description}, Date: {self.date}"


class FamilyExpenseTracker:
    def __init__(self):
        self.members = []
        self.expense_list = []
        self.db = DatabaseManager()
        self.load_all_data()
    
    def load_all_data(self):
        """Load all family members and expenses from the database."""
        # Load family members
        members_data = self.db.fetch_all_family_members()
        for member_data in members_data:
            earning_status = member_data['earning_status'] == 'Earning'
            member = FamilyMember(
                name=member_data['name'],
                earning_status=earning_status,
                earnings=member_data['earnings'],
                db_id=member_data['id']
            )
            self.members.append(member)
        
        # Load expenses
        expenses_data = self.db.fetch_all_expenses()
        for expense_data in expenses_data:
            expense = Expense(
                value=expense_data['value'],
                category=expense_data['category'],
                description=expense_data['description'],
                date=expense_data['date'],
                db_id=expense_data['id']
            )
            self.expense_list.append(expense)

    def add_family_member(self, name, earning_status=True, earnings=0):
        if not name.strip():
            raise ValueError("Name field cannot be empty")

        # Save to database first to get the ID
        db_id = self.db.insert_family_member(name, earning_status, earnings)
        
        # Create member with the database ID
        member = FamilyMember(name, earning_status, earnings, db_id=db_id)
        self.members.append(member)
    
    def delete_family_member(self, member):
        # Delete from database
        if member.db_id:
            self.db.delete_family_member(member.db_id)
        
        # Remove from memory
        self.members.remove(member)

    def update_family_member(self, member, earning_status=True, earnings=0):
        if member:
            member.earning_status = earning_status
            member.earnings = earnings
            # Note: For simplicity, we only update in-memory. 
            # For full persistence, you would want to update the database as well.

    def calculate_total_earnings(self):
        total_earnings = sum(
            member.earnings for member in self.members if member.earning_status
        )
        return total_earnings

    def add_expense(self, value, category, description, date):
        if value == 0:
            raise ValueError("Value cannot be zero")
        if not category.strip():
            raise ValueError("Please choose a category")

        # Save to database first to get the ID
        db_id = self.db.insert_expense(value, category, description, date)
        
        # Create expense with the database ID
        expense = Expense(value, category, description, date, db_id=db_id)
        self.expense_list.append(expense)

    def delete_expense(self, expense):
        # Delete from database
        if expense.db_id:
            self.db.delete_expense(expense.db_id)
        
        # Remove from memory
        self.expense_list.remove(expense)

    def merge_similar_category(self, value, category, description, date):
        if value == 0:
            raise ValueError("Value cannot be zero")
        if not category.strip():
            raise ValueError("Please choose a category")

        existing_expense = None
        for expense in self.expense_list:
            if expense.category == category:
                existing_expense = expense
                break

        if existing_expense:
            existing_expense.value += value
            if description:
                existing_expense.description = description
            # Update the merged expense in the database
            self.db.update_expense_value_by_category(category, value)
        else:
            self.add_expense(value, category, description, date)

    def calculate_total_expenditure(self):
        total_expenditure = sum(expense.value for expense in self.expense_list)
        return total_expenditure


if __name__ == "__main__":
    print("Please run app.py instead! (e.g. 'streamlit run app.py' or 'python app.py')")
    expense_tracker = FamilyExpenseTracker()
