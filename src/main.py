

#!/usr/bin/env python3
"""
Main entry point for the price tracking application.
"""

import sys
import os
from price_tracker import PriceTracker
from config import load_email_config

def main():
    """Main function to run the price tracker."""
    try:
        # Create tracker instance
        tracker = PriceTracker()
        
        # Load email configuration from environment variables
        email_config = load_email_config()
        
        # Check if email credentials are provided
        if not email_config['username'] or not email_config['password']:
            print("Warning: Email credentials not found in environment variables.")
            print("Email reports will be disabled.")
            email_config = None
        
        # Run the tracker
        tracker.run(email_config)
        
        print("Price tracking completed successfully!")
        
    except Exception as e:
        print(f"Error running price tracker: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()

