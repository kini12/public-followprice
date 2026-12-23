

#!/usr/bin/env python3
"""
Main entry point for the price tracking application.
"""

import sys
from price_tracker import PriceTracker
from config import load_email_config

def main():
    """Main function to run the price tracker."""
    try:
        # Create tracker instance
        tracker = PriceTracker()
        
        # Load email configuration
        email_config = load_email_config()
        
        # Run the tracker with email configuration
        tracker.run(email_config)
        
        print("Price tracking completed successfully!")
        
    except Exception as e:
        print(f"Error running price tracker: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()

