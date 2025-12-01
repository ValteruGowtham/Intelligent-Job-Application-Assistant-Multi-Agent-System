"""
Setup and installation script for Intelligent Job Application Assistant
"""
import subprocess
import sys
import os


def print_step(step, message):
    """Print formatted step message"""
    print(f"\n{'='*70}")
    print(f"STEP {step}: {message}")
    print(f"{'='*70}\n")


def run_command(cmd, description):
    """Run a command and handle errors"""
    print(f"Running: {description}")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {description} completed")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed")
        print(f"Error: {e.stderr}")
        return False


def main():
    """Main setup function"""
    print("""
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║      Intelligent Job Application Assistant - Setup               ║
    ║                  Multi-Agent System                              ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝
    """)
    
    # Step 1: Check Python version
    print_step(1, "Checking Python version")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("✗ Python 3.8 or higher is required")
        sys.exit(1)
    print("✓ Python version is compatible")
    
    # Step 2: Create virtual environment
    print_step(2, "Creating virtual environment")
    if not os.path.exists("venv"):
        run_command(f"{sys.executable} -m venv venv", "Create virtual environment")
    else:
        print("✓ Virtual environment already exists")
    
    # Step 3: Determine pip path
    print_step(3, "Installing dependencies")
    if sys.platform == "win32":
        pip_path = "venv\\Scripts\\pip.exe"
        python_path = "venv\\Scripts\\python.exe"
    else:
        pip_path = "venv/bin/pip"
        python_path = "venv/bin/python"
    
    # Step 4: Upgrade pip
    run_command(f"{pip_path} install --upgrade pip", "Upgrade pip")
    
    # Step 5: Install requirements
    run_command(f"{pip_path} install -r requirements.txt", "Install dependencies")
    
    # Step 6: Check for API key
    print_step(4, "Checking environment configuration")
    if not os.path.exists(".env"):
        print("⚠ .env file not found, creating from template...")
        with open(".env.example", "r") as src, open(".env", "w") as dst:
            dst.write(src.read())
    
    # Read .env and check for API key
    with open(".env", "r") as f:
        env_content = f.read()
        if "OPENAI_API_KEY=" in env_content and len(env_content.split("OPENAI_API_KEY=")[1].strip()) > 0:
            print("✓ OpenAI API key found in .env")
        else:
            print("\n⚠ WARNING: OpenAI API key not set in .env file")
            print("Please edit .env and add your OpenAI API key:")
            print("OPENAI_API_KEY=sk-your-key-here")
    
    # Step 7: Create output directories
    print_step(5, "Creating output directories")
    os.makedirs("output", exist_ok=True)
    os.makedirs("workspace", exist_ok=True)
    print("✓ Output directories created")
    
    # Final message
    print("\n" + "="*70)
    print("✅ SETUP COMPLETE!")
    print("="*70)
    print("\nNext steps:")
    print("1. Activate the virtual environment:")
    if sys.platform == "win32":
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("\n2. Add your OpenAI API key to .env file")
    print("\n3. Run the system:")
    print('   python main.py')
    print("\nFor more information, see README.md")
    print("\n🎉 Happy job hunting!")


if __name__ == "__main__":
    main()
