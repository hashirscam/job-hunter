import os
import logging
from flow import create_job_scraping_flow, create_developer_jobs_only_flow, create_project_ads_only_flow

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """Main function to run the job scraping flow."""
    
    # Check for required API key
    if not os.getenv("GEMINI_API_KEY"):
        logger.warning("GEMINI_API_KEY not found. Some features may not work properly.")
        logger.info("Please set your GEMINI_API_KEY environment variable.")
    
    # Initialize shared store with scraping configuration
    shared = {
        "platforms": ["linkedin", "indeed", "upwork", "freelancer"],
        "scraping_config": {
            "keywords": "developer",  # You can change this to "python developer", "web developer", etc.
            "location": "",  # Leave empty for remote jobs, or specify like "San Francisco, CA"
            "max_jobs_per_platform": 50,  # Adjust based on your needs
            "delay_between_requests": 2,  # Seconds between requests to avoid rate limiting
            "user_agents": [
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
            ]
        },
        "developer_jobs": [],
        "project_ads": [],
        "results": {
            "developer_jobs": [],
            "project_ads": [],
            "scraping_stats": {}
        }
    }
    
    print("🚀 Starting Job Hunter - Developer & Project Ads Scraper")
    print("=" * 60)
    
    # Ask user what they want to scrape
    print("\nWhat would you like to scrape?")
    print("1. Both developer jobs and project ads (200 each)")
    print("2. Only developer jobs (200)")
    print("3. Only project ads (200)")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    try:
        if choice == "1":
            print("\n📊 Scraping both developer jobs and project ads...")
            flow = create_job_scraping_flow()
        elif choice == "2":
            print("\n💼 Scraping developer jobs only...")
            flow = create_developer_jobs_only_flow()
        elif choice == "3":
            print("\n🔧 Scraping project ads only...")
            flow = create_project_ads_only_flow()
        else:
            print("Invalid choice. Defaulting to both developer jobs and project ads.")
            flow = create_job_scraping_flow()
        
        # Run the scraping flow
        print("\n⏳ Starting scraping process...")
        flow.run(shared)
        
        # Display results
        print("\n✅ Scraping completed successfully!")
        print("=" * 60)
        
        # Show summary
        if "final_summary" in shared:
            summary = shared["final_summary"]
            print(f"📈 Summary:")
            print(f"   • Developer jobs scraped: {summary.get('total_developer_jobs', 0)}")
            print(f"   • Project ads scraped: {summary.get('total_project_ads', 0)}")
            print(f"   • Total items: {summary.get('total_developer_jobs', 0) + summary.get('total_project_ads', 0)}")
            
            print(f"\n📁 Files generated:")
            for filename in summary.get('files_generated', []):
                print(f"   • {filename}")
        
        # Show validation stats if available
        if "validation_stats" in shared:
            validation_stats = shared["validation_stats"]
            print(f"\n🔍 Data Quality:")
            
            if "developer_jobs" in validation_stats:
                job_stats = validation_stats["developer_jobs"]
                print(f"   • Developer jobs: {job_stats.get('valid_count', 0)}/{job_stats.get('total_count', 0)} valid "
                      f"({job_stats.get('validity_rate', 0):.1%})")
            
            if "project_ads" in validation_stats:
                project_stats = validation_stats["project_ads"]
                print(f"   • Project ads: {project_stats.get('valid_count', 0)}/{project_stats.get('total_count', 0)} valid "
                      f"({project_stats.get('validity_rate', 0):.1%})")
        
        print("\n🎉 All done! Check the generated files for your scraped data.")
        
    except KeyboardInterrupt:
        print("\n\n⏹️  Scraping interrupted by user.")
    except Exception as e:
        logger.error(f"An error occurred during scraping: {e}")
        print(f"\n❌ Error: {e}")
        print("Please check the logs for more details.")

def run_quick_test():
    """Run a quick test with minimal data."""
    print("🧪 Running quick test with 5 items per platform...")
    
    shared = {
        "platforms": ["linkedin", "indeed", "upwork", "freelancer"],
        "scraping_config": {
            "keywords": "developer",
            "location": "",
            "max_jobs_per_platform": 5,  # Small number for testing
            "delay_between_requests": 1,
        },
        "developer_jobs": [],
        "project_ads": [],
        "results": {
            "developer_jobs": [],
            "project_ads": [],
            "scraping_stats": {}
        }
    }
    
    flow = create_job_scraping_flow()
    flow.run(shared)
    
    print("✅ Quick test completed!")
    return shared

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        run_quick_test()
    else:
        main()
