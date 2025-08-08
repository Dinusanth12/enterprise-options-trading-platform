#!/usr/bin/env python3
"""
Simple Backend Launcher for Options Simulator Pro.

This script starts the FastAPI backend server with proper error handling.
"""

import subprocess
import sys
import time
import requests
from pathlib import Path

def check_port_available(port: int) -> bool:
    """Check if a port is available."""
    import socket
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('localhost', port))
            return True
    except OSError:
        return False

def kill_process_on_port(port: int):
    """Kill any process using the specified port."""
    try:
        if sys.platform == "win32":
            # Windows
            result = subprocess.run(
                f'netstat -ano | findstr :{port}',
                shell=True, capture_output=True, text=True
            )
            if result.stdout:
                for line in result.stdout.split('\n'):
                    if f':{port}' in line and 'LISTENING' in line:
                        parts = line.split()
                        if len(parts) >= 5:
                            pid = parts[-1]
                            subprocess.run(f'taskkill /PID {pid} /F', shell=True)
        else:
            # Unix-like systems
            result = subprocess.run(
                f'lsof -ti:{port}',
                shell=True, capture_output=True, text=True
            )
            if result.stdout:
                pids = result.stdout.strip().split('\n')
                for pid in pids:
                    if pid:
                        subprocess.run(f'kill -9 {pid}', shell=True)
    except Exception as e:
        print(f"Warning: Could not kill process on port {port}: {e}")

def start_backend():
    """Start the backend server."""
    print("🚀 Starting Options Simulator Pro Backend...")
    print("=" * 50)
    
    # Check if backend file exists
    backend_file = Path("run_backend.py")
    if not backend_file.exists():
        print("❌ Error: run_backend.py not found!")
        print("💡 Make sure you're in the correct directory.")
        return False
    
    # Check port availability
    port = 8000
    if not check_port_available(port):
        print(f"⚠️  Port {port} is in use. Attempting to kill existing process...")
        kill_process_on_port(port)
        time.sleep(2)
    
    try:
        print(f"🌐 Starting server on http://localhost:{port}")
        print("📚 API Documentation: http://localhost:8000/docs")
        print("🔄 Press Ctrl+C to stop the server")
        print("-" * 50)
        
        # Start the backend
        process = subprocess.Popen([sys.executable, "run_backend.py"])
        
        # Wait a moment for server to start
        time.sleep(3)
        
        # Check if server is running
        try:
            response = requests.get(f"http://localhost:{port}/health", timeout=5)
            if response.status_code == 200:
                print("✅ Backend server is running successfully!")
                print(f"🔗 Health check: http://localhost:{port}/health")
                print(f"📖 API docs: http://localhost:{port}/docs")
                return process
            else:
                print("⚠️  Server started but health check failed")
                return process
        except requests.exceptions.RequestException:
            print("⚠️  Server started but health check failed")
            return process
            
    except KeyboardInterrupt:
        print("\n🛑 Backend server stopped by user")
        return None
    except Exception as e:
        print(f"❌ Failed to start backend: {e}")
        return None

if __name__ == "__main__":
    process = start_backend()
    if process:
        try:
            process.wait()
        except KeyboardInterrupt:
            print("\n🛑 Stopping backend server...")
            process.terminate()
            process.wait()
            print("✅ Backend server stopped")
