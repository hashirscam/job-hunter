from pocketflow import Flow
from nodes import (
    PlatformSelectorNode, 
    DeveloperJobsScraperNode, 
    ProjectAdsScraperNode,
    DataCleanerNode,
    DataValidatorNode,
    DataStorageNode
)

def create_job_scraping_flow():
    """Create and return a job scraping flow."""
    # Create nodes
    platform_selector = PlatformSelectorNode()
    dev_jobs_scraper = DeveloperJobsScraperNode()
    project_ads_scraper = ProjectAdsScraperNode()
    data_cleaner = DataCleanerNode()
    data_validator = DataValidatorNode()
    data_storage = DataStorageNode()
    
    # Connect nodes in sequence
    platform_selector >> dev_jobs_scraper
    platform_selector >> project_ads_scraper
    dev_jobs_scraper >> data_cleaner
    project_ads_scraper >> data_cleaner
    data_cleaner >> data_validator
    data_validator >> data_storage
    
    # Create flow starting with platform selector
    return Flow(start=platform_selector)

def create_developer_jobs_only_flow():
    """Create a flow that only scrapes developer jobs."""
    platform_selector = PlatformSelectorNode()
    dev_jobs_scraper = DeveloperJobsScraperNode()
    data_cleaner = DataCleanerNode()
    data_validator = DataValidatorNode()
    data_storage = DataStorageNode()
    
    # Connect nodes in sequence
    platform_selector >> dev_jobs_scraper
    dev_jobs_scraper >> data_cleaner
    data_cleaner >> data_validator
    data_validator >> data_storage
    
    return Flow(start=platform_selector)

def create_project_ads_only_flow():
    """Create a flow that only scrapes project ads."""
    platform_selector = PlatformSelectorNode()
    project_ads_scraper = ProjectAdsScraperNode()
    data_cleaner = DataCleanerNode()
    data_validator = DataValidatorNode()
    data_storage = DataStorageNode()
    
    # Connect nodes in sequence
    platform_selector >> project_ads_scraper
    project_ads_scraper >> data_cleaner
    data_cleaner >> data_validator
    data_validator >> data_storage
    
    return Flow(start=platform_selector)

# Create the main scraping flow
job_scraping_flow = create_job_scraping_flow()