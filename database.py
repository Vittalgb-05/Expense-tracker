import sqlite3
import os
from pathlib import Path
from datetime import datetime


class DatabaseManager:
    """Handles all SQLite database operations for the Expense Tracker."""
    
    def __init__(self, db_name="expense_tracker.db"):
        """
        Initialize the database manager.
        
        Args:
            db_name: Name of the SQLite database file (stored in current directory)
        """
        # Use relative path for Streamlit Cloud compatibility
        self.db_path = Path(db_name)
        self.initialize_database()
    
    def get_connection(self):
        """Get a connection to the SQLite database."""
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn
    
    def initialize_database(self):
        """Create tables if they do not exist."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Create family_members table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS family_members (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    earning_status TEXT NOT NULL,
                    earnings REAL NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create expenses table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    value REAL NOT NULL,
                    category TEXT NOT NULL,
                    description TEXT,
                    date TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            conn.commit()
        except sqlite3.Error as e:
            print(f"Database initialization error: {e}")
            conn.rollback()
            raise
        finally:
            conn.close()
    
    # ===== FAMILY MEMBERS OPERATIONS =====
    
    def insert_family_member(self, name, earning_status, earnings):
        """
        Insert a new family member into the database.
        
        Args:
            name: Family member name
            earning_status: Boolean or string ('Earning' or 'Not Earning')
            earnings: Earnings amount
        
        Returns:
            int: ID of the inserted family member
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Convert boolean to string if needed
            status = "Earning" if earning_status else "Not Earning"
            
            cursor.execute("""
                INSERT INTO family_members (name, earning_status, earnings)
                VALUES (?, ?, ?)
            """, (name, status, earnings))
            
            conn.commit()
            member_id = cursor.lastrowid
            return member_id
        except sqlite3.Error as e:
            print(f"Error inserting family member: {e}")
            conn.rollback()
            raise
        finally:
            conn.close()
    
    def fetch_all_family_members(self):
        """
        Fetch all family members from the database.
        
        Returns:
            list: List of dictionaries containing family member data
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("SELECT * FROM family_members ORDER BY id")
            rows = cursor.fetchall()
            members = [dict(row) for row in rows]
            return members
        except sqlite3.Error as e:
            print(f"Error fetching family members: {e}")
            return []
        finally:
            conn.close()
    
    def delete_family_member(self, member_id):
        """
        Delete a family member from the database.
        
        Args:
            member_id: ID of the family member to delete
        
        Returns:
            bool: True if deletion was successful
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("DELETE FROM family_members WHERE id = ?", (member_id,))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Error deleting family member: {e}")
            conn.rollback()
            return False
        finally:
            conn.close()
    
    # ===== EXPENSES OPERATIONS =====
    
    def insert_expense(self, value, category, description, date):
        """
        Insert a new expense into the database.
        
        Args:
            value: Expense amount
            category: Expense category
            description: Expense description
            date: Expense date (as string)
        
        Returns:
            int: ID of the inserted expense
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                INSERT INTO expenses (value, category, description, date)
                VALUES (?, ?, ?, ?)
            """, (value, category, description, date))
            
            conn.commit()
            expense_id = cursor.lastrowid
            return expense_id
        except sqlite3.Error as e:
            print(f"Error inserting expense: {e}")
            conn.rollback()
            raise
        finally:
            conn.close()
    
    def fetch_all_expenses(self):
        """
        Fetch all expenses from the database.
        
        Returns:
            list: List of dictionaries containing expense data
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("SELECT * FROM expenses ORDER BY date DESC, id DESC")
            rows = cursor.fetchall()
            expenses = [dict(row) for row in rows]
            return expenses
        except sqlite3.Error as e:
            print(f"Error fetching expenses: {e}")
            return []
        finally:
            conn.close()
    
    def delete_expense(self, expense_id):
        """
        Delete an expense from the database.
        
        Args:
            expense_id: ID of the expense to delete
        
        Returns:
            bool: True if deletion was successful
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Error deleting expense: {e}")
            conn.rollback()
            return False
        finally:
            conn.close()
    
    def get_expense_by_category(self, category):
        """
        Fetch all expenses for a specific category.
        
        Args:
            category: The expense category to filter by
        
        Returns:
            list: List of dictionaries containing expense data
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                SELECT * FROM expenses 
                WHERE category = ? 
                ORDER BY date DESC
            """, (category,))
            rows = cursor.fetchall()
            expenses = [dict(row) for row in rows]
            return expenses
        except sqlite3.Error as e:
            print(f"Error fetching expenses by category: {e}")
            return []
        finally:
            conn.close()
    
    def update_expense_value_by_category(self, category, additional_value):
        """
        Update the total value of expenses in a category by adding to the most recent entry.
        
        Args:
            category: The expense category
            additional_value: Amount to add
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Get the most recent expense for this category
            cursor.execute("""
                SELECT id, value FROM expenses 
                WHERE category = ? 
                ORDER BY date DESC, id DESC 
                LIMIT 1
            """, (category,))
            
            result = cursor.fetchone()
            if result:
                expense_id = result['id']
                current_value = result['value']
                new_value = current_value + additional_value
                
                cursor.execute("""
                    UPDATE expenses
                    SET value = ?
                    WHERE id = ?
                """, (new_value, expense_id))
                
                conn.commit()
        except sqlite3.Error as e:
            print(f"Error updating expense: {e}")
            conn.rollback()
        finally:
            conn.close()
    
    # ===== UTILITY OPERATIONS =====
    
    def clear_all_data(self):
        """
        Clear all data from the database (useful for testing).
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("DELETE FROM expenses")
            cursor.execute("DELETE FROM family_members")
            conn.commit()
        except sqlite3.Error as e:
            print(f"Error clearing data: {e}")
            conn.rollback()
        finally:
            conn.close()
    
    def get_database_stats(self):
        """
        Get statistics about the database.
        
        Returns:
            dict: Contains counts of family members and expenses
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("SELECT COUNT(*) as count FROM family_members")
            members_count = cursor.fetchone()['count']
            
            cursor.execute("SELECT COUNT(*) as count FROM expenses")
            expenses_count = cursor.fetchone()['count']
            
            return {
                "family_members": members_count,
                "expenses": expenses_count,
                "db_path": str(self.db_path)
            }
        except sqlite3.Error as e:
            print(f"Error getting stats: {e}")
            return {}
        finally:
            conn.close()
