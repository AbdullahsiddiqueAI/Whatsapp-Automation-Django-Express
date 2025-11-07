#!/usr/bin/env python3
"""
Startup script for both Django and Node.js servers
"""

import subprocess
import sys
import os
import time
import signal
import threading
from pathlib import Path


class ServerManager:
    def __init__(self):
        self.processes = []
        self.running = True

    def start_django_server(self):
        """Start Django development server"""
        print("🚀 Starting Django server...")
        try:
            django_process = subprocess.Popen(
                ["python", "manage.py", "runserver"],
                cwd="backend",
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            self.processes.append(("Django", django_process))
            print("✅ Django server started")
            return django_process
        except Exception as e:
            print(f"❌ Failed to start Django server: {e}")
            return None

    def start_node_server(self):
        """Start Node.js WhatsApp bot"""
        print("🤖 Starting Node.js WhatsApp bot...")
        try:
            # Check if node_modules exists
            node_modules_path = Path("Node/node_modules")
            if not node_modules_path.exists():
                print("📦 Installing Node.js dependencies...")
                subprocess.run(["npm", "install"], cwd="Node", check=True)

            node_process = subprocess.Popen(
                ["npm", "start"],
                cwd="Node",
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            self.processes.append(("Node.js", node_process))
            print("✅ Node.js bot started")
            return node_process
        except Exception as e:
            print(f"❌ Failed to start Node.js bot: {e}")
            return None

    def check_dependencies(self):
        """Check if all dependencies are installed"""
        print("🔍 Checking dependencies...")

        # Check Django
        try:
            subprocess.run(["python", "-c", "import django"], check=True)
            print("✅ Django is installed")
        except:
            print(
                "❌ Django not found. Please install: pip install -r backend/requirements.txt"
            )
            return False

        # Check Node.js
        try:
            subprocess.run(["node", "--version"], check=True)
            print("✅ Node.js is installed")
        except:
            print(
                "❌ Node.js not found. Please install Node.js from https://nodejs.org/"
            )
            return False

        # Check npm
        try:
            subprocess.run(["npm", "--version"], check=True)
            print("✅ npm is installed")
        except:
            print("❌ npm not found. Please install npm")
            return False

        return True

    def setup_environment(self):
        """Setup environment files if they don't exist"""
        print("⚙️  Setting up environment...")

        # Create Node.js .env file if it doesn't exist
        node_env_path = Path("Node/.env")
        if not node_env_path.exists():
            print("📝 Creating Node.js .env file...")
            with open(node_env_path, "w") as f:
                f.write("DJANGO_API_URL=http://127.0.0.1:8000/api\n")
                f.write("ENABLE_AUTO_PROCESSING=false\n")
            print("✅ Node.js .env file created")

        # Check Django .env file
        django_env_path = Path("backend/.env")
        if not django_env_path.exists():
            print(
                "⚠️  Django .env file not found. Please create it with your OpenAI API key:"
            )
            print("   cd backend")
            print("   echo 'OPENAI_API_KEY=your_api_key_here' > .env")

    def monitor_processes(self):
        """Monitor running processes"""
        while self.running:
            for name, process in self.processes:
                if process.poll() is not None:
                    print(f"❌ {name} server stopped unexpectedly")
                    self.running = False
                    break
            time.sleep(1)

    def stop_all(self):
        """Stop all running processes"""
        print("\n🛑 Stopping all servers...")
        self.running = False

        for name, process in self.processes:
            try:
                process.terminate()
                process.wait(timeout=5)
                print(f"✅ {name} server stopped")
            except subprocess.TimeoutExpired:
                process.kill()
                print(f"⚠️  {name} server force killed")
            except Exception as e:
                print(f"❌ Error stopping {name} server: {e}")

    def run(self):
        """Main run method"""
        print("🎯 WhatsApp Rishta Bot - Server Manager")
        print("=" * 50)

        # Check dependencies
        if not self.check_dependencies():
            sys.exit(1)

        # Setup environment
        self.setup_environment()

        # Start servers
        django_process = self.start_django_server()
        if not django_process:
            sys.exit(1)

        # Wait a bit for Django to start
        time.sleep(3)

        node_process = self.start_node_server()
        if not node_process:
            django_process.terminate()
            sys.exit(1)

        print("\n🎉 Both servers are running!")
        print("📱 Scan the QR code to connect WhatsApp")
        print("💡 Use /help in WhatsApp to see available commands")
        print("\nPress Ctrl+C to stop all servers")

        # Start monitoring in a separate thread
        monitor_thread = threading.Thread(target=self.monitor_processes)
        monitor_thread.daemon = True
        monitor_thread.start()

        # Handle Ctrl+C
        def signal_handler(sig, frame):
            self.stop_all()
            sys.exit(0)

        signal.signal(signal.SIGINT, signal_handler)

        # Keep main thread alive
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop_all()


if __name__ == "__main__":
    manager = ServerManager()
    manager.run()
