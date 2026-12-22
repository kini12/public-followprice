
"""
Price tracking module for Synology products and related items.
"""

import requests
from lxml import html
import time
import os
import logging
import csv
from typing import Dict, List, Tuple
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from matplotlib import pyplot as plt

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class PriceTracker:
    """A class to track prices of Synology products and related items."""
    
    def __init__(self, config_file: str = None):
        """
        Initialize the PriceTracker.
        
        Args:
            config_file (str): Path to configuration file (optional)
        """
        self.products = {
            'DS920': {
                'url': 'https://www.digitec.ch/fr/s1/product/synology-ds920-0to-serveurs-de-stockage-en-reseau-nas-13405988',
                'xpath_price': '//*[@id="pageContent"]/div/div[1]/div[2]/div/div[2]/div/div[1]/span/strong/text()',
                'xpath_name': '//*[@id="pageContent"]/div/div[1]/div[2]/div/div[2]/div/h1/span/text()'
            },
            'DS1621': {
                'url': 'https://www.digitec.ch/fr/s1/product/synology-ds1621-0to-serveurs-de-stockage-en-reseau-nas-14021736',
                'xpath_price': '//*[@id="pageContent"]/div/div[1]/div[2]/div/div[2]/div/div[1]/span/strong/text()',
                'xpath_name': '//*[@id="pageContent"]/div/div[1]/div[2]/div/div[2]/div/h1/span/text()'
            },
            'toile': {
                'url': 'https://www.digitec.ch/fr/s1/product/elite-screens-cadre-en-sable-bordure-fixe-110-169-ecrans-de-projection-8271837',
                'xpath_price': '//*[@id="pageContent"]/div/div[1]/div[2]/div/div[2]/div/div[1]/span/strong/text()',
                'xpath_name': '//*[@id="pageContent"]/div/div[1]/div[2]/div/div[2]/div/h1/strong/text()'
            },
            'lamp': {
                'url': 'https://www.digitec.ch/fr/s1/product/benq-lampe-benq-5jjhn05001-w1700-lampes-pour-projecteur-10923129',
                'xpath_price': '//*[@id="pageContent"]/div/div[1]/div[2]/div/div[2]/div/div[1]/span/strong/text()',
                'xpath_name': '//*[@id="pageContent"]/div/div[1]/div[2]/div/div[2]/div/h1/span/text()'
            },
            'DS923': {
                'url': 'https://www.digitec.ch/fr/s1/product/synology-ds923-0-to-serveur-de-stockage-en-reseau-23108534',
                'xpath_price': '//*[@id="pageContent"]/div/div[1]/div[2]/div/div[2]/div/div[1]/span/strong/text()',
                'xpath_name': '//*[@id="pageContent"]/div/div[1]/div[2]/div/div[2]/div/h1/span/text()'
            }
        }
        
        self.csv_files = {
            'DS920': 'DS920.csv',
            'DS1621': 'DS1621.csv', 
            'toile': 'toile.csv',
            'lamp': 'lamp.csv',
            'DS923': 'DS923.csv'
        }
        
        self.chart_files = {
            'DS920': 'chart.png',
            'DS1621': 'chart2.png',
            'toile': 'chart3.png',
            'lamp': 'chart4.png',
            'DS923': 'chart5.png'
        }

    def get_current_time(self) -> str:
        """Get current date in DD.MM.YYYY format."""
        return time.strftime("%d.%m.%Y")

    def scrape_product_data(self, product_name: str, url: str, xpath_price: str, xpath_name: str) -> Tuple[str, str]:
        """
        Scrape price and name data for a product.
        
        Args:
            product_name (str): Name of the product
            url (str): URL to scrape
            xpath_price (str): XPath for price
            xpath_name (str): XPath for name
            
        Returns:
            Tuple[str, str]: (name, price) tuple or (error, error) if failed
        """
        try:
            logger.info(f"Scraping {product_name} from {url}")
            page = requests.get(url)
            page.raise_for_status()  # Raise an exception for bad status codes
            
            tree = html.fromstring(page.content)
            
            price_elements = tree.xpath(xpath_price)
            name_elements = tree.xpath(xpath_name)
            
            price = str(price_elements[0]) if price_elements else "N/A"
            name = str(name_elements[0]) if name_elements else "N/A"
            
            # Clean up the data
            price = price.replace("'", "").replace(".–", "").replace("[", "").replace("]", "").strip()
            name = name.replace("'", "").replace(".–", "").replace("[", "").replace("]", "").replace(",", "").strip()
            
            logger.info(f"Successfully scraped {product_name}: {name} - {price}")
            return name, price
            
        except Exception as e:
            logger.error(f"Error scraping {product_name}: {str(e)}")
            return "error", "error"

    def save_to_csv(self, product_name: str, date: str, name: str, price: str) -> None:
        """
        Save product data to CSV file.
        
        Args:
            product_name (str): Name of the product
            date (str): Date string
            name (str): Product name
            price (str): Product price
        """
        try:
            filename = self.csv_files[product_name]
            data_line = f"{date},{name},{price}\n"
            
            with open(filename, "a") as file:
                file.write(data_line)
                
            logger.info(f"Saved {product_name} data to {filename}")
            
        except Exception as e:
            logger.error(f"Error saving {product_name} to CSV: {str(e)}")

    def create_charts(self) -> None:
        """Create charts for all products."""
        try:
            # Read all CSV files using basic file operations instead of pandas
            data = {}
            for product_name, filename in self.csv_files.items():
                if os.path.exists(filename):
                    data[product_name] = []
                    with open(filename, 'r') as file:
                        reader = csv.reader(file)
                        header = next(reader)  # Skip header
                        for row in reader:
                            if len(row) >= 3:
                                data[product_name].append({
                                    'date': row[0],
                                    'name': row[1], 
                                    'price': row[2]
                                })
            
            # Create individual charts for each product
            chart_count = 1
            for product_name, product_data in data.items():
                if len(product_data) > 0:
                    plt.figure(figsize=(20, 10))
                    
                    # Get the last 20 entries for charting
                    last_20_entries = product_data[-20:]  # Take last 20 entries
                    date_chart = [entry['date'] for entry in last_20_entries]
                    price_chart = [int(entry['price']) for entry in last_20_entries]
                    
                    # Set color and label based on product
                    colors = {"DS920": "red", "DS1621": "blue", "toile": "green", 
                             "lamp": "purple", "DS923": "black"}
                    labels = {"DS920": "DS920+", "DS1621": "DS1621+", "toile": "Toile", 
                             "lamp": "Lampe", "DS923": "DS923+"}
                    
                    color = colors.get(product_name, "gray")
                    label = labels.get(product_name, product_name)
                    
                    plt.plot(date_chart, price_chart, color=color, linestyle="-", 
                            label=label, marker="o", markersize=6)
                    plt.xticks(date_chart, rotation=25)
                    plt.legend(loc="center left")
                    plt.tight_layout()
                    plt.savefig(self.chart_files[product_name])
                    plt.close()
                    
                    logger.info(f"Created chart for {product_name}: {self.chart_files[product_name]}")
                    chart_count += 1
                    
        except Exception as e:
            logger.error(f"Error creating charts: {str(e)}")

    def compare_prices(self) -> Dict[str, int]:
        """
        Compare current prices with previous day's prices.
        
        Returns:
            Dict[str, int]: Dictionary of price differences
        """
        try:
            differences = {}
            
            for product_name, filename in self.csv_files.items():
                if os.path.exists(filename):
                    # Read CSV file using basic file operations instead of pandas
                    data = []
                    with open(filename, 'r') as file:
                        reader = csv.reader(file)
                        header = next(reader)  # Skip header
                        for row in reader:
                            if len(row) >= 3:
                                data.append({
                                    'date': row[0],
                                    'name': row[1], 
                                    'price': int(row[2])
                                })
                    
                    if len(data) >= 2:
                        current_price = data[-1]['price']
                        previous_price = data[-2]['price']
                        diff = current_price - previous_price
                        differences[product_name] = diff
                        
            return differences
            
        except Exception as e:
            logger.error(f"Error comparing prices: {str(e)}")
            return {}

    def send_email_report(self, email_config: Dict[str, str], differences: Dict[str, int]) -> None:
        """
        Send email report with price changes and charts.
        
        Args:
            email_config (Dict[str, str]): Email configuration
            differences (Dict[str, int]): Price differences
        """
        try:
            # Prepare email content
            message = f"Price report for {self.get_current_time()}\n\n"
            
            # Add product information
            for product_name in self.products.keys():
                if os.path.exists(self.csv_files[product_name]):
                    # Read CSV file using basic file operations instead of pandas
                    try:
                        data = []
                        with open(self.csv_files[product_name], 'r') as file:
                            reader = csv.reader(file)
                            header = next(reader)  # Skip header
                            for row in reader:
                                if len(row) >= 3:
                                    data.append({
                                        'date': row[0],
                                        'name': row[1], 
                                        'price': int(row[2])
                                    })
                        
                        if len(data) > 0:
                            current_price = data[-1]['price']
                            product_name_display = data[-1]['name'] if 'name' in data[-1] else product_name
                            diff = differences.get(product_name, 0)
                            message += f"Price of the day for {product_name_display} is: CHF {current_price}\n"
                            message += f"Difference with yesterday: {diff}\n\n"
                    except Exception as e:
                        logger.error(f"Error reading data for {product_name}: {str(e)}")
                        message += f"Error retrieving data for {product_name}\n\n"
            
            # Create email message
            msg = MIMEMultipart()
            msg['From'] = email_config.get('from_email', 'price-tracker@localhost')
            msg['To'] = email_config.get('to_email', '')
            msg['Subject'] = f"Product's price report - {self.get_current_time()}"
            msg.attach(MIMEText(message))
            
            # Attach charts
            for product_name, chart_file in self.chart_files.items():
                if os.path.exists(chart_file):
                    with open(chart_file, "rb") as img:
                        image = MIMEImage(img.read(), name=os.path.basename(chart_file))
                        msg.attach(image)
            
            # Send email
            mail_server = smtplib.SMTP(email_config.get('smtp_server', 'smtp.gmail.com'), 
                                     int(email_config.get('smtp_port', 587)))
            mail_server.ehlo()
            mail_server.starttls()
            mail_server.ehlo()
            mail_server.login(email_config.get('username', ''), email_config.get('password', ''))
            mail_server.sendmail(email_config.get('from_email', ''), 
                               email_config.get('to_email', ''), msg.as_string())
            mail_server.close()
            
            logger.info("Email report sent successfully!")
            
        except Exception as e:
            logger.error(f"Error sending email: {str(e)}")

    def run(self, email_config: Dict[str, str] = None) -> None:
        """
        Run the complete price tracking process.
        
        Args:
            email_config (Dict[str, str]): Email configuration (optional)
        """
        try:
            logger.info("Starting price tracking process...")
            
            # Get current date
            current_date = self.get_current_time()
            
            # Scrape all products - with error handling for network issues
            product_data = {}
            for product_name, config in self.products.items():
                try:
                    name, price = self.scrape_product_data(
                        product_name,
                        config['url'],
                        config['xpath_price'],
                        config['xpath_name']
                    )
                    product_data[product_name] = (name, price)
                    
                    # Save to CSV
                    self.save_to_csv(product_name, current_date, name, price)
                except Exception as scrape_error:
                    logger.error(f"Error scraping {product_name}: {str(scrape_error)}")
                    # Continue with other products even if one fails
                    product_data[product_name] = ("error", "error")
            
            # Create charts
            self.create_charts()
            
            # Compare prices with previous day
            differences = self.compare_prices()
            
            # Send email report if configuration provided
            if email_config:
                self.send_email_report(email_config, differences)
            
            logger.info("Price tracking process completed successfully!")
            
        except Exception as e:
            logger.error(f"Error in price tracking process: {str(e)}")
            raise

# Example usage
if __name__ == "__main__":
    # Create tracker instance
    tracker = PriceTracker()
    
    # Run the tracker (without email for now)
    tracker.run()
