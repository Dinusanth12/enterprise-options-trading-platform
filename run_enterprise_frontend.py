"""
Enterprise Frontend Runner for Options Trading Platform.

This script launches the enterprise-grade frontend with professional
styling and features inspired by top quantitative firms.
"""

import subprocess
import sys
import os
import time
from datetime import datetime

def print_banner():
    """Print enterprise banner."""
    print("=" * 80)
    print("🏦 ENTERPRISE OPTIONS TRADING PLATFORM")
    print("=" * 80)
    print("🚀 Professional Grade Frontend")
    print("📊 Real-time Analytics & Risk Management")
    print("🎯 Institutional Trading Tools")
    print("⚡ High-Performance Architecture")
    print("=" * 80)
    print(f"🕐 Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)

def check_dependencies():
    """Check if required dependencies are installed."""
    required_packages = [
        'streamlit',
        'plotly',
        'pandas',
        'numpy',
        'yfinance'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    # Special check for scikit-learn
    try:
        import sklearn
        print("✅ All dependencies are installed")
        return True
    except ImportError:
        missing_packages.append('scikit-learn')
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Install missing packages with:")
        print("   pip install scikit-learn")
        return False
    
    print("✅ All dependencies are installed")
    return True

def start_enterprise_frontend():
    """Start the enterprise frontend."""
    print("🎨 Starting Enterprise Options Trading Platform...")
    print("🌐 Frontend URL: http://localhost:8501")
    print("📊 Backend API: http://localhost:8000")
    print("=" * 80)
    
    # Change to the project directory
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)
    
    # Start the enterprise frontend
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            "ui/enterprise_app.py",
            "--server.port", "8501",
            "--server.address", "localhost",
            "--browser.gatherUsageStats", "false",
            "--theme.base", "light",
            "--theme.primaryColor", "#1e3c72",
            "--theme.backgroundColor", "#f5f7fa",
            "--theme.secondaryBackgroundColor", "#ffffff",
            "--theme.textColor", "#2c3e50"
        ], check=True)
    except KeyboardInterrupt:
        print("\n🛑 Enterprise frontend stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting enterprise frontend: {e}")
        return False
    
    return True

def main():
    """Main function."""
    print_banner()
    
    # Check dependencies
    if not check_dependencies():
        return
    
    print("\n🚀 Launching Enterprise Frontend...")
    print("💡 Press Ctrl+C to stop the server")
    print("=" * 80)
    
    # Start the frontend
    success = start_enterprise_frontend()
    
    if success:
        print("✅ Enterprise frontend started successfully")
    else:
        print("❌ Failed to start enterprise frontend")

if __name__ == "__main__":
    main()
