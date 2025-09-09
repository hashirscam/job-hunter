"""
Configuration file for Job Hunter scraper.

Customize your scraping parameters here.
"""

# Platform Configuration
PLATFORMS = {
    "developer_platforms": ["linkedin", "indeed"],
    "project_platforms": ["upwork", "freelancer"],
    "all_platforms": ["linkedin", "indeed", "upwork", "freelancer"]
}

# Scraping Configuration
SCRAPING_CONFIG = {
    # Search parameters
    "keywords": "developer",  # Change to "python developer", "web developer", etc.
    "location": "",  # Leave empty for remote, or specify like "San Francisco, CA"
    
    # Quantity settings
    "max_jobs_per_platform": 50,  # Adjust based on your needs (50 = 200 total for 4 platforms)
    "target_total_jobs": 200,  # Target total developer jobs
    "target_total_projects": 200,  # Target total project ads
    
    # Rate limiting
    "delay_between_requests": 2,  # Seconds between requests
    "max_retries": 3,  # Max retries for failed requests
    
    # Data processing
    "enable_ai_cleaning": True,  # Use AI for data cleaning and validation
    "min_description_length": 50,  # Minimum description length to keep
    "max_description_length": 2000,  # Maximum description length
    
    # Output settings
    "save_json": True,  # Save individual JSON files
    "save_csv": True,  # Save combined CSV file
    "save_summary": True,  # Save summary report
    "include_raw_data": False,  # Include raw scraped data in output
}

# User Agent Configuration
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:89.0) Gecko/20100101 Firefox/89.0"
]

# Rate Limiting Configuration
RATE_LIMITS = {
    "linkedin": {"requests_per_hour": 100, "delay_seconds": 3.0},
    "indeed": {"requests_per_hour": 200, "delay_seconds": 2.0},
    "upwork": {"requests_per_hour": 150, "delay_seconds": 2.5},
    "freelancer": {"requests_per_hour": 200, "delay_seconds": 2.0},
    "default": {"requests_per_hour": 100, "delay_seconds": 1.5}
}

# Data Validation Rules
VALIDATION_RULES = {
    "required_fields_job": ["title", "company", "platform", "url"],
    "required_fields_project": ["title", "client", "platform", "url"],
    "min_title_length": 3,
    "min_company_length": 2,
    "valid_platforms": ["linkedin", "indeed", "upwork", "freelancer"],
    "valid_job_types": ["full-time", "part-time", "contract", "freelance", "internship"],
    "valid_experience_levels": ["junior", "mid", "senior", "unknown"]
}

# Output File Configuration
OUTPUT_CONFIG = {
    "timestamp_format": "%Y%m%d_%H%M%S",
    "json_indent": 2,
    "csv_encoding": "utf-8",
    "include_metadata": True,
    "compress_large_files": False  # Set to True for files > 10MB
}

# Logging Configuration
LOGGING_CONFIG = {
    "level": "INFO",  # DEBUG, INFO, WARNING, ERROR
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "log_to_file": True,
    "log_file": "job_hunter.log",
    "max_log_size": 10 * 1024 * 1024,  # 10MB
    "backup_count": 5
}

# API Configuration
API_CONFIG = {
    "gemini_model": "gemini-2.5-flash",
    "gemini_api_key_env": "GEMINI_API_KEY",
    "timeout_seconds": 30,
    "max_retries": 3
}

# Preset Configurations
PRESETS = {
    "quick_test": {
        "max_jobs_per_platform": 5,
        "delay_between_requests": 1,
        "platforms": ["linkedin", "indeed"]
    },
    "comprehensive": {
        "max_jobs_per_platform": 100,
        "delay_between_requests": 3,
        "platforms": ["linkedin", "indeed", "upwork", "freelancer"]
    },
    "remote_only": {
        "keywords": "remote developer",
        "location": "",
        "max_jobs_per_platform": 50,
        "platforms": ["linkedin", "indeed"]
    },
    "freelance_only": {
        "keywords": "web development",
        "max_jobs_per_platform": 50,
        "platforms": ["upwork", "freelancer"]
    }
}

def get_config(preset=None):
    """
    Get configuration with optional preset.
    
    Args:
        preset (str): Preset name from PRESETS dict
        
    Returns:
        dict: Configuration dictionary
    """
    config = {
        "platforms": PLATFORMS["all_platforms"],
        "scraping_config": SCRAPING_CONFIG.copy(),
        "user_agents": USER_AGENTS.copy(),
        "rate_limits": RATE_LIMITS.copy(),
        "validation_rules": VALIDATION_RULES.copy(),
        "output_config": OUTPUT_CONFIG.copy(),
        "logging_config": LOGGING_CONFIG.copy(),
        "api_config": API_CONFIG.copy()
    }
    
    if preset and preset in PRESETS:
        preset_config = PRESETS[preset]
        
        # Apply preset overrides
        if "platforms" in preset_config:
            config["platforms"] = preset_config["platforms"]
        
        if "scraping_config" not in config:
            config["scraping_config"] = SCRAPING_CONFIG.copy()
        
        for key, value in preset_config.items():
            if key != "platforms":
                config["scraping_config"][key] = value
    
    return config

def print_config_summary(config):
    """Print a summary of the current configuration."""
    print("📋 Current Configuration:")
    print(f"   • Platforms: {config['platforms']}")
    print(f"   • Keywords: {config['scraping_config']['keywords']}")
    print(f"   • Location: {config['scraping_config']['location'] or 'Remote'}")
    print(f"   • Max per platform: {config['scraping_config']['max_jobs_per_platform']}")
    print(f"   • Delay between requests: {config['scraping_config']['delay_between_requests']}s")
    print(f"   • AI cleaning: {'Enabled' if config['scraping_config']['enable_ai_cleaning'] else 'Disabled'}")

if __name__ == "__main__":
    # Example usage
    print("🔧 Job Hunter Configuration")
    print("=" * 40)
    
    # Show default config
    default_config = get_config()
    print_config_summary(default_config)
    
    print("\n📦 Available Presets:")
    for preset_name, preset_config in PRESETS.items():
        print(f"   • {preset_name}: {preset_config}")
    
    print("\n💡 To use a preset:")
    print("   config = get_config('quick_test')")
    print("   # Then use config in your scraping flow")
