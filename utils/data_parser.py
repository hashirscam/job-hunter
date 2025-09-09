import re
import json
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class DataParser:
    def __init__(self):
        self.salary_patterns = [
            r'\$[\d,]+(?:-\$[\d,]+)?',
            r'[\d,]+(?:-\d+)?\s*(?:k|K|thousand)',
            r'[\d,]+(?:-\d+)?\s*(?:per\s+)?(?:hour|hr|year|yr|annually)',
        ]
        
        self.date_patterns = [
            r'(\d{1,2})/(\d{1,2})/(\d{4})',
            r'(\d{4})-(\d{1,2})-(\d{1,2})',
            r'(?:today|yesterday|(\d+)\s+days?\s+ago)',
        ]
    
    def extract_salary(self, text: str) -> Optional[str]:
        """Extract salary information from text"""
        if not text:
            return None
            
        for pattern in self.salary_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(0)
        return None
    
    def extract_date(self, text: str) -> Optional[str]:
        """Extract and normalize date from text"""
        if not text:
            return None
            
        # Handle relative dates
        if 'today' in text.lower():
            return datetime.now().strftime('%Y-%m-%d')
        elif 'yesterday' in text.lower():
            return (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
        elif 'days ago' in text.lower():
            match = re.search(r'(\d+)\s+days?\s+ago', text.lower())
            if match:
                days = int(match.group(1))
                return (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
        
        # Handle absolute dates
        for pattern in self.date_patterns:
            match = re.search(pattern, text)
            if match:
                try:
                    if len(match.groups()) == 3:
                        month, day, year = match.groups()
                        if int(month) <= 12:  # Assume MM/DD/YYYY format
                            return f"{year}-{month.zfill(2)}-{day.zfill(2)}"
                        else:  # Assume DD/MM/YYYY format
                            return f"{year}-{day.zfill(2)}-{month.zfill(2)}"
                except ValueError:
                    continue
        
        return None
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        if not text:
            return ""
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove HTML tags
        text = re.sub(r'<[^>]+>', '', text)
        
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^\w\s.,!?()-]', '', text)
        
        return text.strip()
    
    def extract_skills(self, text: str) -> List[str]:
        """Extract technical skills from job description"""
        if not text:
            return []
        
        # Common programming languages and technologies
        skills = [
            'Python', 'JavaScript', 'Java', 'C++', 'C#', 'PHP', 'Ruby', 'Go', 'Rust',
            'React', 'Angular', 'Vue', 'Node.js', 'Express', 'Django', 'Flask',
            'Spring', 'Laravel', 'Rails', 'ASP.NET', 'jQuery', 'Bootstrap',
            'HTML', 'CSS', 'SASS', 'SCSS', 'TypeScript', 'ES6',
            'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'SQLite', 'Oracle',
            'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins',
            'Git', 'GitHub', 'GitLab', 'Bitbucket', 'SVN',
            'Linux', 'Windows', 'macOS', 'Ubuntu', 'CentOS',
            'REST', 'GraphQL', 'API', 'Microservices', 'Agile', 'Scrum'
        ]
        
        found_skills = []
        text_lower = text.lower()
        
        for skill in skills:
            if skill.lower() in text_lower:
                found_skills.append(skill)
        
        return list(set(found_skills))  # Remove duplicates
    
    def parse_linkedin_job(self, raw_data: Dict) -> Dict:
        """Parse LinkedIn job data"""
        return {
            'title': self.clean_text(raw_data.get('title', '')),
            'company': self.clean_text(raw_data.get('company', '')),
            'location': self.clean_text(raw_data.get('location', '')),
            'description': self.clean_text(raw_data.get('description', '')),
            'salary': self.extract_salary(raw_data.get('description', '')),
            'date_posted': self.extract_date(raw_data.get('date_posted', '')),
            'url': raw_data.get('url', ''),
            'platform': 'linkedin',
            'skills': self.extract_skills(raw_data.get('description', '')),
            'job_type': 'full-time',
            'experience_level': self.extract_experience_level(raw_data.get('description', ''))
        }
    
    def parse_indeed_job(self, raw_data: Dict) -> Dict:
        """Parse Indeed job data"""
        return {
            'title': self.clean_text(raw_data.get('title', '')),
            'company': self.clean_text(raw_data.get('company', '')),
            'location': self.clean_text(raw_data.get('location', '')),
            'description': self.clean_text(raw_data.get('description', '')),
            'salary': self.extract_salary(raw_data.get('description', '')),
            'date_posted': self.extract_date(raw_data.get('date_posted', '')),
            'url': raw_data.get('url', ''),
            'platform': 'indeed',
            'skills': self.extract_skills(raw_data.get('description', '')),
            'job_type': 'full-time',
            'experience_level': self.extract_experience_level(raw_data.get('description', ''))
        }
    
    def parse_upwork_project(self, raw_data: Dict) -> Dict:
        """Parse Upwork project data"""
        return {
            'title': self.clean_text(raw_data.get('title', '')),
            'client': self.clean_text(raw_data.get('client', '')),
            'budget': self.extract_budget(raw_data.get('budget', '')),
            'description': self.clean_text(raw_data.get('description', '')),
            'skills': raw_data.get('skills', []),
            'duration': self.clean_text(raw_data.get('duration', '')),
            'date_posted': self.extract_date(raw_data.get('date_posted', '')),
            'url': raw_data.get('url', ''),
            'platform': 'upwork',
            'project_type': 'freelance',
            'experience_level': self.extract_experience_level(raw_data.get('description', ''))
        }
    
    def parse_freelancer_project(self, raw_data: Dict) -> Dict:
        """Parse Freelancer project data"""
        return {
            'title': self.clean_text(raw_data.get('title', '')),
            'client': self.clean_text(raw_data.get('client', '')),
            'budget': self.extract_budget(raw_data.get('budget', '')),
            'description': self.clean_text(raw_data.get('description', '')),
            'skills': raw_data.get('skills', []),
            'duration': self.clean_text(raw_data.get('duration', '')),
            'date_posted': self.extract_date(raw_data.get('date_posted', '')),
            'url': raw_data.get('url', ''),
            'platform': 'freelancer',
            'project_type': 'freelance',
            'experience_level': self.extract_experience_level(raw_data.get('description', ''))
        }
    
    def extract_budget(self, text: str) -> Optional[str]:
        """Extract budget information from text"""
        if not text:
            return None
        
        # Look for budget patterns
        budget_patterns = [
            r'\$[\d,]+(?:-\$[\d,]+)?',
            r'[\d,]+(?:-\d+)?\s*(?:k|K|thousand)',
            r'budget[:\s]*\$?[\d,]+(?:-\$?[\d,]+)?',
        ]
        
        for pattern in budget_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(0)
        
        return None
    
    def extract_experience_level(self, text: str) -> str:
        """Extract experience level from job description"""
        if not text:
            return 'unknown'
        
        text_lower = text.lower()
        
        if any(word in text_lower for word in ['senior', 'lead', 'principal', 'architect', '5+ years', '10+ years']):
            return 'senior'
        elif any(word in text_lower for word in ['junior', 'entry', '0-2 years', '1-3 years', 'recent graduate']):
            return 'junior'
        elif any(word in text_lower for word in ['mid', 'intermediate', '3-5 years', '2-4 years']):
            return 'mid'
        else:
            return 'unknown'
    
    def parse_job_data(self, raw_data: Dict, platform: str) -> Dict:
        """Parse job data based on platform"""
        if platform == 'linkedin':
            return self.parse_linkedin_job(raw_data)
        elif platform == 'indeed':
            return self.parse_indeed_job(raw_data)
        else:
            logger.warning(f"Unknown platform: {platform}")
            return raw_data
    
    def parse_project_data(self, raw_data: Dict, platform: str) -> Dict:
        """Parse project data based on platform"""
        if platform == 'upwork':
            return self.parse_upwork_project(raw_data)
        elif platform == 'freelancer':
            return self.parse_freelancer_project(raw_data)
        else:
            logger.warning(f"Unknown platform: {platform}")
            return raw_data

def parse_developer_jobs(raw_jobs: List[Dict]) -> List[Dict]:
    """Parse a list of raw developer job data"""
    parser = DataParser()
    parsed_jobs = []
    
    for job in raw_jobs:
        try:
            platform = job.get('platform', 'unknown')
            parsed_job = parser.parse_job_data(job, platform)
            parsed_jobs.append(parsed_job)
        except Exception as e:
            logger.error(f"Error parsing job data: {e}")
            continue
    
    return parsed_jobs

def parse_project_ads(raw_projects: List[Dict]) -> List[Dict]:
    """Parse a list of raw project ad data"""
    parser = DataParser()
    parsed_projects = []
    
    for project in raw_projects:
        try:
            platform = project.get('platform', 'unknown')
            parsed_project = parser.parse_project_data(project, platform)
            parsed_projects.append(parsed_project)
        except Exception as e:
            logger.error(f"Error parsing project data: {e}")
            continue
    
    return parsed_projects

if __name__ == "__main__":
    # Test the parser
    test_job = {
        'title': 'Senior Python Developer',
        'company': 'Tech Corp',
        'location': 'San Francisco, CA',
        'description': 'We are looking for a senior Python developer with 5+ years of experience in Django, Flask, and AWS.',
        'salary': '$120,000 - $150,000',
        'date_posted': '2024-01-15',
        'url': 'https://example.com/job/1',
        'platform': 'linkedin'
    }
    
    parser = DataParser()
    parsed = parser.parse_job_data(test_job, 'linkedin')
    print("Parsed job data:")
    print(json.dumps(parsed, indent=2))
