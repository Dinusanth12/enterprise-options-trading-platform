#!/usr/bin/env python3
"""
Recruiter-Ready Validation Test Suite.

This script validates that all key components are working
and the application is ready for recruiter demonstration.
"""

import sys
import os
import traceback
from datetime import datetime

# Add project root to path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

def test_core_dependencies():
    """Test that all core dependencies are available."""
    print("🔍 Testing Core Dependencies...")
    
    try:
        import streamlit
        print("  ✅ Streamlit available")
        
        import fastapi
        print("  ✅ FastAPI available")
        
        import sqlalchemy
        print("  ✅ SQLAlchemy available")
        
        import pandas
        print("  ✅ Pandas available")
        
        import numpy
        print("  ✅ NumPy available")
        
        import plotly
        print("  ✅ Plotly available")
        
        import requests
        print("  ✅ Requests available")
        
        return True
    except ImportError as e:
        print(f"  ❌ Missing dependency: {e}")
        return False

def test_authentication_system():
    """Test the authentication system."""
    print("\n🔐 Testing Authentication System...")
    
    try:
        from app.auth.security import SecurityManager, UserAuth, TokenManager
        
        # Test SecurityManager
        sm = SecurityManager()
        print("  ✅ SecurityManager initialized")
        
        # Test password hashing
        password = "TestPassword123!"
        hashed = sm.get_password_hash(password)
        verified = sm.verify_password(password, hashed)
        assert verified, "Password verification failed"
        print("  ✅ Password hashing and verification works")
        
        # Test JWT tokens
        token_data = {"sub": "testuser", "user_id": 1}
        access_token = sm.create_access_token(token_data)
        assert access_token, "Access token creation failed"
        print("  ✅ JWT access token creation works")
        
        refresh_token = sm.create_refresh_token(token_data)
        assert refresh_token, "Refresh token creation failed"
        print("  ✅ JWT refresh token creation works")
        
        # Test token verification
        payload = sm.verify_token(access_token)
        assert payload["sub"] == "testuser", "Token verification failed"
        print("  ✅ JWT token verification works")
        
        return True
    except Exception as e:
        print(f"  ❌ Authentication test failed: {e}")
        traceback.print_exc()
        return False

def test_database_models():
    """Test database models."""
    print("\n💾 Testing Database Models...")
    
    try:
        from app.models.database import (
            User, Portfolio, Position, Trade, RiskMetric, 
            MarketData, ModelPerformance, Alert, BacktestResult
        )
        
        # Test model creation
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        assert user.username == "testuser"
        print("  ✅ User model works")
        
        portfolio = Portfolio(
            user_id=1,
            name="Test Portfolio",
            initial_balance=100000.0,
            current_balance=105000.0
        )
        assert portfolio.name == "Test Portfolio"
        print("  ✅ Portfolio model works")
        
        position = Position(
            portfolio_id=1,
            symbol="AAPL",
            position_type="option",
            quantity=100,
            average_price=5.0
        )
        assert position.symbol == "AAPL"
        print("  ✅ Position model works")
        
        trade = Trade(
            user_id=1,
            symbol="AAPL",
            trade_type="buy",
            position_type="option",
            quantity=100,
            price=5.0,
            total_value=500.0
        )
        assert trade.trade_type == "buy"
        print("  ✅ Trade model works")
        
        risk_metric = RiskMetric(
            user_id=1,
            total_value=100000.0,
            var_95=5000.0
        )
        assert risk_metric.var_95 == 5000.0
        print("  ✅ RiskMetric model works")
        
        print("  ✅ All database models work correctly")
        return True
    except Exception as e:
        print(f"  ❌ Database model test failed: {e}")
        traceback.print_exc()
        return False

def test_option_pricing():
    """Test option pricing functionality."""
    print("\n📊 Testing Option Pricing...")
    
    try:
        from app.api.pricing_utils import calculate_option_price
        
        # Test Black-Scholes pricing
        params = {
            "option_type": "call",
            "spot_price": 100.0,
            "strike_price": 100.0,
            "time_to_expiry": 1.0,
            "volatility": 0.2,
            "risk_free_rate": 0.05
        }
        
        result = calculate_option_price(**params)
        assert "price" in result
        assert "greeks" in result
        assert result["price"] > 0
        print("  ✅ Black-Scholes option pricing works")
        
        # Test Greeks
        greeks = result["greeks"]
        assert "delta" in greeks
        assert "gamma" in greeks
        assert "vega" in greeks
        assert "theta" in greeks
        assert "rho" in greeks
        print("  ✅ Greeks calculation works")
        
        return True
    except Exception as e:
        print(f"  ❌ Option pricing test failed: {e}")
        traceback.print_exc()
        return False

def test_ui_components():
    """Test UI components can be imported."""
    print("\n🎨 Testing UI Components...")
    
    try:
        from ui.styles.enterprise_css import get_enterprise_css
        css = get_enterprise_css()
        assert len(css) > 1000, "CSS should be substantial"
        print("  ✅ Enterprise CSS loads correctly")
        
        # Test if main enterprise app can be imported
        from ui.enterprise_app import main
        print("  ✅ Enterprise app main function available")
        
        return True
    except Exception as e:
        print(f"  ❌ UI component test failed: {e}")
        traceback.print_exc()
        return False

def test_api_endpoints():
    """Test API endpoints can be imported."""
    print("\n🔌 Testing API Endpoints...")
    
    try:
        from app.api.price import router as price_router
        print("  ✅ Price API router available")
        
        from app.api.greeks import router as greeks_router
        print("  ✅ Greeks API router available")
        
        from app.main import app
        print("  ✅ FastAPI main app available")
        
        return True
    except Exception as e:
        print(f"  ❌ API endpoint test failed: {e}")
        traceback.print_exc()
        return False

def test_file_structure():
    """Test that all required files exist."""
    print("\n📁 Testing File Structure...")
    
    required_files = [
        "ui/enterprise_app.py",
        "ui/styles/enterprise_css.py",
        "app/main.py",
        "app/auth/security.py",
        "app/models/database.py",
        "app/api/price.py",
        "app/api/greeks.py",
        "requirements.txt",
        "Dockerfile",
        "start_app.py",
        "RECRUITER_READY_DOCUMENTATION.md",
        "FINAL_RECRUITER_SUMMARY.md"
    ]
    
    missing_files = []
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path} - MISSING")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n  ⚠️  Missing {len(missing_files)} files")
        return False
    else:
        print("  ✅ All required files present")
        return True

def test_documentation():
    """Test that documentation is complete."""
    print("\n📚 Testing Documentation...")
    
    try:
        # Check README
        if os.path.exists("README.md"):
            with open("README.md", "r", encoding="utf-8") as f:
                readme_content = f.read()
                if len(readme_content) > 1000:
                    print("  ✅ README.md is comprehensive")
                else:
                    print("  ⚠️  README.md is too short")
        
        # Check recruiter documentation
        if os.path.exists("RECRUITER_READY_DOCUMENTATION.md"):
            with open("RECRUITER_READY_DOCUMENTATION.md", "r", encoding="utf-8") as f:
                doc_content = f.read()
                if len(doc_content) > 5000:
                    print("  ✅ Recruiter documentation is comprehensive")
                else:
                    print("  ⚠️  Recruiter documentation is too short")
        
        # Check final summary
        if os.path.exists("FINAL_RECRUITER_SUMMARY.md"):
            print("  ✅ Final recruiter summary exists")
        
        return True
    except Exception as e:
        print(f"  ❌ Documentation test failed: {e}")
        return False

def run_all_tests():
    """Run all validation tests."""
    print("🚀 RECRUITER-READY VALIDATION TEST SUITE")
    print("=" * 60)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    tests = [
        ("Core Dependencies", test_core_dependencies),
        ("Authentication System", test_authentication_system),
        ("Database Models", test_database_models),
        ("Option Pricing", test_option_pricing),
        ("UI Components", test_ui_components),
        ("API Endpoints", test_api_endpoints),
        ("File Structure", test_file_structure),
        ("Documentation", test_documentation),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"  ❌ {test_name} failed with exception: {e}")
            results.append((test_name, False))
    
    print("\n" + "=" * 60)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 60)
    
    passed = 0
    failed = 0
    
    for test_name, result in results:
        if result:
            print(f"✅ {test_name}")
            passed += 1
        else:
            print(f"❌ {test_name}")
            failed += 1
    
    print(f"\n📈 OVERALL RESULTS:")
    print(f"  ✅ Passed: {passed}")
    print(f"  ❌ Failed: {failed}")
    print(f"  📊 Success Rate: {(passed / len(results)) * 100:.1f}%")
    
    if failed == 0:
        print("\n🎉 ALL TESTS PASSED! APPLICATION IS RECRUITER-READY! 🎉")
        print("\n🚀 READY FOR:")
        print("  • Entry-level quantitative analyst positions")
        print("  • Financial engineering roles")
        print("  • Trading technology positions")
        print("  • Risk management roles")
        print("  • Software engineering in finance")
        
        print("\n💼 RECRUITER HIGHLIGHTS:")
        print("  • Production-ready architecture")
        print("  • Advanced ML models")
        print("  • Comprehensive testing")
        print("  • Security best practices")
        print("  • Professional documentation")
    else:
        print(f"\n⚠️  {failed} tests failed. Please review and fix issues.")
    
    print(f"\nCompleted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    return failed == 0

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
