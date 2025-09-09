# Job Hunter - Developer & Project Ads Scraper

A comprehensive Python script built with the PocketFlow framework to scrape 200 recent developer job ads and 200 project ads from popular platforms like LinkedIn, Upwork, Indeed, and Freelancer.

## 🚀 Features

- **Multi-Platform Scraping**: LinkedIn, Indeed, Upwork, Freelancer
- **Recent Data**: Focuses on jobs posted within the last 24 hours
- **Intelligent Data Processing**: AI-powered cleaning and validation using Google Gemini
- **Structured Output**: JSON and CSV formats with comprehensive data
- **Rate Limiting**: Respects platform rate limits to avoid blocking
- **Data Quality**: Built-in validation and error handling
- **Flexible Configuration**: Customizable keywords, locations, and limits

## 📋 Requirements

- Python 3.8+
- Google Gemini API key (for AI-powered data processing)
- Internet connection

## 🛠️ Installation

1. **Clone or download the project**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key**:
   ```bash
   # Windows
   set GEMINI_API_KEY=your_api_key_here
   
   # macOS/Linux
   export GEMINI_API_KEY=your_api_key_here
   ```

## 🎯 Usage

### Basic Usage

```bash
python main.py
```

The script will prompt you to choose:
1. Both developer jobs and project ads (200 each)
2. Only developer jobs (200)
3. Only project ads (200)

### Quick Test

Run a quick test with minimal data (5 items per platform):

```bash
python main.py test
```

### Customization

Edit `main.py` to customize:
- **Keywords**: Change `"developer"` to `"python developer"`, `"web developer"`, etc.
- **Location**: Specify location like `"San Francisco, CA"` or leave empty for remote
- **Max items per platform**: Adjust `max_jobs_per_platform` (default: 50)

## 📊 Output Files

The scraper generates timestamped files:

- **`developer_jobs_YYYYMMDD_HHMMSS.json`**: Developer job listings in JSON format
- **`project_ads_YYYYMMDD_HHMMSS.json`**: Project/freelance listings in JSON format  
- **`all_jobs_YYYYMMDD_HHMMSS.csv`**: Combined data in CSV format for easy analysis
- **`scraping_summary_YYYYMMDD_HHMMSS.json`**: Summary statistics and metadata

## 📈 Data Structure

### Developer Jobs
```json
{
  "title": "Senior Python Developer",
  "company": "Tech Corp",
  "location": "San Francisco, CA",
  "description": "Job description...",
  "salary": "$120,000 - $150,000",
  "date_posted": "2024-01-15",
  "url": "https://linkedin.com/jobs/view/123",
  "platform": "linkedin",
  "skills": ["Python", "Django", "AWS"],
  "job_type": "full-time",
  "experience_level": "senior"
}
```

### Project Ads
```json
{
  "title": "Web Development Project",
  "client": "Client Name",
  "budget": "$2,000 - $5,000",
  "description": "Project description...",
  "skills": ["JavaScript", "React", "Node.js"],
  "duration": "4 weeks",
  "date_posted": "2024-01-15",
  "url": "https://upwork.com/jobs/456",
  "platform": "upwork",
  "project_type": "freelance",
  "experience_level": "mid"
}
```

## 🔧 Architecture

Built using the PocketFlow framework with a modular design:

- **Platform Selector**: Chooses active platforms and sets parameters
- **Scraper Nodes**: Batch nodes for scraping different platforms
- **Data Cleaner**: Parses and standardizes scraped data
- **Data Validator**: Validates data quality and completeness
- **Data Storage**: Saves results in multiple formats

## ⚙️ Configuration Options

### Environment Variables
- `GEMINI_API_KEY`: Required for AI-powered data processing
- `GEMINI_MODEL`: Optional, defaults to "gemini-2.5-flash"

### Scraping Parameters
- `keywords`: Search terms (default: "developer")
- `location`: Geographic location (default: empty for remote)
- `max_jobs_per_platform`: Items per platform (default: 50)
- `delay_between_requests`: Rate limiting delay (default: 2 seconds)

## 🛡️ Rate Limiting & Ethics

- **Respectful Scraping**: Built-in delays and rate limiting
- **User-Agent Rotation**: Uses realistic browser headers
- **Error Handling**: Graceful handling of rate limits and errors
- **Data Validation**: Ensures data quality and completeness

## 📝 Logging

The script provides detailed logging:
- Scraping progress and statistics
- Data validation results
- Error messages and warnings
- Performance metrics

## 🚨 Important Notes

1. **API Key Required**: You need a Google Gemini API key for data processing
2. **Rate Limits**: The script respects platform rate limits but may take time
3. **Data Accuracy**: Some platforms may have anti-scraping measures
4. **Legal Compliance**: Ensure you comply with platform terms of service

## 🔍 Troubleshooting

### Common Issues

1. **"GEMINI_API_KEY not found"**
   - Set your API key as an environment variable

2. **Rate limiting errors**
   - Increase `delay_between_requests` in the configuration

3. **Empty results**
   - Check your internet connection and platform availability
   - Try different keywords or locations

4. **Import errors**
   - Install all dependencies: `pip install -r requirements.txt`

## 📞 Support

For issues or questions:
1. Check the logs for error messages
2. Verify your API key is set correctly
3. Ensure all dependencies are installed
4. Try the quick test mode first

## 🎉 Success!

Once completed, you'll have:
- 200 recent developer job ads
- 200 recent project ads
- Clean, structured data ready for analysis
- Multiple output formats for different use cases

Happy job hunting! 🎯