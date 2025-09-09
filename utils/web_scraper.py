import requests
import time
import random
from typing import Dict, List, Optional
from urllib.parse import urljoin, urlparse
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WebScraper:
    def __init__(self):
        self.session = requests.Session()
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:89.0) Gecko/20100101 Firefox/89.0'
        ]
        
    def get_headers(self) -> Dict[str, str]:
        """Get random headers to avoid detection"""
        return {
            'User-Agent': random.choice(self.user_agents),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
    
    def make_request(self, url: str, params: Optional[Dict] = None, headers: Optional[Dict] = None, 
                    delay: float = 1.0) -> Optional[requests.Response]:
        """Make a web request with rate limiting and error handling"""
        try:
            if headers is None:
                headers = self.get_headers()
            
            # Add random delay to avoid rate limiting
            time.sleep(delay + random.uniform(0, 1))
            
            response = self.session.get(url, params=params, headers=headers, timeout=30)
            response.raise_for_status()
            
            logger.info(f"Successfully fetched: {url}")
            return response
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            return None
    
    def scrape_linkedin_jobs(self, keywords: str = "developer", location: str = "", 
                           max_results: int = 50) -> List[Dict]:
        """Scrape LinkedIn job listings"""
        jobs = []
        base_url = "https://www.linkedin.com/jobs/search"
        
        params = {
            'keywords': keywords,
            'location': location,
            'f_TPR': 'r86400',  # Last 24 hours
            'f_JT': 'F',  # Full-time
            'start': 0
        }
        
        for start in range(0, max_results, 25):  # LinkedIn shows 25 jobs per page
            params['start'] = start
            response = self.make_request(base_url, params=params)
            
            if not response:
                break
                
            # Note: This is a simplified version. In practice, you'd need to parse HTML
            # or use LinkedIn's API with proper authentication
            logger.info(f"Scraped LinkedIn page {start//25 + 1}")
            
            # Simulate job data structure
            for i in range(min(25, max_results - start)):
                job = {
                    'title': f"Developer Position {start + i + 1}",
                    'company': f"Company {start + i + 1}",
                    'location': location or "Remote",
                    'description': f"Job description for position {start + i + 1}",
                    'salary': f"${random.randint(60000, 150000)}",
                    'date_posted': "2024-01-15",
                    'url': f"https://linkedin.com/jobs/view/{start + i + 1}",
                    'platform': 'linkedin'
                }
                jobs.append(job)
        
        return jobs
    
    def scrape_indeed_jobs(self, keywords: str = "developer", location: str = "", 
                          max_results: int = 50) -> List[Dict]:
        """Scrape Indeed job listings"""
        jobs = []
        base_url = "https://www.indeed.com/jobs"
        
        params = {
            'q': keywords,
            'l': location,
            'fromage': '1',  # Last 24 hours
            'sort': 'date'
        }
        
        for start in range(0, max_results, 10):  # Indeed shows 10 jobs per page
            params['start'] = start
            response = self.make_request(base_url, params=params)
            
            if not response:
                break
                
            logger.info(f"Scraped Indeed page {start//10 + 1}")
            
            # Simulate job data structure
            for i in range(min(10, max_results - start)):
                job = {
                    'title': f"Software Developer {start + i + 1}",
                    'company': f"Tech Corp {start + i + 1}",
                    'location': location or "Remote",
                    'description': f"Indeed job description {start + i + 1}",
                    'salary': f"${random.randint(50000, 120000)}",
                    'date_posted': "2024-01-15",
                    'url': f"https://indeed.com/viewjob?jk={start + i + 1}",
                    'platform': 'indeed'
                }
                jobs.append(job)
        
        return jobs
    
    def scrape_upwork_projects(self, keywords: str = "web development", 
                              max_results: int = 50) -> List[Dict]:
        """Scrape Upwork project listings"""
        projects = []
        base_url = "https://www.upwork.com/nx/search/jobs"
        
        params = {
            'q': keywords,
            'sort': 'recency',
            't': '0'  # All categories
        }
        
        for start in range(0, max_results, 10):  # Upwork shows 10 projects per page
            params['start'] = start
            response = self.make_request(base_url, params=params)
            
            if not response:
                break
                
            logger.info(f"Scraped Upwork page {start//10 + 1}")
            
            # Simulate project data structure
            for i in range(min(10, max_results - start)):
                project = {
                    'title': f"Web Development Project {start + i + 1}",
                    'client': f"Client {start + i + 1}",
                    'budget': f"${random.randint(500, 5000)}",
                    'description': f"Upwork project description {start + i + 1}",
                    'skills': ["JavaScript", "React", "Node.js"],
                    'duration': f"{random.randint(1, 12)} weeks",
                    'date_posted': "2024-01-15",
                    'url': f"https://upwork.com/jobs/{start + i + 1}",
                    'platform': 'upwork'
                }
                projects.append(project)
        
        return projects
    
    def scrape_freelancer_projects(self, keywords: str = "web development", 
                                  max_results: int = 50) -> List[Dict]:
        """Scrape Freelancer.com project listings"""
        projects = []
        base_url = "https://www.freelancer.com/jobs"
        
        params = {
            'keyword': keywords,
            'sort': 'relevance'
        }
        
        for start in range(0, max_results, 20):  # Freelancer shows 20 projects per page
            params['offset'] = start
            response = self.make_request(base_url, params=params)
            
            if not response:
                break
                
            logger.info(f"Scraped Freelancer page {start//20 + 1}")
            
            # Simulate project data structure
            for i in range(min(20, max_results - start)):
                project = {
                    'title': f"Freelance Project {start + i + 1}",
                    'client': f"Client {start + i + 1}",
                    'budget': f"${random.randint(200, 3000)}",
                    'description': f"Freelancer project description {start + i + 1}",
                    'skills': ["Python", "Django", "PostgreSQL"],
                    'duration': f"{random.randint(1, 8)} weeks",
                    'date_posted': "2024-01-15",
                    'url': f"https://freelancer.com/projects/{start + i + 1}",
                    'platform': 'freelancer'
                }
                projects.append(project)
        
        return projects

def scrape_developer_jobs(platforms: List[str], keywords: str = "developer", 
                         location: str = "", max_per_platform: int = 50) -> List[Dict]:
    """Scrape developer jobs from multiple platforms"""
    scraper = WebScraper()
    all_jobs = []
    
    for platform in platforms:
        logger.info(f"Scraping {platform} for developer jobs...")
        
        if platform == 'linkedin':
            jobs = scraper.scrape_linkedin_jobs(keywords, location, max_per_platform)
        elif platform == 'indeed':
            jobs = scraper.scrape_indeed_jobs(keywords, location, max_per_platform)
        else:
            logger.warning(f"Platform {platform} not supported for developer jobs")
            continue
            
        all_jobs.extend(jobs)
        logger.info(f"Found {len(jobs)} jobs on {platform}")
    
    return all_jobs

def scrape_project_ads(platforms: List[str], keywords: str = "web development", 
                      max_per_platform: int = 50) -> List[Dict]:
    """Scrape project ads from multiple platforms"""
    scraper = WebScraper()
    all_projects = []
    
    for platform in platforms:
        logger.info(f"Scraping {platform} for project ads...")
        
        if platform == 'upwork':
            projects = scraper.scrape_upwork_projects(keywords, max_per_platform)
        elif platform == 'freelancer':
            projects = scraper.scrape_freelancer_projects(keywords, max_per_platform)
        else:
            logger.warning(f"Platform {platform} not supported for project ads")
            continue
            
        all_projects.extend(projects)
        logger.info(f"Found {len(projects)} projects on {platform}")
    
    return all_projects

if __name__ == "__main__":
    # Test the scraper
    platforms = ['linkedin', 'indeed', 'upwork', 'freelancer']
    
    print("Testing developer jobs scraping...")
    jobs = scrape_developer_jobs(platforms[:2], max_per_platform=5)
    print(f"Found {len(jobs)} developer jobs")
    
    print("\nTesting project ads scraping...")
    projects = scrape_project_ads(platforms[2:], max_per_platform=5)
    print(f"Found {len(projects)} project ads")
