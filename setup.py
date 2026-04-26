#!/usr/bin/env python3
"""
Setup script for Smart AI Shopping Assistant
Automates installation and model downloads
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run shell command with error handling"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def install_dependencies():
    """Install Python dependencies"""
    return run_command("pip install -r requirements.txt", "Installing Python dependencies")

def check_ollama():
    """Check if Ollama is installed"""
    try:
        subprocess.run("ollama --version", shell=True, check=True, capture_output=True)
        print("✅ Ollama is installed")
        return True
    except subprocess.CalledProcessError:
        print("❌ Ollama not found. Please install from https://ollama.ai/download")
        return False

def download_models():
    """Download required Ollama models"""
    models = [
        "hf.co/CompendiumLabs/bge-base-en-v1.5-gguf",
        "hf.co/bartowski/Llama-3.2-1B-instruct-GGUF"
    ]
    
    for model in models:
        if not run_command(f"ollama pull {model}", f"Downloading {model}"):
            return False
    return True

def create_directories():
    """Create necessary directories"""
    directories = ["known_faces"]
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✅ Created directory: {directory}")
        else:
            print(f"✅ Directory exists: {directory}")

def main():
    """Main setup process"""
    print("🚀 Smart AI Shopping Assistant Setup")
    print("="*50)
    
    # Check requirements
    if not check_python_version():
        return False
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Check Ollama
    if not check_ollama():
        print("\n📋 Manual step required:")
        print("   1. Install Ollama from https://ollama.ai/download")
        print("   2. Run this setup script again")
        return False
    
    # Download models
    if not download_models():
        return False
    
    # Create directories
    create_directories()
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("   1. Add customer photos to known_faces/ directory")
    print("   2. Run 'python demo.py' for a quick demo")
    print("   3. Run 'python ai_system.py' for full camera experience")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)