"""
Demo script to test the AutoGen Research Institute with a simple example
This is a minimal version for testing without running the full pipeline
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def check_setup():
    """Check if the setup is complete"""
    print("🔍 Checking AutoGen Research Institute setup...\n")
    
    # Check Python packages
    try:
        import autogen
        print("✓ pyautogen installed")
    except ImportError:
        print("✗ pyautogen not installed - run: pip install -r requirements.txt")
        return False
    
    try:
        import openai
        print("✓ openai installed")
    except ImportError:
        print("✗ openai not installed - run: pip install -r requirements.txt")
        return False
    
    # Check API key
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key and len(api_key) > 20:
        print(f"✓ OpenAI API key found ({api_key[:7]}...{api_key[-4:]})")
    else:
        print("✗ OpenAI API key not found or invalid")
        print("  Please edit .env and add: OPENAI_API_KEY=sk-your-key-here")
        return False
    
    # Check directories
    if os.path.exists("output"):
        print("✓ Output directory exists")
    else:
        print("✗ Output directory missing")
        return False
    
    print("\n✅ All checks passed! System is ready to run.")
    return True


def test_simple_agent():
    """Test a simple agent conversation"""
    print("\n🧪 Testing simple agent conversation...\n")
    
    import autogen
    from config import LLM_CONFIG
    
    # Create a simple assistant
    assistant = autogen.AssistantAgent(
        name="TestAssistant",
        system_message="You are a helpful AI research assistant.",
        llm_config=LLM_CONFIG,
    )
    
    # Create user proxy
    user_proxy = autogen.UserProxyAgent(
        name="User",
        human_input_mode="NEVER",
        max_consecutive_auto_reply=1,
        code_execution_config=False,
    )
    
    # Test conversation
    print("Starting test conversation...")
    user_proxy.initiate_chat(
        assistant,
        message="Hello! Can you briefly explain what AutoGen is in one sentence?",
    )
    
    print("\n✅ Test completed successfully!")
    print("\nYou're ready to run the full research pipeline:")
    print('   python main.py "Your research idea here"')


if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║           AutoGen Research Institute - Demo Test                 ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝
    """)
    
    if check_setup():
        print("\n" + "="*70)
        response = input("Run a simple test conversation? (y/n): ").strip().lower()
        if response == 'y':
            try:
                test_simple_agent()
            except Exception as e:
                print(f"\n❌ Test failed: {e}")
                print("\nPlease check your setup and try again.")
        else:
            print("\nSkipping test. You can run the full pipeline with:")
            print('   python main.py "Your research idea"')
    else:
        print("\n❌ Setup incomplete. Please fix the issues above and try again.")
