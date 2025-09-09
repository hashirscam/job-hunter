# Design Doc: Job Hunter - Developer & Project Ads Scraper

> Please DON'T remove notes for AI

## Requirements

> Notes for AI: Keep it simple and clear.
> If the requirements are abstract, write concrete user stories

**User Story**: As a job seeker, I want to automatically scrape 200 recent developer job ads and 200 recent project ads from popular platforms (LinkedIn, Upwork, Indeed) so that I can analyze market trends and find relevant opportunities.

**Specific Requirements**:
- Scrape 200 developer job ads (recent, near today)
- Scrape 200 project ads (recent, near today) 
- Target platforms: LinkedIn, Upwork, Indeed, and other major job sites
- Data should include: title, company, location, salary, description, date posted, URL
- Handle rate limiting and anti-bot measures
- Store results in structured format (JSON/CSV)

## Flow Design

> Notes for AI:
> 1. Consider the design patterns of agent, map-reduce, rag, and workflow. Apply them if they fit.
> 2. Present a concise, high-level description of the workflow.

### Applicable Design Pattern:

1. **Map-Reduce Pattern**: Map scraping tasks across different platforms, then reduce results into unified format
2. **Workflow Pattern**: Chain multiple processing steps (scrape → clean → validate → store)
3. **Agent Pattern**: Dynamic platform selection and error handling

### Flow high-level Design:

1. **Platform Selector Node**: Choose which platforms to scrape based on availability and rate limits
2. **Developer Jobs Scraper Node**: Scrape developer job ads from selected platforms
3. **Project Ads Scraper Node**: Scrape project/freelance ads from selected platforms  
4. **Data Cleaner Node**: Clean and standardize scraped data
5. **Data Validator Node**: Validate data quality and completeness
6. **Data Storage Node**: Save results to files

```mermaid
flowchart TD
    start[Start] --> platform[Platform Selector]
    platform --> devScraper[Developer Jobs Scraper]
    platform --> projScraper[Project Ads Scraper]
    devScraper --> cleaner[Data Cleaner]
    projScraper --> cleaner
    cleaner --> validator[Data Validator]
    validator --> storage[Data Storage]
    storage --> end[End]
```
## Utility Functions

> Notes for AI:
> 1. Understand the utility function definition thoroughly by reviewing the doc.
> 2. Include only the necessary utility functions, based on nodes in the flow.

1. **Call LLM** (`utils/call_llm.py`)
   - *Input*: prompt (str)
   - *Output*: response (str)
   - Used for data cleaning and validation tasks

2. **Web Scraper** (`utils/web_scraper.py`)
   - *Input*: URL, headers, params
   - *Output*: HTML content or JSON data
   - Used by all scraping nodes to fetch data from job platforms

3. **Data Parser** (`utils/data_parser.py`)
   - *Input*: HTML content, platform type
   - *Output*: structured job data (dict)
   - Used to extract job information from different platform formats

4. **Rate Limiter** (`utils/rate_limiter.py`)
   - *Input*: platform name, request count
   - *Output*: delay time (seconds)
   - Used to respect platform rate limits and avoid blocking

5. **Data Validator** (`utils/data_validator.py`)
   - *Input*: job data (dict)
   - *Output*: validation result (bool) and cleaned data
   - Used to ensure data quality and completeness

## Node Design

### Shared Store

> Notes for AI: Try to minimize data redundancy

The shared store structure is organized as follows:

```python
shared = {
    "platforms": ["linkedin", "upwork", "indeed"],
    "developer_jobs": [],
    "project_ads": [],
    "scraping_config": {
        "max_jobs_per_platform": 50,
        "delay_between_requests": 2,
        "user_agents": ["Mozilla/5.0...", "Chrome/91.0..."]
    },
    "results": {
        "developer_jobs": [],
        "project_ads": [],
        "scraping_stats": {}
    }
}
```

### Node Steps

> Notes for AI: Carefully decide whether to use Batch/Async Node/Flow.

1. **Platform Selector Node**
   - *Purpose*: Choose which platforms to scrape and set up scraping parameters
   - *Type*: Regular Node
   - *Steps*:
    - *prep*: Read platform list and config from shared store
    - *exec*: Select active platforms and set up scraping parameters
    - *post*: Write selected platforms and config to shared store

2. **Developer Jobs Scraper Node**
   - *Purpose*: Scrape developer job ads from multiple platforms
   - *Type*: Batch Node (process multiple platforms)
   - *Steps*:
    - *prep*: Read platform list and config from shared store
    - *exec*: Scrape jobs from each platform using web scraper utility
    - *post*: Write scraped developer jobs to shared store

3. **Project Ads Scraper Node**
   - *Purpose*: Scrape project/freelance ads from multiple platforms
   - *Type*: Batch Node (process multiple platforms)
   - *Steps*:
    - *prep*: Read platform list and config from shared store
    - *exec*: Scrape project ads from each platform using web scraper utility
    - *post*: Write scraped project ads to shared store

4. **Data Cleaner Node**
   - *Purpose*: Clean and standardize scraped data
   - *Type*: Regular Node
   - *Steps*:
    - *prep*: Read raw scraped data from shared store
    - *exec*: Clean and standardize data using LLM and parsing utilities
    - *post*: Write cleaned data to shared store

5. **Data Validator Node**
   - *Purpose*: Validate data quality and completeness
   - *Type*: Regular Node
   - *Steps*:
    - *prep*: Read cleaned data from shared store
    - *exec*: Validate data using validation utility
    - *post*: Write validated data to shared store

6. **Data Storage Node**
   - *Purpose*: Save results to files (JSON/CSV)
   - *Type*: Regular Node
   - *Steps*:
    - *prep*: Read validated data from shared store
    - *exec*: Save data to files in structured format
    - *post*: Write file paths and stats to shared store

