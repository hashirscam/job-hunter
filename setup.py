#!/usr/bin/env python3
"""
Setup script for Job Hunter scraper.

This script helps you set up the environment and configure the scraper.
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required.")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_dependencies():
    """Install required dependencies."""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def setup_api_key():
    """Help user set up API key."""
    print("\n🔑 Setting up API key...")
    
    # Check if API key is already set
    if os.getenv("GEMINI_API_KEY"):
        print("✅ GEMINI_API_KEY is already set!")
        return True
    
    print("You need a Google Gemini API key for AI-powered data processing.")
    print("Get your API key from: https://makersuite.google.com/app/apikey")
    
    api_key = input("\nEnter your GEMINI_API_KEY (or press Enter to skip): ").strip()
    
    if not api_key:
        print("⚠️  Skipping API key setup. You can set it later with:")
        print("   export GEMINI_API_KEY=your_key_here")
        return False
    
    # Try to set the API key for current session
    os.environ["GEMINI_API_KEY"] = api_key
    
    # Create a .env file for future use
    env_file = Path(".env")
    with open(env_file, "w") as f:
        f.write(f"GEMINI_API_KEY={api_key}\n")
    
    print("✅ API key set for current session and saved to .env file")
    return True

def create_sample_config():
    """Create a sample configuration file."""
    print("\n⚙️  Creating sample configuration...")
    
    sample_config = {
        "platforms": ["linkedin", "indeed", "upwork", "freelancer"],
        "scraping_config": {
            "keywords": "developer",
            "location": "",
            "max_jobs_per_platform": 50,
            "delay_between_requests": 2,
            "enable_ai_cleaning": True
        },
        "output_config": {
            "save_json": True,
            "save_csv": True,
            "save_summary": True
        }
    }
    
    config_file = Path("sample_config.json")
    with open(config_file, "w") as f:
        json.dump(sample_config, f, indent=2)
    
    print(f"✅ Sample configuration saved to {config_file}")
    return True

def run_test():
    """Run a quick test to verify everything works."""
    print("\n🧪 Running quick test...")
    
    try:
        # Import the main modules to check for errors
        from flow import create_job_scraping_flow
        from utils.web_scraper import WebScraper
        from utils.data_parser import DataParser
        from utils.data_validator import DataValidator
        
        print("✅ All modules imported successfully!")
        
        # Test basic functionality
        scraper = WebScraper()
        parser = DataParser()
        validator = DataValidator()
        
        print("✅ Core components initialized successfully!")
        
        # Test API key if available
        if os.getenv("GEMINI_API_KEY"):
            try:
                from utils.call_llm import call_llm
                response = call_llm("Hello, this is a test.")
                print("✅ API key is working!")
            except Exception as e:
                print(f"⚠️  API key test failed: {e}")
        else:
            print("⚠️  No API key set - some features may not work")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def show_usage_instructions():
    """Show usage instructions."""
    print("\n🚀 Setup Complete! Here's how to use Job Hunter:")
    print("=" * 60)
    
    print("\n1. Basic Usage:")
    print("   python main.py")
    
    print("\n2. Quick Test (5 items per platform):")
    print("   python main.py test")
    
    print("\n3. Run Examples:")
    print("   python example_usage.py")
    
    print("\n4. Customize Configuration:")
    print("   Edit config.py to change keywords, locations, etc.")
    
    print("\n5. Set API Key (if not done during setup):")
    print("   export GEMINI_API_KEY=your_key_here")
    
    print("\n📁 Output Files:")
    print("   • developer_jobs_YYYYMMDD_HHMMSS.json")
    print("   • project_ads_YYYYMMDD_HHMMSS.json")
    print("   • all_jobs_YYYYMMDD_HHMMSS.csv")
    print("   • scraping_summary_YYYYMMDD_HHMMSS.json")
    
    print("\n💡 Tips:")
    print("   • Start with 'python main.py test' to verify everything works")
    print("   • Adjust max_jobs_per_platform in config.py for more/fewer results")
    print("   • Change keywords to search for specific technologies")
    print("   • Set location to target specific geographic areas")
    
    print("\n🔗 Useful Links:")
    print("   • Get Gemini API key: https://makersuite.google.com/app/apikey")
    print("   • PocketFlow docs: https://the-pocket.github.io/PocketFlow/")
    print("   • Report issues: Create an issue in the repository")

def main():
    """Main setup function."""
    print("🛠️  Job Hunter Setup")
    print("=" * 40)
    
    success = True
    
    # Check Python version
    if not check_python_version():
        success = False
    
    # Install dependencies
    if success and not install_dependencies():
        success = False
    
    # Setup API key
    if success:
        setup_api_key()
    
    # Create sample config
    if success:
        create_sample_config()
    
    # Run test
    if success:
        if not run_test():
            print("⚠️  Some tests failed, but you can still try running the scraper")
    
    # Show usage instructions
    show_usage_instructions()
    
    if success:
        print("\n🎉 Setup completed successfully!")
    else:
        print("\n⚠️  Setup completed with some issues. Check the messages above.")
    
    return success

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  Setup interrupted by user.")
    except Exception as e:
        print(f"\n❌ Setup failed with error: {e}")
        sys.exit(1)
