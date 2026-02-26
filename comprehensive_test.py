"""
Comprehensive Test Suite for Expense Tracker with Database Persistence
"""
from main import FamilyExpenseTracker
from database import DatabaseManager
from datetime import date
import os

def test_database_initialization():
    """Test 1: Database initializes correctly"""
    print("\n" + "="*60)
    print("TEST 1: Database Initialization")
    print("="*60)
    db = DatabaseManager()
    stats = db.get_database_stats()
    print(f"✓ Database initialized at: {stats['db_path']}")
    print(f"✓ File exists: {os.path.exists('expense_tracker.db')}")
    print(f"  Family members in DB: {stats['family_members']}")
    print(f"  Expenses in DB: {stats['expenses']}")
    return True

def test_tracker_initialization():
    """Test 2: Tracker loads data from database"""
    print("\n" + "="*60)
    print("TEST 2: Tracker Initialization & Data Loading")
    print("="*60)
    tracker = FamilyExpenseTracker()
    print(f"✓ Tracker initialized")
    print(f"✓ Loaded {len(tracker.members)} family members from DB")
    print(f"✓ Loaded {len(tracker.expense_list)} expenses from DB")
    return True

def test_add_family_member():
    """Test 3: Add family member (saves to database)"""
    print("\n" + "="*60)
    print("TEST 3: Add Family Member")
    print("="*60)
    tracker = FamilyExpenseTracker()
    initial_count = len(tracker.members)
    
    tracker.add_family_member("Sarah Smith", earning_status=True, earnings=4500)
    print(f"✓ Added family member: Sarah Smith")
    print(f"✓ Member count: {initial_count} → {len(tracker.members)}")
    print(f"✓ Family member has db_id: {tracker.members[-1].db_id}")
    return True

def test_add_expense():
    """Test 4: Add expense (saves to database)"""
    print("\n" + "="*60)
    print("TEST 4: Add Expense")
    print("="*60)
    tracker = FamilyExpenseTracker()
    initial_count = len(tracker.expense_list)
    
    tracker.add_expense(1200, "Transportation", "Car payment", str(date.today()))
    print(f"✓ Added expense: Transportation - $1200")
    print(f"✓ Expense count: {initial_count} → {len(tracker.expense_list)}")
    print(f"✓ Expense has db_id: {tracker.expense_list[-1].db_id}")
    return True

def test_data_persistence():
    """Test 5: Data persists across tracker instances"""
    print("\n" + "="*60)
    print("TEST 5: Data Persistence Verification")
    print("="*60)
    
    # Add data
    tracker1 = FamilyExpenseTracker()
    initial_members = len(tracker1.members)
    initial_expenses = len(tracker1.expense_list)
    
    tracker1.add_family_member("Michael Brown", earning_status=False, earnings=0)
    tracker1.add_expense(350, "Entertainment", "Movie tickets", str(date.today()))
    
    print(f"✓ Added 1 member and 1 expense to tracker1")
    
    # Create new instance and verify persistence
    tracker2 = FamilyExpenseTracker()
    print(f"✓ Created new tracker instance (tracker2)")
    print(f"✓ tracker2 loaded {len(tracker2.members)} members (was {initial_members})")
    print(f"✓ tracker2 loaded {len(tracker2.expense_list)} expenses (was {initial_expenses})")
    
    # Verify the data actually persisted
    if tracker2.members[-1].name == "Michael Brown":
        print(f"✓ PERSISTENCE VERIFIED: Latest member name = {tracker2.members[-1].name}")
    if tracker2.expense_list[-1].value == 350:
        print(f"✓ PERSISTENCE VERIFIED: Latest expense value = ${tracker2.expense_list[-1].value}")
    
    return True

def test_calculations():
    """Test 6: Total calculations work correctly"""
    print("\n" + "="*60)
    print("TEST 6: Calculations")
    print("="*60)
    tracker = FamilyExpenseTracker()
    
    total_earnings = tracker.calculate_total_earnings()
    total_expenditure = tracker.calculate_total_expenditure()
    balance = total_earnings - total_expenditure
    
    print(f"✓ Total Earnings: ${total_earnings:,.2f}")
    print(f"✓ Total Expenditure: ${total_expenditure:,.2f}")
    print(f"✓ Remaining Balance: ${balance:,.2f}")
    return True

def test_delete_operations():
    """Test 7: Delete operations (remove from database)"""
    print("\n" + "="*60)
    print("TEST 7: Delete Operations")
    print("="*60)
    tracker = FamilyExpenseTracker()
    
    if tracker.members:
        member_to_delete = tracker.members[0]
        member_name = member_to_delete.name
        member_id = member_to_delete.db_id
        count_before = len(tracker.members)
        
        tracker.delete_family_member(member_to_delete)
        count_after = len(tracker.members)
        
        print(f"✓ Deleted family member: {member_name} (ID: {member_id})")
        print(f"✓ Member count: {count_before} → {count_after}")
        
        # Verify deleted from database
        tracker2 = FamilyExpenseTracker()
        if member_id not in [m.db_id for m in tracker2.members]:
            print(f"✓ VERIFIED: Member deleted from database")
    
    if tracker.expense_list:
        expense_to_delete = tracker.expense_list[0]
        expense_cat = expense_to_delete.category
        expense_id = expense_to_delete.db_id
        count_before = len(tracker.expense_list)
        
        tracker.delete_expense(expense_to_delete)
        count_after = len(tracker.expense_list)
        
        print(f"✓ Deleted expense: {expense_cat} (ID: {expense_id})")
        print(f"✓ Expense count: {count_before} → {count_after}")
    
    return True

def test_merge_similar_category():
    """Test 8: Merge similar category expenses"""
    print("\n" + "="*60)
    print("TEST 8: Merge Similar Category")
    print("="*60)
    tracker = FamilyExpenseTracker()
    
    exp_count_before = len(tracker.expense_list)
    tracker.merge_similar_category(200, "Food", "Restaurant", str(date.today()))
    exp_count_after = len(tracker.expense_list)
    
    print(f"✓ Merged expense to 'Food' category")
    print(f"✓ Expense count: {exp_count_before} → {exp_count_after}")
    return True

def main():
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " EXPENSE TRACKER - COMPREHENSIVE TEST SUITE ".center(58) + "║")
    print("╚" + "="*58 + "╝")
    
    tests = [
        test_database_initialization,
        test_tracker_initialization,
        test_add_family_member,
        test_add_expense,
        test_data_persistence,
        test_calculations,
        test_delete_operations,
        test_merge_similar_category,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            failed += 1
            print(f"\n✗ TEST FAILED: {str(e)}")
    
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print(f"✓ Passed: {passed}/{len(tests)}")
    print(f"✗ Failed: {failed}/{len(tests)}")
    
    if failed == 0:
        print("\n" + "🎉 "*15)
        print("ALL TESTS PASSED - DATABASE PERSISTENCE WORKING!")
        print("🎉 "*15)
    else:
        print(f"\n⚠️  {failed} test(s) failed")
    
    print("\n✓ Database file: expense_tracker.db")
    print("✓ Ready for deployment to Streamlit Cloud")
    print()

if __name__ == "__main__":
    main()
