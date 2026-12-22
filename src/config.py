

"""
Configuration module for price tracking application.
"""

import os
from typing import Dict, Any

def load_email_config() -> Dict[str, str]:
    """
    Load email configuration from environment variables.
    
    Returns:
        Dict[str, str]: Email configuration dictionary
    """
    return {
        'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
        'smtp_port': os.getenv('SMTP_PORT', '587'),
        'username': os.getenv('EMAIL_USERNAME', ''),
        'password': os.getenv('EMAIL_PASSWORD', ''),
        'from_email': os.getenv('FROM_EMAIL', ''),
        'to_email': os.getenv('TO_EMAIL', '')
    }

def load_product_config() -> Dict[str, Any]:
    """
    Load product configuration.
    
    Returns:
        Dict[str, Any]: Product configuration dictionary
    """
    return {
        'products': {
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
    }

