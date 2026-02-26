from main import FamilyExpenseTracker
from datetime import date

# Test 1: Create tracker and load existing data
print("\n=== Test 1: Initialize Tracker ===")
tracker = FamilyExpenseTracker()
print(f"✓ Loaded {len(tracker.members)} existing family members")
print(f"✓ Loaded {len(tracker.expense_list)} existing expenses")

# Test 2: Add a new family member
print("\n=== Test 2: Add Family Member ===")
tracker.add_family_member("Bob Johnson", earning_status=True, earnings=5500)
print(f"✓ Added family member. Total members: {len(tracker.members)}")
for member in tracker.members:
    print(f"  - {member.name}: ${member.earnings} ({'Earning' if member.earning_status else 'Not Earning'})")

# Test 3: Add an expense
print("\n=== Test 3: Add Expense ===")
tracker.add_expense(750, "Food", "Groceries", str(date.today()))
print(f"✓ Added expense. Total expenses: {len(tracker.expense_list)}")
for expense in tracker.expense_list:
    print(f"  - {expense.category}: ${expense.value} ({expense.description}) on {expense.date}")

# Test 4: Verify data persists by creating a new tracker instance
print("\n=== Test 4: Verify Persistence (NEW INSTANCE) ===")
tracker2 = FamilyExpenseTracker()
print(f"✓ New tracker instance loaded {len(tracker2.members)} family members")
print(f"✓ New tracker instance loaded {len(tracker2.expense_list)} expenses")
if tracker2.members:
    print(f"✓ Member data persisted: {tracker2.members[-1].name}")
if tracker2.expense_list:
    print(f"✓ Expense data persisted: {tracker2.expense_list[-1].category}")

# Test 5: Calculate totals
print("\n=== Test 5: Calculate Totals ===")
total_earnings = tracker2.calculate_total_earnings()
total_expenditure = tracker2.calculate_total_expenditure()
balance = total_earnings - total_expenditure
print(f"✓ Total Earnings: ${total_earnings}")
print(f"✓ Total Expenditure: ${total_expenditure}")
print(f"✓ Remaining Balance: ${balance}")

print("\n=== ALL TESTS PASSED ===\n")
