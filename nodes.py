from pocketflow import Node, BatchNode
from utils.call_llm import call_llm
from utils.web_scraper import scrape_developer_jobs, scrape_project_ads
from utils.data_parser import parse_developer_jobs, parse_project_ads
from utils.data_validator import validate_developer_jobs, validate_project_ads
from utils.rate_limiter import RateLimiter
import json
import csv
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class PlatformSelectorNode(Node):
    def prep(self, shared):
        # Read platform list and config from shared store
        platforms = shared.get("platforms", ["linkedin", "indeed", "upwork", "freelancer"])
        config = shared.get("scraping_config", {})
        return platforms, config
    
    def exec(self, inputs):
        platforms, config = inputs
        
        # Select active platforms (simplified - in practice, you might check API availability)
        active_platforms = {
            'developer_platforms': [p for p in platforms if p in ['linkedin', 'indeed']],
            'project_platforms': [p for p in platforms if p in ['upwork', 'freelancer']]
        }
        
        # Set up scraping parameters
        scraping_params = {
            'keywords': config.get('keywords', 'developer'),
            'location': config.get('location', ''),
            'max_per_platform': config.get('max_jobs_per_platform', 50),
            'delay_between_requests': config.get('delay_between_requests', 2)
        }
        
        return active_platforms, scraping_params
    
    def post(self, shared, prep_res, exec_res):
        active_platforms, scraping_params = exec_res
        
        # Store selected platforms and parameters
        shared["active_platforms"] = active_platforms
        shared["scraping_params"] = scraping_params
        
        logger.info(f"Selected platforms: {active_platforms}")
        return "default"

class DeveloperJobsScraperNode(BatchNode):
    def prep(self, shared):
        # Read platform list and parameters from shared store
        platforms = shared.get("active_platforms", {}).get("developer_platforms", [])
        params = shared.get("scraping_params", {})
        return platforms, params
    
    def exec(self, inputs):
        platform, params = inputs
        
        logger.info(f"Scraping developer jobs from {platform}")
        
        # Scrape jobs from this platform
        jobs = scrape_developer_jobs(
            platforms=[platform],
            keywords=params.get('keywords', 'developer'),
            location=params.get('location', ''),
            max_per_platform=params.get('max_per_platform', 50)
        )
        
        return platform, jobs
    
    def post(self, shared, prep_res, exec_res_list):
        # Combine all scraped jobs
        all_jobs = []
        platform_stats = {}
        
        for platform, jobs in exec_res_list:
            all_jobs.extend(jobs)
            platform_stats[platform] = len(jobs)
            logger.info(f"Scraped {len(jobs)} developer jobs from {platform}")
        
        # Store raw jobs and stats
        shared["raw_developer_jobs"] = all_jobs
        shared["scraping_stats"] = shared.get("scraping_stats", {})
        shared["scraping_stats"]["developer_jobs"] = platform_stats
        
        logger.info(f"Total developer jobs scraped: {len(all_jobs)}")
        return "default"

class ProjectAdsScraperNode(BatchNode):
    def prep(self, shared):
        # Read platform list and parameters from shared store
        platforms = shared.get("active_platforms", {}).get("project_platforms", [])
        params = shared.get("scraping_params", {})
        return platforms, params
    
    def exec(self, inputs):
        platform, params = inputs
        
        logger.info(f"Scraping project ads from {platform}")
        
        # Scrape projects from this platform
        projects = scrape_project_ads(
            platforms=[platform],
            keywords=params.get('keywords', 'web development'),
            max_per_platform=params.get('max_per_platform', 50)
        )
        
        return platform, projects
    
    def post(self, shared, prep_res, exec_res_list):
        # Combine all scraped projects
        all_projects = []
        platform_stats = {}
        
        for platform, projects in exec_res_list:
            all_projects.extend(projects)
            platform_stats[platform] = len(projects)
            logger.info(f"Scraped {len(projects)} project ads from {platform}")
        
        # Store raw projects and stats
        shared["raw_project_ads"] = all_projects
        shared["scraping_stats"] = shared.get("scraping_stats", {})
        shared["scraping_stats"]["project_ads"] = platform_stats
        
        logger.info(f"Total project ads scraped: {len(all_projects)}")
        return "default"

class DataCleanerNode(Node):
    def prep(self, shared):
        # Read raw scraped data from shared store
        raw_jobs = shared.get("raw_developer_jobs", [])
        raw_projects = shared.get("raw_project_ads", [])
        return raw_jobs, raw_projects
    
    def exec(self, inputs):
        raw_jobs, raw_projects = inputs
        
        logger.info("Cleaning and parsing scraped data...")
        
        # Parse and clean developer jobs
        cleaned_jobs = parse_developer_jobs(raw_jobs)
        
        # Parse and clean project ads
        cleaned_projects = parse_project_ads(raw_projects)
        
        return cleaned_jobs, cleaned_projects
    
    def post(self, shared, prep_res, exec_res):
        cleaned_jobs, cleaned_projects = exec_res
        
        # Store cleaned data
        shared["cleaned_developer_jobs"] = cleaned_jobs
        shared["cleaned_project_ads"] = cleaned_projects
        
        logger.info(f"Cleaned {len(cleaned_jobs)} developer jobs and {len(cleaned_projects)} project ads")
        return "default"

class DataValidatorNode(Node):
    def prep(self, shared):
        # Read cleaned data from shared store
        cleaned_jobs = shared.get("cleaned_developer_jobs", [])
        cleaned_projects = shared.get("cleaned_project_ads", [])
        return cleaned_jobs, cleaned_projects
    
    def exec(self, inputs):
        cleaned_jobs, cleaned_projects = inputs
        
        logger.info("Validating data quality...")
        
        # Validate developer jobs
        validated_jobs, job_stats = validate_developer_jobs(cleaned_jobs)
        
        # Validate project ads
        validated_projects, project_stats = validate_project_ads(cleaned_projects)
        
        return validated_jobs, validated_projects, job_stats, project_stats
    
    def post(self, shared, prep_res, exec_res):
        validated_jobs, validated_projects, job_stats, project_stats = exec_res
        
        # Store validated data and statistics
        shared["validated_developer_jobs"] = validated_jobs
        shared["validated_project_ads"] = validated_projects
        shared["validation_stats"] = {
            "developer_jobs": job_stats,
            "project_ads": project_stats
        }
        
        logger.info(f"Validation complete: {job_stats['valid_count']}/{job_stats['total_count']} jobs valid, "
                   f"{project_stats['valid_count']}/{project_stats['total_count']} projects valid")
        return "default"

class DataStorageNode(Node):
    def prep(self, shared):
        # Read validated data from shared store
        validated_jobs = shared.get("validated_developer_jobs", [])
        validated_projects = shared.get("validated_project_ads", [])
        validation_stats = shared.get("validation_stats", {})
        return validated_jobs, validated_projects, validation_stats
    
    def exec(self, inputs):
        validated_jobs, validated_projects, validation_stats = inputs
        
        logger.info("Saving data to files...")
        
        # Generate timestamp for filenames
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save developer jobs
        jobs_filename = f"developer_jobs_{timestamp}.json"
        with open(jobs_filename, 'w', encoding='utf-8') as f:
            json.dump(validated_jobs, f, indent=2, ensure_ascii=False)
        
        # Save project ads
        projects_filename = f"project_ads_{timestamp}.json"
        with open(projects_filename, 'w', encoding='utf-8') as f:
            json.dump(validated_projects, f, indent=2, ensure_ascii=False)
        
        # Save combined CSV
        csv_filename = f"all_jobs_{timestamp}.csv"
        self._save_to_csv(validated_jobs, validated_projects, csv_filename)
        
        # Save summary report
        summary_filename = f"scraping_summary_{timestamp}.json"
        summary = {
            "timestamp": timestamp,
            "total_developer_jobs": len(validated_jobs),
            "total_project_ads": len(validated_projects),
            "validation_stats": validation_stats,
            "files_generated": [jobs_filename, projects_filename, csv_filename, summary_filename]
        }
        
        with open(summary_filename, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        
        return {
            "jobs_file": jobs_filename,
            "projects_file": projects_filename,
            "csv_file": csv_filename,
            "summary_file": summary_filename,
            "summary": summary
        }
    
    def _save_to_csv(self, jobs, projects, filename):
        """Save both jobs and projects to a single CSV file"""
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['type', 'title', 'company_client', 'location', 'description', 
                         'salary_budget', 'date_posted', 'url', 'platform', 'skills', 
                         'job_type', 'experience_level']
            
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            # Write developer jobs
            for job in jobs:
                writer.writerow({
                    'type': 'job',
                    'title': job.get('title', ''),
                    'company_client': job.get('company', ''),
                    'location': job.get('location', ''),
                    'description': job.get('description', ''),
                    'salary_budget': job.get('salary', ''),
                    'date_posted': job.get('date_posted', ''),
                    'url': job.get('url', ''),
                    'platform': job.get('platform', ''),
                    'skills': ', '.join(job.get('skills', [])),
                    'job_type': job.get('job_type', ''),
                    'experience_level': job.get('experience_level', '')
                })
            
            # Write project ads
            for project in projects:
                writer.writerow({
                    'type': 'project',
                    'title': project.get('title', ''),
                    'company_client': project.get('client', ''),
                    'location': 'N/A',
                    'description': project.get('description', ''),
                    'salary_budget': project.get('budget', ''),
                    'date_posted': project.get('date_posted', ''),
                    'url': project.get('url', ''),
                    'platform': project.get('platform', ''),
                    'skills': ', '.join(project.get('skills', [])),
                    'job_type': 'freelance',
                    'experience_level': project.get('experience_level', '')
                })
    
    def post(self, shared, prep_res, exec_res):
        # Store file paths and summary in shared store
        shared["output_files"] = {
            "jobs_file": exec_res["jobs_file"],
            "projects_file": exec_res["projects_file"],
            "csv_file": exec_res["csv_file"],
            "summary_file": exec_res["summary_file"]
        }
        shared["final_summary"] = exec_res["summary"]
        
        logger.info(f"Data saved successfully. Files: {list(exec_res.keys())}")
        return "default"