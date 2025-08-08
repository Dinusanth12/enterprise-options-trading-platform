#!/usr/bin/env python3
"""
Simple Launcher for Enterprise Options Trading Platform
Easy-to-use script for starting the application.
"""

import subprocess
import sys
import time
import os
import signal
import threading
from pathlib import Path

def print_banner():
    """Print the application banner."""
    print("=" * 80)
    print("🏦 ENTERPRISE OPTIONS TRADING PLATFORM")
    print("=" * 80)
    print("🚀 Professional Grade Trading & Analytics")
    print("📊 Real-time Market Data & Risk Management")
    print("🎯 Institutional Trading Tools")
    print("⚡ High-Performance Architecture")
    print("=" * 80)
    print("🕐 Starting at:", time.strftime("%Y-%m-%d %H:%M:%S"))
    print("=" * 80)

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    print("✅ Python version:", sys.version.split()[0])
    return True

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
            print(f"✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} - MISSING")
    
    # Special check for scikit-learn
    try:
        import sklearn
        print("✅ scikit-learn")
    except ImportError:
        missing_packages.append('scikit-learn')
        print("❌ scikit-learn - MISSING")
    
    if missing_packages:
        print("\n📦 Missing packages detected!")
        print("   Please install missing packages with:")
        print("   pip install " + " ".join(missing_packages))
        return False
    
    print("\n✅ All dependencies are installed")
    return True

def kill_process_on_port(port):
    """Kill any process using the specified port."""
    try:
        # Find process using the port
        result = subprocess.run(
            f'netstat -ano | findstr :{port}',
            shell=True, capture_output=True, text=True
        )
        
        if result.stdout:
            lines = result.stdout.strip().split('\n')
            for line in lines:
                if 'LISTENING' in line:
                    parts = line.split()
                    if len(parts) >= 5:
                        pid = parts[-1]
                        try:
                            subprocess.run(f'taskkill /PID {pid} /F', shell=True)
                            print(f"🔄 Killed process on port {port}")
                        except:
                            pass
    except:
        pass

def start_backend():
    """Start the backend server."""
    print("\n🚀 Starting Backend Server...")
    print("   API URL: http://localhost:8000")
    print("   Docs: http://localhost:8000/docs")
    
    try:
        # Kill any existing process on port 8000
        kill_process_on_port(8000)
        
        # Start backend
        backend_process = subprocess.Popen(
            [sys.executable, "run_backend.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait a moment for backend to start
        time.sleep(3)
        
        # Check if backend is running
        try:
            import requests
            response = requests.get("http://localhost:8000/health", timeout=5)
            if response.status_code == 200:
                print("✅ Backend server is running")
                return backend_process
            else:
                print("❌ Backend server failed to start")
                return None
        except:
            print("❌ Backend server failed to start")
            return None
            
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return None

def start_frontend():
    """Start the frontend server."""
    print("\n🎨 Starting Frontend Server...")
    print("   URL: http://localhost:8501")
    
    try:
        # Kill any existing process on port 8501
        kill_process_on_port(8501)
        
        # Start frontend
        frontend_process = subprocess.Popen(
            [sys.executable, "run_enterprise_frontend.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait a moment for frontend to start
        time.sleep(5)
        
        # Check if frontend is running
        try:
            import requests
            response = requests.get("http://localhost:8501", timeout=5)
            if response.status_code == 200:
                print("✅ Frontend server is running")
                return frontend_process
            else:
                print("❌ Frontend server failed to start")
                return None
        except:
            print("❌ Frontend server failed to start")
            return None
            
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")
        return None

def open_browser():
    """Open the application in the default browser."""
    import webbrowser
    print("\n🌐 Opening application in browser...")
    webbrowser.open("http://localhost:8501")

def main():
    """Main launcher function."""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        input("\nPress Enter to exit...")
        return
    
    # Check dependencies
    if not check_dependencies():
        input("\nPress Enter to exit...")
        return
    
    print("\n🚀 Starting Enterprise Options Trading Platform...")
    
    # Start backend
    backend_process = start_backend()
    if not backend_process:
        print("❌ Failed to start backend. Exiting...")
        input("Press Enter to exit...")
        return
    
    # Start frontend
    frontend_process = start_frontend()
    if not frontend_process:
        print("❌ Failed to start frontend. Exiting...")
        backend_process.terminate()
        input("Press Enter to exit...")
        return
    
    # Open browser
    open_browser()
    
    print("\n" + "=" * 80)
    print("🎉 APPLICATION STARTED SUCCESSFULLY!")
    print("=" * 80)
    print("📊 Frontend: http://localhost:8501")
    print("🔧 Backend:  http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/docs")
    print("=" * 80)
    print("💡 Press Ctrl+C to stop the application")
    print("=" * 80)
    
    try:
        # Keep the application running
        while True:
            time.sleep(1)
            
            # Check if processes are still running
            if backend_process.poll() is not None:
                print("❌ Backend process stopped unexpectedly")
                break
                
            if frontend_process.poll() is not None:
                print("❌ Frontend process stopped unexpectedly")
                break
                
    except KeyboardInterrupt:
        print("\n🛑 Stopping application...")
        
        # Terminate processes
        if backend_process:
            backend_process.terminate()
        if frontend_process:
            frontend_process.terminate()
        
        print("✅ Application stopped")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
