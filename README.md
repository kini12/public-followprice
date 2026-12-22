# public-followprice

A price tracking application for Synology products and related items from digitec.ch.

## Features

- Scrapes prices for multiple products (Synology DS920, DS923, DS1621, lamp, and projection screen)
- Saves historical price data to CSV files
- Generates charts showing price evolution over time
- Sends email reports with current prices and charts
- Modular, maintainable code structure

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables by copying `.env.example` to `.env` and filling in your email credentials:
   ```bash
   cp .env.example .env
   # Edit .env with your email configuration
   ```

## Usage

Run the price tracker:
```bash
python src/main.py
```

## Project Structure

- `src/`: Source code directory
  - `price_tracker.py`: Main tracking logic
  - `config.py`: Configuration handling
  - `main.py`: Entry point
- `product's_price/`: Directory containing historical data and charts (legacy files)
- `requirements.txt`: Python dependencies
- `.env.example`: Example environment variables file

## Security Note

Email credentials are now loaded from environment variables instead of being hardcoded in the source code.
