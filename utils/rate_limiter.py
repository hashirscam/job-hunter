import time
import random
from typing import Dict, Optional
import logging

logger = logging.getLogger(__name__)

class RateLimiter:
    def __init__(self):
        self.platform_delays = {
            'linkedin': 3.0,  # 3 seconds between requests
            'indeed': 2.0,    # 2 seconds between requests
            'upwork': 2.5,    # 2.5 seconds between requests
            'freelancer': 2.0, # 2 seconds between requests
            'default': 1.5    # Default delay
        }
        
        self.request_counts = {}  # Track requests per platform
        self.last_request_times = {}  # Track last request time per platform
        
        # Rate limits (requests per hour)
        self.rate_limits = {
            'linkedin': 100,
            'indeed': 200,
            'upwork': 150,
            'freelancer': 200,
            'default': 100
        }
    
    def get_delay(self, platform: str, request_count: int = 0) -> float:
        """Calculate delay time for a platform based on request count and rate limits"""
        platform = platform.lower()
        
        # Get base delay for platform
        base_delay = self.platform_delays.get(platform, self.platform_delays['default'])
        
        # Add random jitter to avoid synchronized requests
        jitter = random.uniform(0.5, 1.5)
        
        # Check if we're approaching rate limits
        rate_limit = self.rate_limits.get(platform, self.rate_limits['default'])
        
        if request_count > 0:
            # Calculate requests per hour based on current count
            current_hour_requests = self.request_counts.get(platform, 0)
            
            # If we're approaching the rate limit, increase delay
            if current_hour_requests > rate_limit * 0.8:  # 80% of rate limit
                base_delay *= 2.0
                logger.warning(f"Approaching rate limit for {platform}, increasing delay to {base_delay:.2f}s")
            elif current_hour_requests > rate_limit * 0.6:  # 60% of rate limit
                base_delay *= 1.5
                logger.info(f"High request count for {platform}, increasing delay to {base_delay:.2f}s")
        
        # Add extra delay for consecutive requests
        if platform in self.last_request_times:
            time_since_last = time.time() - self.last_request_times[platform]
            if time_since_last < base_delay:
                extra_delay = base_delay - time_since_last
                base_delay += extra_delay
        
        final_delay = base_delay + jitter
        
        # Update tracking
        self.last_request_times[platform] = time.time()
        self.request_counts[platform] = self.request_counts.get(platform, 0) + 1
        
        logger.debug(f"Calculated delay for {platform}: {final_delay:.2f}s")
        return final_delay
    
    def wait(self, platform: str, request_count: int = 0) -> None:
        """Wait for the calculated delay time"""
        delay = self.get_delay(platform, request_count)
        logger.info(f"Waiting {delay:.2f}s before next request to {platform}")
        time.sleep(delay)
    
    def reset_counters(self) -> None:
        """Reset request counters (call this periodically)"""
        self.request_counts.clear()
        self.last_request_times.clear()
        logger.info("Rate limiter counters reset")
    
    def get_stats(self) -> Dict:
        """Get current rate limiting statistics"""
        return {
            'request_counts': self.request_counts.copy(),
            'last_request_times': self.last_request_times.copy(),
            'platform_delays': self.platform_delays.copy(),
            'rate_limits': self.rate_limits.copy()
        }
    
    def is_rate_limited(self, platform: str) -> bool:
        """Check if a platform is currently rate limited"""
        platform = platform.lower()
        rate_limit = self.rate_limits.get(platform, self.rate_limits['default'])
        current_count = self.request_counts.get(platform, 0)
        
        return current_count >= rate_limit
    
    def get_remaining_requests(self, platform: str) -> int:
        """Get remaining requests for a platform in current hour"""
        platform = platform.lower()
        rate_limit = self.rate_limits.get(platform, self.rate_limits['default'])
        current_count = self.request_counts.get(platform, 0)
        
        return max(0, rate_limit - current_count)

def get_delay_for_platform(platform: str, request_count: int = 0) -> float:
    """Get delay time for a specific platform"""
    limiter = RateLimiter()
    return limiter.get_delay(platform, request_count)

def wait_for_platform(platform: str, request_count: int = 0) -> None:
    """Wait for the appropriate delay for a platform"""
    limiter = RateLimiter()
    limiter.wait(platform, request_count)

if __name__ == "__main__":
    # Test the rate limiter
    limiter = RateLimiter()
    
    platforms = ['linkedin', 'indeed', 'upwork', 'freelancer']
    
    for platform in platforms:
        print(f"\nTesting {platform}:")
        for i in range(5):
            delay = limiter.get_delay(platform, i)
            print(f"  Request {i+1}: {delay:.2f}s delay")
            
            # Simulate waiting
            time.sleep(0.1)  # Just for testing, don't actually wait
    
    print(f"\nFinal stats: {limiter.get_stats()}")
