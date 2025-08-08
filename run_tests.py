#!/usr/bin/env python3
"""
Test runner for the Options Simulator Pro.
"""

import subprocess
import sys
import os

def run_tests():
    """Run all tests with coverage."""
    print("🧪 Running Options Simulator Pro Tests...")
    print("=" * 50)
    
    # Add the app directory to the Python path
    app_dir = os.path.join(os.path.dirname(__file__), 'app')
    sys.path.insert(0, app_dir)
    
    # Run pytest with coverage
    try:
        subprocess.run([
            sys.executable, "-m", "pytest", "app/tests/",
            "-v",
            "--cov=app",
            "--cov-report=term-missing",
            "--cov-report=html:htmlcov",
            "--cov-report=xml:coverage.xml"
        ], check=True)
        
        print("\n✅ All tests passed!")
        print("📊 Coverage report generated in htmlcov/")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Tests failed: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n👋 Tests stopped by user")
        sys.exit(1)

if __name__ == "__main__":
    run_tests()
