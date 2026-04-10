#!/usr/bin/env python
"""
Quick test script to verify the Todo App setup
Run this to test database connectivity and basic operations
"""

import sys
import os
from dotenv import load_dotenv

load_dotenv()

def test_database_connection():
    """Test database connection"""
    print("Testing database connection...")
    try:
        from database import get_connection
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        print("✓ Database connection successful!")
        return True
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        return False


def test_table_creation():
    """Test table creation"""
    print("\nTesting table creation...")
    try:
        from database import init_db
        init_db()
        print("✓ Table created/verified successfully!")
        return True
    except Exception as e:
        print(f"✗ Table creation failed: {e}")
        return False


def main():
    print("=" * 50)
    print("Todo App Setup Verification")
    print("=" * 50)
    
    # Test database connection
    if not test_database_connection():
        sys.exit(1)
    
    # Test table creation
    if not test_table_creation():
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("All tests passed! ✓")
    print("=" * 50)
    print("\nTo start the server, run:")
    print("  uv run python main.py")
    print("\nAPI Documentation will be available at:")
    print("  http://localhost:8000/docs")


if __name__ == "__main__":
    main()
