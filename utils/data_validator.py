import re
from typing import Dict, List, Tuple, Optional
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class DataValidator:
    def __init__(self):
        self.required_fields_job = ['title', 'company', 'platform', 'url']
        self.required_fields_project = ['title', 'client', 'platform', 'url']
        
        # Valid platforms
        self.valid_platforms = ['linkedin', 'indeed', 'upwork', 'freelancer']
        
        # Valid job types
        self.valid_job_types = ['full-time', 'part-time', 'contract', 'freelance', 'internship']
        
        # Valid experience levels
        self.valid_experience_levels = ['junior', 'mid', 'senior', 'unknown']
    
    def validate_job_data(self, job: Dict) -> Tuple[bool, Dict]:
        """Validate developer job data and return cleaned version"""
        is_valid = True
        cleaned_job = job.copy()
        errors = []
        
        # Check required fields
        for field in self.required_fields_job:
            if not job.get(field):
                errors.append(f"Missing required field: {field}")
                is_valid = False
        
        # Validate platform
        platform = job.get('platform', '').lower()
        if platform not in self.valid_platforms:
            errors.append(f"Invalid platform: {platform}")
            is_valid = False
        else:
            cleaned_job['platform'] = platform
        
        # Validate and clean title
        title = job.get('title', '').strip()
        if not title or len(title) < 3:
            errors.append("Title too short or empty")
            is_valid = False
        else:
            cleaned_job['title'] = title
        
        # Validate and clean company
        company = job.get('company', '').strip()
        if not company or len(company) < 2:
            errors.append("Company name too short or empty")
            is_valid = False
        else:
            cleaned_job['company'] = company
        
        # Validate URL
        url = job.get('url', '').strip()
        if not self._is_valid_url(url):
            errors.append("Invalid URL format")
            is_valid = False
        else:
            cleaned_job['url'] = url
        
        # Validate and clean location
        location = job.get('location', '').strip()
        if location:
            cleaned_job['location'] = location
        else:
            cleaned_job['location'] = 'Not specified'
        
        # Validate salary format
        salary = job.get('salary', '')
        if salary:
            cleaned_salary = self._clean_salary(salary)
            if cleaned_salary:
                cleaned_job['salary'] = cleaned_salary
            else:
                cleaned_job['salary'] = 'Not specified'
        else:
            cleaned_job['salary'] = 'Not specified'
        
        # Validate date format
        date_posted = job.get('date_posted', '')
        if date_posted:
            cleaned_date = self._clean_date(date_posted)
            if cleaned_date:
                cleaned_job['date_posted'] = cleaned_date
            else:
                cleaned_job['date_posted'] = 'Unknown'
        else:
            cleaned_job['date_posted'] = 'Unknown'
        
        # Validate job type
        job_type = job.get('job_type', '').lower()
        if job_type in self.valid_job_types:
            cleaned_job['job_type'] = job_type
        else:
            cleaned_job['job_type'] = 'full-time'  # Default
        
        # Validate experience level
        exp_level = job.get('experience_level', '').lower()
        if exp_level in self.valid_experience_levels:
            cleaned_job['experience_level'] = exp_level
        else:
            cleaned_job['experience_level'] = 'unknown'
        
        # Clean description
        description = job.get('description', '').strip()
        if description:
            cleaned_job['description'] = self._clean_description(description)
        else:
            cleaned_job['description'] = 'No description available'
        
        # Validate skills list
        skills = job.get('skills', [])
        if isinstance(skills, list):
            cleaned_skills = [skill.strip() for skill in skills if skill and skill.strip()]
            cleaned_job['skills'] = list(set(cleaned_skills))  # Remove duplicates
        else:
            cleaned_job['skills'] = []
        
        # Add validation metadata
        cleaned_job['validation_errors'] = errors
        cleaned_job['is_valid'] = is_valid
        
        if errors:
            logger.warning(f"Job validation errors: {errors}")
        
        return is_valid, cleaned_job
    
    def validate_project_data(self, project: Dict) -> Tuple[bool, Dict]:
        """Validate project ad data and return cleaned version"""
        is_valid = True
        cleaned_project = project.copy()
        errors = []
        
        # Check required fields
        for field in self.required_fields_project:
            if not project.get(field):
                errors.append(f"Missing required field: {field}")
                is_valid = False
        
        # Validate platform
        platform = project.get('platform', '').lower()
        if platform not in self.valid_platforms:
            errors.append(f"Invalid platform: {platform}")
            is_valid = False
        else:
            cleaned_project['platform'] = platform
        
        # Validate and clean title
        title = project.get('title', '').strip()
        if not title or len(title) < 3:
            errors.append("Title too short or empty")
            is_valid = False
        else:
            cleaned_project['title'] = title
        
        # Validate and clean client
        client = project.get('client', '').strip()
        if not client or len(client) < 2:
            errors.append("Client name too short or empty")
            is_valid = False
        else:
            cleaned_project['client'] = client
        
        # Validate URL
        url = project.get('url', '').strip()
        if not self._is_valid_url(url):
            errors.append("Invalid URL format")
            is_valid = False
        else:
            cleaned_project['url'] = url
        
        # Validate and clean budget
        budget = project.get('budget', '')
        if budget:
            cleaned_budget = self._clean_budget(budget)
            if cleaned_budget:
                cleaned_project['budget'] = cleaned_budget
            else:
                cleaned_project['budget'] = 'Not specified'
        else:
            cleaned_project['budget'] = 'Not specified'
        
        # Validate date format
        date_posted = project.get('date_posted', '')
        if date_posted:
            cleaned_date = self._clean_date(date_posted)
            if cleaned_date:
                cleaned_project['date_posted'] = cleaned_date
            else:
                cleaned_project['date_posted'] = 'Unknown'
        else:
            cleaned_project['date_posted'] = 'Unknown'
        
        # Clean description
        description = project.get('description', '').strip()
        if description:
            cleaned_project['description'] = self._clean_description(description)
        else:
            cleaned_project['description'] = 'No description available'
        
        # Validate skills list
        skills = project.get('skills', [])
        if isinstance(skills, list):
            cleaned_skills = [skill.strip() for skill in skills if skill and skill.strip()]
            cleaned_project['skills'] = list(set(cleaned_skills))  # Remove duplicates
        else:
            cleaned_project['skills'] = []
        
        # Validate duration
        duration = project.get('duration', '').strip()
        if duration:
            cleaned_project['duration'] = duration
        else:
            cleaned_project['duration'] = 'Not specified'
        
        # Add validation metadata
        cleaned_project['validation_errors'] = errors
        cleaned_project['is_valid'] = is_valid
        
        if errors:
            logger.warning(f"Project validation errors: {errors}")
        
        return is_valid, cleaned_project
    
    def _is_valid_url(self, url: str) -> bool:
        """Check if URL is valid"""
        if not url:
            return False
        
        url_pattern = re.compile(
            r'^https?://'  # http:// or https://
            r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
            r'localhost|'  # localhost...
            r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
            r'(?::\d+)?'  # optional port
            r'(?:/?|[/?]\S+)$', re.IGNORECASE)
        
        return bool(url_pattern.match(url))
    
    def _clean_salary(self, salary: str) -> Optional[str]:
        """Clean and validate salary string"""
        if not salary:
            return None
        
        # Remove extra whitespace
        salary = salary.strip()
        
        # Check if it looks like a salary
        salary_pattern = re.compile(r'\$?[\d,]+(?:-\$?[\d,]+)?(?:\s*(?:k|K|thousand|per\s+year|per\s+hour))?', re.IGNORECASE)
        
        if salary_pattern.search(salary):
            return salary
        
        return None
    
    def _clean_budget(self, budget: str) -> Optional[str]:
        """Clean and validate budget string"""
        if not budget:
            return None
        
        # Remove extra whitespace
        budget = budget.strip()
        
        # Check if it looks like a budget
        budget_pattern = re.compile(r'\$?[\d,]+(?:-\$?[\d,]+)?(?:\s*(?:k|K|thousand))?', re.IGNORECASE)
        
        if budget_pattern.search(budget):
            return budget
        
        return None
    
    def _clean_date(self, date_str: str) -> Optional[str]:
        """Clean and validate date string"""
        if not date_str:
            return None
        
        # Try to parse common date formats
        date_formats = [
            '%Y-%m-%d',
            '%m/%d/%Y',
            '%d/%m/%Y',
            '%Y-%m-%d %H:%M:%S',
            '%m/%d/%Y %H:%M:%S'
        ]
        
        for fmt in date_formats:
            try:
                parsed_date = datetime.strptime(date_str.strip(), fmt)
                return parsed_date.strftime('%Y-%m-%d')
            except ValueError:
                continue
        
        return None
    
    def _clean_description(self, description: str) -> str:
        """Clean job/project description"""
        if not description:
            return 'No description available'
        
        # Remove extra whitespace
        description = re.sub(r'\s+', ' ', description.strip())
        
        # Limit length to prevent extremely long descriptions
        if len(description) > 2000:
            description = description[:2000] + "..."
        
        return description
    
    def validate_data_quality(self, data: List[Dict], data_type: str = 'job') -> Dict:
        """Validate overall data quality and return statistics"""
        total_count = len(data)
        valid_count = 0
        platform_stats = {}
        error_stats = {}
        
        for item in data:
            if data_type == 'job':
                is_valid, cleaned_item = self.validate_job_data(item)
            else:
                is_valid, cleaned_item = self.validate_project_data(item)
            
            if is_valid:
                valid_count += 1
            
            # Count by platform
            platform = cleaned_item.get('platform', 'unknown')
            platform_stats[platform] = platform_stats.get(platform, 0) + 1
            
            # Count errors
            errors = cleaned_item.get('validation_errors', [])
            for error in errors:
                error_stats[error] = error_stats.get(error, 0) + 1
        
        return {
            'total_count': total_count,
            'valid_count': valid_count,
            'invalid_count': total_count - valid_count,
            'validity_rate': valid_count / total_count if total_count > 0 else 0,
            'platform_distribution': platform_stats,
            'common_errors': error_stats
        }

def validate_developer_jobs(jobs: List[Dict]) -> Tuple[List[Dict], Dict]:
    """Validate a list of developer jobs and return cleaned data with statistics"""
    validator = DataValidator()
    cleaned_jobs = []
    
    for job in jobs:
        is_valid, cleaned_job = validator.validate_job_data(job)
        cleaned_jobs.append(cleaned_job)
    
    stats = validator.validate_data_quality(cleaned_jobs, 'job')
    
    return cleaned_jobs, stats

def validate_project_ads(projects: List[Dict]) -> Tuple[List[Dict], Dict]:
    """Validate a list of project ads and return cleaned data with statistics"""
    validator = DataValidator()
    cleaned_projects = []
    
    for project in projects:
        is_valid, cleaned_project = validator.validate_project_data(project)
        cleaned_projects.append(cleaned_project)
    
    stats = validator.validate_data_quality(cleaned_projects, 'project')
    
    return cleaned_projects, stats

if __name__ == "__main__":
    # Test the validator
    test_job = {
        'title': 'Python Developer',
        'company': 'Tech Corp',
        'location': 'San Francisco, CA',
        'description': 'We are looking for a Python developer.',
        'salary': '$80,000 - $100,000',
        'date_posted': '2024-01-15',
        'url': 'https://example.com/job/1',
        'platform': 'linkedin'
    }
    
    validator = DataValidator()
    is_valid, cleaned = validator.validate_job_data(test_job)
    print(f"Job valid: {is_valid}")
    print(f"Cleaned job: {cleaned}")
