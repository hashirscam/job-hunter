#!/usr/bin/env python3
"""
Example usage of the Job Hunter scraper.

This script demonstrates how to use the job scraping functionality
with different configurations and options.
"""

import os
import json
from flow import create_job_scraping_flow, create_developer_jobs_only_flow, create_project_ads_only_flow

def example_basic_scraping():
    """Example: Basic scraping with default settings."""
    print("🔍 Example 1: Basic scraping with default settings")
    print("-" * 50)
    
    # Set up shared store with basic configuration
    shared = {
        "platforms": ["linkedin", "indeed", "upwork", "freelancer"],
        "scraping_config": {
            "keywords": "python developer",
            "location": "San Francisco, CA",
            "max_jobs_per_platform": 10,  # Small number for example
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
    
    # Create and run the flow
    flow = create_job_scraping_flow()
    flow.run(shared)
    
    # Display results
    print(f"✅ Scraped {len(shared.get('validated_developer_jobs', []))} developer jobs")
    print(f"✅ Scraped {len(shared.get('validated_project_ads', []))} project ads")
    
    return shared

def example_remote_jobs_only():
    """Example: Scraping only remote jobs."""
    print("\n🌍 Example 2: Remote jobs only")
    print("-" * 50)
    
    shared = {
        "platforms": ["linkedin", "indeed"],
        "scraping_config": {
            "keywords": "remote developer",
            "location": "",  # Empty for remote jobs
            "max_jobs_per_platform": 5,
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
    
    # Use developer jobs only flow
    flow = create_developer_jobs_only_flow()
    flow.run(shared)
    
    print(f"✅ Scraped {len(shared.get('validated_developer_jobs', []))} remote developer jobs")
    
    return shared

def example_freelance_projects():
    """Example: Scraping only freelance projects."""
    print("\n💼 Example 3: Freelance projects only")
    print("-" * 50)
    
    shared = {
        "platforms": ["upwork", "freelancer"],
        "scraping_config": {
            "keywords": "web development",
            "location": "",
            "max_jobs_per_platform": 5,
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
    
    # Use project ads only flow
    flow = create_project_ads_only_flow()
    flow.run(shared)
    
    print(f"✅ Scraped {len(shared.get('validated_project_ads', []))} freelance projects")
    
    return shared

def example_custom_keywords():
    """Example: Using custom keywords for specific technologies."""
    print("\n⚡ Example 4: Custom keywords for specific technologies")
    print("-" * 50)
    
    # Different keyword combinations
    keyword_combinations = [
        "react developer",
        "machine learning engineer", 
        "devops engineer",
        "full stack developer"
    ]
    
    all_results = []
    
    for keywords in keyword_combinations:
        print(f"🔍 Searching for: {keywords}")
        
        shared = {
            "platforms": ["linkedin", "indeed"],
            "scraping_config": {
                "keywords": keywords,
                "location": "",
                "max_jobs_per_platform": 3,  # Very small for example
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
        
        flow = create_developer_jobs_only_flow()
        flow.run(shared)
        
        jobs = shared.get('validated_developer_jobs', [])
        print(f"   Found {len(jobs)} jobs for '{keywords}'")
        
        all_results.extend(jobs)
    
    print(f"\n✅ Total jobs found across all keywords: {len(all_results)}")
    
    return all_results

def example_data_analysis():
    """Example: Analyzing scraped data."""
    print("\n📊 Example 5: Data analysis")
    print("-" * 50)
    
    # First scrape some data
    shared = {
        "platforms": ["linkedin", "indeed"],
        "scraping_config": {
            "keywords": "developer",
            "location": "",
            "max_jobs_per_platform": 5,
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
    
    flow = create_developer_jobs_only_flow()
    flow.run(shared)
    
    jobs = shared.get('validated_developer_jobs', [])
    
    if jobs:
        # Analyze the data
        print("📈 Analysis Results:")
        
        # Count by platform
        platform_counts = {}
        for job in jobs:
            platform = job.get('platform', 'unknown')
            platform_counts[platform] = platform_counts.get(platform, 0) + 1
        
        print(f"   • Jobs by platform: {platform_counts}")
        
        # Count by experience level
        exp_counts = {}
        for job in jobs:
            exp_level = job.get('experience_level', 'unknown')
            exp_counts[exp_level] = exp_counts.get(exp_level, 0) + 1
        
        print(f"   • Jobs by experience level: {exp_counts}")
        
        # Count by job type
        type_counts = {}
        for job in jobs:
            job_type = job.get('job_type', 'unknown')
            type_counts[job_type] = type_counts.get(job_type, 0) + 1
        
        print(f"   • Jobs by type: {type_counts}")
        
        # Skills analysis
        all_skills = []
        for job in jobs:
            skills = job.get('skills', [])
            all_skills.extend(skills)
        
        if all_skills:
            from collections import Counter
            skill_counts = Counter(all_skills)
            top_skills = skill_counts.most_common(5)
            print(f"   • Top skills: {dict(top_skills)}")
        
        # Salary analysis
        salaries = [job.get('salary', '') for job in jobs if job.get('salary') and job.get('salary') != 'Not specified']
        print(f"   • Jobs with salary info: {len(salaries)}/{len(jobs)}")
        
        if salaries:
            print(f"   • Sample salaries: {salaries[:3]}")
    
    return jobs

def main():
    """Run all examples."""
    print("🚀 Job Hunter - Example Usage")
    print("=" * 60)
    
    # Check for API key
    if not os.getenv("GEMINI_API_KEY"):
        print("⚠️  Warning: GEMINI_API_KEY not found. Some features may not work properly.")
        print("   Set your API key: export GEMINI_API_KEY=your_key_here")
        print()
    
    try:
        # Run examples
        example_basic_scraping()
        example_remote_jobs_only()
        example_freelance_projects()
        example_custom_keywords()
        example_data_analysis()
        
        print("\n🎉 All examples completed successfully!")
        print("\n💡 Tips:")
        print("   • Adjust 'max_jobs_per_platform' for more/fewer results")
        print("   • Change 'keywords' to search for specific technologies")
        print("   • Set 'location' to target specific geographic areas")
        print("   • Increase 'delay_between_requests' if you hit rate limits")
        
    except KeyboardInterrupt:
        print("\n\n⏹️  Examples interrupted by user.")
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        print("   Check your API key and internet connection.")

if __name__ == "__main__":
    main()
