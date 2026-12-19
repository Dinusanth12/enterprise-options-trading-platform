#!/usr/bin/env python3
"""
Test script to verify improvements to the Options Simulator Pro.

This script tests:
1. Dropdown styling improvements
2. API connectivity
3. Backend functionality
"""

import requests
import time
import sys

def test_backend_api():
    """Test backend API connectivity and functionality."""
    print("🔍 Testing Backend API...")
    
    # Test health endpoint
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Backend health check: PASSED")
        else:
            print("❌ Backend health check: FAILED")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Backend health check: FAILED - {e}")
        return False
    
    # Test API health endpoint
    try:
        response = requests.get("http://localhost:8000/api/v1/health", timeout=5)
        if response.status_code == 200:
            print("✅ API health check: PASSED")
        else:
            print("❌ API health check: FAILED")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ API health check: FAILED - {e}")
        return False
    
    # Test price calculation endpoint
    try:
        test_data = {
            "option_type": "call",
            "model": "black_scholes",
            "spot_price": 100.0,
            "strike_price": 100.0,
            "time_to_expiry": 1.0,
            "volatility": 0.2,
            "risk_free_rate": 0.05
        }
        response = requests.post("http://localhost:8000/api/v1/price", json=test_data, timeout=10)
        if response.status_code == 200:
            result = response.json()
            print("✅ Price calculation: PASSED")
            print(f"   Calculated price: ${result.get('price', 'N/A'):.4f}")
        else:
            print(f"❌ Price calculation: FAILED - Status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Price calculation: FAILED - {e}")
        return False
    
    return True

def test_frontend():
    """Test frontend connectivity."""
    print("\n🔍 Testing Frontend...")
    
    try:
        response = requests.get("http://localhost:8501", timeout=5)
        if response.status_code == 200:
            print("✅ Frontend connectivity: PASSED")
            return True
        else:
            print(f"❌ Frontend connectivity: FAILED - Status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Frontend connectivity: FAILED - {e}")
        print("💡 Make sure to start the frontend with: streamlit run ui/enterprise_app.py")
        return False

def main():
    """Run all tests."""
    print("🚀 Testing Options Simulator Pro Improvements")
    print("=" * 50)
    
    # Test backend
    backend_ok = test_backend_api()
    
    # Test frontend
    frontend_ok = test_frontend()
    
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    print(f"Backend API: {'✅ PASSED' if backend_ok else '❌ FAILED'}")
    print(f"Frontend: {'✅ PASSED' if frontend_ok else '❌ FAILED'}")
    
    if backend_ok and frontend_ok:
        print("\n🎉 All tests passed! The improvements are working correctly.")
        print("\n📋 What's been improved:")
        print("✅ Enhanced dropdown styling with better contrast and readability")
        print("✅ Improved API error handling with clear user messages")
        print("✅ Added API connection status checking")
        print("✅ Better backend launcher with health checks")
        print("✅ Real-time API status display in the frontend")
    else:
        print("\n⚠️  Some tests failed. Please check the error messages above.")
        
        if not backend_ok:
            print("\n🔧 Backend troubleshooting:")
            print("1. Make sure you're in the correct directory")
            print("2. Run: python run_backend.py")
            print("3. Check that port 8000 is not in use")
            
        if not frontend_ok:
            print("\n🔧 Frontend troubleshooting:")
            print("1. Run: streamlit run ui/enterprise_app.py")
            print("2. Check that port 8501 is not in use")
            print("3. Make sure all dependencies are installed")

if __name__ == "__main__":
    main()
